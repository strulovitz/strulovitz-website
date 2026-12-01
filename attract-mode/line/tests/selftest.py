"""Small self-checks for the line, run with: uv run python tests/selftest.py

They exist because a real bug shipped: an empty but successful command (a
clean "git status") was read as a failure, and am doctor then said "no git
repository found". A test is cheaper than that mistake.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "src"))

from attract_line import doctor, pins, serve  # noqa: E402

fails = []


def check(name, ok, said=""):
    print(("  ok   " if ok else "  FAIL ") + name + ("" if ok else "  " + said))
    if not ok:
        fails.append(name)


print("THE RUN HELPER")
check("a successful silent command returns empty text, not None",
      doctor.run(["true"]) == "", repr(doctor.run(["true"])))
check("a failing command returns None",
      doctor.run(["false"]) is None)
check("a command that does not exist returns None",
      doctor.run(["this-command-does-not-exist-anywhere"]) is None)
check("git status on a clean folder returns empty text, not None",
      doctor.run(["git", "-C", str(doctor.repo_root()), "status", "--porcelain", "--", "nope"]) == "")

print("THE PINS PARSER")
p = pins.read()
check("every name has a value", all(isinstance(v, str) and v for v in p.values()), repr(p))
check("PHP is split by PC", "PHP (desktop)" in p and "PHP (laptop)" in p, repr(list(p)))
check("Syncthing is 2.1.7", p.get("Syncthing") == "2.1.7", repr(p.get("Syncthing")))
check("no pin says 'latest'", all("latest" not in v.lower() for v in p.values()))

print("THE PER-PC PINS")
check("the desktop's uv pin does not apply to the laptop",
      not doctor.applies_to_this_pc("uv (desktop)", "laptop"))
check("the laptop's own uv pin applies to the laptop",
      doctor.applies_to_this_pc("uv (laptop)", "laptop"))
check("the desktop's ffmpeg pin applies to the desktop",
      doctor.applies_to_this_pc("ffmpeg (desktop)", "desktop"))
check("a pin without a PC applies to both",
      doctor.applies_to_this_pc("MariaDB", "laptop"))

print("THE MATCH RULE")
check("exact pin matches itself", doctor.matches("2.1.7", "2.1.7"))
check("a series pin accepts a patch", doctor.matches("11.8", "11.8.2"))
check("a pin rejects another version", not doctor.matches("2.1.7", "1.30.0"))
check("a pin rejects a look-alike", not doctor.matches("8.3", "8.30"))

print("THE BATON")
b = serve.parse_baton("number: 42\nstate: free\npc: desktop\nextra: kept\n")
check("a baton is plain key: value lines", b.get("number") == "42" and b.get("pc") == "desktop", repr(b))
check("an unknown key is kept, not dropped", b.get("extra") == "kept", repr(b))
check("a written baton starts with the number", serve.baton_text(b).startswith("number: 42\n"), repr(serve.baton_text(b)))
check("an empty line is not a property", serve.parse_baton("\n# comment\nstate: free\n") == {"state": "free"})
check("an export file's number is read", serve.export_number(pathlib.Path("export-0042.sql.gz")) == 42)
check("a nightly file has no export number", serve.export_number(pathlib.Path("nightly-2026-12-01.sql.gz")) == 0)
check("the number parse is safe on rubbish", serve.seen_number({"number": "x"}) == 0)

print("THE ON DECISION (Part 09, 9.5)")
export = pathlib.Path("/tmp/does-not-need-to-exist.sql.gz")
check("no baton: this PC begins",
      serve.decide_on(None, "laptop", "5.3.1", export, None, None)[0] == "begin")
check("serving by this PC: nothing to load",
      serve.decide_on({"state": "serving", "pc": "laptop"}, "laptop", "5.3.1", export, None, None)[0] == "nothing")
check("serving by the other PC: refuse",
      serve.decide_on({"state": "serving", "pc": "desktop"}, "laptop", "5.3.1", export, None, None)[0] == "refuse")
check("free from this PC: nothing to load",
      serve.decide_on({"state": "free", "pc": "laptop"}, "laptop", "5.3.1", export, None, None)[0] == "nothing")
check("free from the other PC but export missing: refuse",
      serve.decide_on({"state": "free", "pc": "desktop"}, "laptop", "5.3.1", export, "aa", None)[0] == "refuse")
check("a wrong fingerprint: refuse",
      serve.decide_on({"state": "free", "pc": "desktop"}, "laptop", "5.3.1", export, "aa", "bb")[0] == "refuse")
check("a matching export: load",
      serve.decide_on({"state": "free", "pc": "desktop"}, "laptop", "5.3.1", pathlib.Path("/etc/hostname"), "aa", "aa")[0] == "load")
check("a Moodle version that differs: refuse",
      serve.decide_on({"state": "free", "pc": "desktop", "moodle": "4.5.0"}, "laptop", "5.3.1", export, "aa", "aa")[0] == "refuse")

print("THE COUNTS")
c = serve.parse_counts("accounts 14, paid 9, scores 37")
check("counts are read back exactly", c == {"accounts": 14, "paid": 9, "scores": 37}, repr(c))
check("a missing count is 0", serve.parse_counts("accounts 2")["scores"] == 0)

print("THE PC NAMES")
check("this PC's own name matches itself", serve.host_matches_this_pc(serve.pc_name()))
check("the other PC's name does not match", not serve.host_matches_this_pc(serve.other_pc()))
check("an empty answer matches nothing", not serve.host_matches_this_pc(None))

print("THE TIMERS (Part 09, 9.7)")
units = pathlib.Path(__file__).resolve().parents[2] / "hosting" / "systemd"
for timer in serve.TIMERS:
    check("the unit exists: " + timer, (units / timer).exists())
check("the fetch-and-sync timer is every ten minutes", "*:0/10" in (units / "attract-fetch-sync.timer").read_text())
check("the nightly export is 03:30", "03:30" in (units / "attract-nightly-export.timer").read_text())
check("keep-awake is reused, not duplicated", all("nosleep" not in t for t in serve.TIMERS))

print()
if fails:
    print(str(len(fails)) + " check(s) failed.")
    sys.exit(1)
print("All self-checks passed.")

# COMPLETE REMOVAL OF OpenClaw AND Tailscale - handoff for the Desktop and Ilan

Date: 2026-12-23. Order from Nir: delete OpenClaw and the Tailscale mesh COMPLETELY on every computer. Never install them again.

Reader: the AI agent / OpenCode session on the Desktop PC (Linux Mint AND Windows 11), the old computer Ilan (Windows), and the Windows 11 side of this laptop. Nir reads it too.

## 0. What happened and what this file means

- On 19-20 Nov 2026 OpenClaw was installed on Nir's computers and joined with Tailscale and A2A.
- OpenClaw ran a "Proactive check" automation every 30 minutes. It sent about 640,000 tokens of context to Claude Sonnet 5.5 through OpenRouter, got "NO_REPLY", and charged about $1.60 every run. It spent about $330 of Nir's money without him knowing.
- On 23 Dec 2026 Nir ordered a complete removal of OpenClaw and Tailscale from all his computers.
- ALL earlier OpenClaw / A2A / Tailscale handoffs and replies in this repo (19-20 Nov 2026) are VOID. Do not follow them. Do not reinstall OpenClaw, A2A, Tailscale, or any "AI family" link. Never create an always-on automation that calls a paid AI without Nir's explicit permission and a spending limit.
- Nir is angry. Do the removal fully, verify it, and report one short line. Do not ask him to do steps an AI can do. Ask him only for the sudo password if needed and for the web pages only he can open (Tailscale admin, OpenRouter).
- Do NOT touch the websites or hosting: site-caddy, site-tunnel, site-nosleep, Caddy, cloudflared, Apache, DNS, certificates, or the site files. The websites do not use Tailscale.

## 1. Already done on the laptop, Debian 13 side (this machine, new-laptop-linux)

Verified done on 2026-12-23:
- Stopped and disabled user services openclaw-gateway.service and openclaw-node.service; deleted their unit files and wants symlinks.
- Purged packages tailscale and tailscale-archive-keyring; removed the Tailscale apt list and keyring, /var/lib/tailscale, /var/cache/tailscale, ~/.config/tailscale. No tailscale command, service, interface, route or port 41641 remains.
- Deleted ~/.openclaw, ~/.openclaw.update-captures, ~/openclaw-secrets.env, ~/openclaw-baseline.txt, ~/Apps/OpenClaw, ~/.config/ai.openclaw.linux, ~/.local/share/ai.openclaw.linux, ~/.cache/openclaw, ~/.mozilla/openclaw-profile, ~/.local/bin/openclaw-browser, desktop and menu icons, and the OpenClaw native-messaging JSON files for Chromium, Chrome and Chrome-for-Testing.
- No OpenClaw process, no unit, no port 18789, no cron job. The website services were not touched.

## 1b. Already done on the Desktop, Linux Mint (new-desktop-linux) — 2026-12-23

Verified done on 2026-12-23:
- Stopped and disabled user services openclaw-gateway.service and openclaw-node.service; deleted both unit files and wants symlinks; daemon-reload done.
- Tailscale: serve reset, logout, down; apt purged tailscale and tailscale-archive-keyring; removed the apt list and keyring files, /var/lib/tailscale, /var/cache/tailscale, ~/.config/tailscale.
- Deleted ~/.openclaw, ~/.openclaw.update-captures, ~/openclaw-secrets.env, ~/openclaw-baseline.txt, ~/Apps/OpenClaw, ~/.config/ai.openclaw.linux, ~/.local/share/ai.openclaw.linux, ~/.cache/openclaw, ~/.mozilla/openclaw-profile, ~/.local/bin/openclaw-browser; Desktop and menu icons (OpenClaw-app/browser .desktop); Chrome/Chromium/Chrome-for-Testing native-messaging JSON; autostart entries; leftover tmp dirs (/tmp/.openclaw-terminal-staging-1000, /tmp/node-compile-cache/openclaw, /tmp/openclaw) and an old Trash item.
- Checks clean: no openclaw/tailscale command or package, no processes, ports 18789/41641 free, no tailscale interface, no user units, no browser extension entries.
- Websites NOT touched: site-caddy, site-tunnel, site-nosleep all active; www.strulovitz.org answers 200 (the desktop is currently the serving machine).
- Nir's Tailscale admin (section 4): all devices deleted, Keys page empty (no auth keys, no API tokens), Services page empty. Done.

## 1c. Already done on the laptop, Windows 11 side (new-laptop-windows) — 2026-12-23

Verified done on 2026-12-23:
- Removed the scheduled task `\OpenClaw Gateway`; killed OpenClaw gateway/node processes and OpenClaw.Tray.WinUI; removed the npm global `openclaw` package (518 packages) and its shims.
- Removed OpenClaw Companion: winget registration `OpenClaw.OpenClawCompanion` and its ARP uninstall key, startup entry `OpenClawTray`, Notifications/PushNotifications/Start tile/CloudStore registry keys, EdgeWebView `openclaw-theme-probe` key; deleted `~/.openclaw`, `~/.openclaw.update-captures`, `openclaw-secrets.env`, `openclaw-baseline.txt`, `~/Apps/OpenClaw`, `AppData\Local\OpenClaw`, `OpenClawTray`, `OpenClawMxc`, `AppData\Roaming\OpenClawTray`, Temp `openclaw*`, Start Menu/Startup shortcuts, and the Desktop shortcut at `C:\Users\strul\OneDrive\Desktop\OpenClaw Companion.lnk` (Desktop on this laptop is redirected to OneDrive — normal `%USERPROFILE%\Desktop` is empty).
- Tailscale: MSI uninstall done; removed Tailscale service, tailscaled/tailscale-ipn processes, Program Files/ProgramData/AppData Tailscale folders, and `HKLM\SOFTWARE\WOW6432Node\Tailscale`; no Tailscale service or network adapter remains.
- Checks clean: no OpenClaw tasks/services/processes/commands, ports 18789/41641 free, no tailscale interface, no ARP or winget entries for OpenClaw/Tailscale, no browser extension entries found in Chrome/Edge/Chromium/Brave/Firefox profiles.
- Websites NOT touched.

## 1d. Already done on the Desktop, Windows 11 (NIR-DESKTOP, user nir_s) — 2026-12-23

Verified done on 2026-12-23:
- Removed the scheduled tasks `\OpenClaw Gateway` (was Running) and `\OpenClaw Node`; killed the OpenClaw gateway/node processes and OpenClaw.Tray.WinUI; removed the npm global `openclaw@2026.12.14` package and its shims.
- Removed OpenClaw Companion (the silent uninstaller hung and was killed, so it was removed manually): deleted `~/.openclaw`, `~/.openclaw-desktop-operator`, `~/openclaw-safety-copy-1814`, `AppData\Local\OpenClaw`, `OpenClawTray`, `AppData\Roaming\OpenClawTray`, Temp `openclaw*`, Start Menu/Startup shortcuts, and the Desktop shortcut at `C:\Users\nir_s\OneDrive\Desktop\OpenClaw Companion.lnk` (Desktop is redirected to OneDrive); removed its ARP uninstall key, Notifications `OpenClaw.Companion` key, `HKCU:\Software\Classes\openclaw`, and Chrome/Edge native-messaging keys.
- Tailscale: logout and down done; MSI and bundle uninstall done; Tailscale service stopped and deleted; removed `C:\Program Files\Tailscale`, `C:\ProgramData\Tailscale` and `HKLM\SOFTWARE\WOW6432Node\Tailscale`; no Tailscale service, process or network adapter remains.
- Checks clean: no OpenClaw tasks/services/processes/commands, ports 18789/41641 free, no tailscale interface, no ARP or winget entries for OpenClaw/Tailscale, no OpenClaw browser extension entries found.
- Websites NOT touched. OpenRouter NOT touched.

## 1e. Already done on Ilan, Windows 10 Home (ILAN, user user) — 2026-12-23

Verified done on 2026-12-23:
- Removed the scheduled task `\OpenClaw Gateway` (was Ready) and killed the gateway node, its cmd wrapper and OpenClaw.Tray.WinUI; removed the npm global `openclaw` package (309 packages) and its shims.
- Removed OpenClaw Companion with its own uninstaller (exited 0; no hang): deleted `~/.openclaw`, `AppData\Local\OpenClaw`, `AppData\Local\OpenClawTray`, `AppData\Roaming\OpenClawTray`, Temp `openclaw*`, the Desktop shortcut `C:\Users\user\Desktop\OpenClaw Companion.lnk`, the Start Menu folder and Startup shortcut; removed the ARP uninstall key and the Notifications/PushNotifications `OpenClaw.Companion` keys (`HKCU:\Software\Classes\openclaw` had already been removed by the uninstaller).
- Tailscale: logout and down attempted; MSI uninstalled (msiexec exit 0); removed `C:\Program Files\Tailscale`, `C:\ProgramData\Tailscale`, `HKLM\SOFTWARE\WOW6432Node\Tailscale` and the HKCU `Software\Tailscale IPN` state key; no Tailscale service, process, network adapter or command remains.
- Checks clean: no OpenClaw tasks/services/processes/commands, ports 18789/41641 free, no tailscale interface, no ARP or winget entries for OpenClaw/Tailscale, no OpenClaw browser extension or native-messaging entries found.
- Websites NOT touched. OpenRouter NOT touched.
- Note: the only git on this machine was OpenClaw's portable git (deleted with OpenClaw), so Git for Windows 2.56.1 was installed afterwards to keep the repo usable.

## 2. Linux Mint desktop (new-desktop-linux)

Open a normal terminal. Run these exact steps. If sudo asks for a password, ask Nir (he gives it in chat; never write it in a file).

```bash
# 1. Stop and remove OpenClaw user services
systemctl --user disable --now openclaw-gateway.service openclaw-node.service 2>/dev/null
systemctl --user reset-failed 2>/dev/null
rm -f ~/.config/systemd/user/openclaw-gateway.service ~/.config/systemd/user/openclaw-node.service
rm -f ~/.config/systemd/user/default.target.wants/openclaw-gateway.service ~/.config/systemd/user/default.target.wants/openclaw-node.service
systemctl --user daemon-reload

# 2. Remove Tailscale completely
sudo tailscale serve reset 2>/dev/null
sudo tailscale logout 2>/dev/null
sudo tailscale down 2>/dev/null
sudo apt-get remove --purge -y tailscale tailscale-archive-keyring
sudo rm -f /etc/apt/sources.list.d/tailscale.list /usr/share/keyrings/tailscale-archive-keyring.gpg /etc/apt/keyrings/tailscale-archive-keyring.gpg
sudo rm -rf /var/lib/tailscale /var/cache/tailscale

# 3. Remove all OpenClaw files
rm -rf ~/.openclaw ~/.openclaw.update-captures ~/openclaw-secrets.env ~/openclaw-baseline.txt \
  ~/Apps/OpenClaw ~/.config/ai.openclaw.linux ~/.local/share/ai.openclaw.linux ~/.cache/openclaw \
  ~/.mozilla/openclaw-profile ~/.local/bin/openclaw-browser ~/.config/tailscale
rm -f ~/Desktop/openclaw-app.desktop ~/Desktop/openclaw-browser.desktop \
  ~/.local/share/applications/openclaw-app.desktop ~/.local/share/applications/openclaw-browser.desktop \
  ~/.local/share/applications/openclaw-desktop-handler.desktop
rm -f ~/.config/chromium/NativeMessagingHosts/ai.openclaw.browser_bootstrap.json \
  ~/.config/google-chrome/NativeMessagingHosts/ai.openclaw.browser_bootstrap.json \
  ~/.config/google-chrome-for-testing/NativeMessagingHosts/ai.openclaw.browser_bootstrap.json
rm -f ~/.config/autostart/*openclaw* ~/.config/autostart/*OpenClaw* 2>/dev/null
update-desktop-database ~/.local/share/applications 2>/dev/null || true
```

Then clean leftovers:

```bash
# Any OpenClaw/Tailscale command or package left?
which openclaw tailscale 2>/dev/null || echo "commands gone"
dpkg -l | grep -i tailscale || echo "no tailscale package"
pip list 2>/dev/null | grep -i openclaw; npm ls -g --depth=0 2>/dev/null | grep -i openclaw
# Dotfile references and casks/jobs/configs
grep -nE "openclaw|tailscale" ~/.bashrc ~/.profile ~/.config/environment.d/* 2>/dev/null
crontab -l 2>/dev/null | grep -iE "openclaw|tailscale|claw"
ls ~/.config/systemd/user/ | grep -i openclaw
find ~ -maxdepth 4 -iname "*openclaw*" 2>/dev/null
find /tmp /run/user/$(id -u) -maxdepth 2 -iname "*openclaw*" 2>/dev/null
```
If any of these print something: remove that exact file/package/line too (for dotfiles remove only the OpenClaw/Tailscale lines, keep everything else). Also stop and remove any OpenClaw AppImage/desktop entries in ~/Applications or ~/Apps. Remove the OpenClaw browser extension in Chrome/Chromium/Firefox if it is still listed (extension IDs: comagmmjnedhfbcjbddkcadjhckiflmj, dpekdgiopieghlfmkmiodcmepfojlgdn, kcdjddhmeafeomebliikmbpblkmkfoig).

Check no process and no port 18789 or 41641:

```bash
ps -eo pid,args | grep -iE "openclaw|tailscale" | grep -v grep || echo "no processes"
ss -tlnp 2>/dev/null | grep -E "18789|41641" || echo "ports free"
ip -brief addr | grep -i tailscale || echo "no tailscale interface"
systemctl status tailscaled --no-pager 2>&1 | head -3
```

Expected: "no processes", "ports free", "no tailscale interface", "Unit tailscaled.service could not be found". Do not stop here if any check fails.

## 3. Windows machines: Ilan (Desktop Windows 11, laptop Windows 11 side and Ilan are DONE, see 1c, 1d and 1e)

On each Windows machine that ever had OpenClaw or Tailscale (Ilan may only have Tailscale: check both). Open PowerShell as Administrator (right-click Start -> Terminal (Admin)). Run line by line.

```powershell
# 1. Find and remove OpenClaw scheduled tasks (Gateway and Node)
Get-ScheduledTask | Where-Object { $_.TaskName -like "*OpenClaw*" } |
  ForEach-Object {
    Disable-ScheduledTask -TaskName $_.TaskName -TaskPath $_.TaskPath -ErrorAction SilentlyContinue
    Unregister-ScheduledTask -TaskName $_.TaskName -TaskPath $_.TaskPath -Confirm:$false
  }

# 2. Find and remove OpenClaw services (if any)
Get-Service | Where-Object { $_.Name -like "*openclaw*" -or $_.DisplayName -like "*OpenClaw*" } |
  ForEach-Object {
    Stop-Service -Name $_.Name -Force -ErrorAction SilentlyContinue
    sc.exe delete $_.Name
  }

# 3. Kill any remaining process whose command line is OpenClaw (also closes the Edge remote-debug window)
Get-CimInstance Win32_Process | Where-Object { $_.CommandLine -like "*openclaw*" } |
  ForEach-Object { Stop-Process -Id $_.ProcessId -Force -ErrorAction SilentlyContinue }

# 4. Uninstall the OpenClaw app if listed (check the name, then uninstall; ignore if not found)
winget list | Select-String -Pattern "OpenClaw"
# If a row appears, run: winget uninstall <the Id from that row>

# 5. Delete OpenClaw data and programs
Remove-Item -Recurse -Force "$env:USERPROFILE\.openclaw" -ErrorAction SilentlyContinue
Remove-Item -Recurse -Force "$env:LOCALAPPDATA\OpenClaw","$env:LOCALAPPDATA\Programs\OpenClaw","$env:APPDATA\OpenClaw","$env:TEMP\openclaw" -ErrorAction SilentlyContinue
Remove-Item -Force "$env:USERPROFILE\Desktop\*OpenClaw*.lnk","$env:APPDATA\Microsoft\Windows\Start Menu\Programs\*OpenClaw*.lnk","$env:APPDATA\Microsoft\Windows\Start Menu\Programs\Startup\*OpenClaw*.lnk" -ErrorAction SilentlyContinue

# 6. Remove OpenClaw browser native-messaging entries and any Firefox OpenClaw profile
Remove-Item "HKCU:\Software\Google\Chrome\NativeMessagingHosts\ai.openclaw.browser_bootstrap" -Recurse -Force -ErrorAction SilentlyContinue
Remove-Item "HKCU:\Software\Microsoft\Edge\NativeMessagingHosts\ai.openclaw.browser_bootstrap" -Recurse -Force -ErrorAction SilentlyContinue
Get-ChildItem "$env:APPDATA\Mozilla\Firefox\Profiles" -Filter "*openclaw*" -ErrorAction SilentlyContinue | Remove-Item -Recurse -Force -ErrorAction SilentlyContinue

# 7. Remove OpenClaw environment variables and PATH entries
foreach ($n in "OPENCLAW_GATEWAY_TOKEN","OPENCLAW_GATEWAY_PORT","OPENCLAW_SYSTEMD_UNIT","OPENCLAW_SERVICE_MARKER","OPENCLAW_WINDOWS_TASK_NAME","OPENCLAW_WINDOWS_TASK_HIDDEN_LAUNCHER") {
  [Environment]::SetEnvironmentVariable($n,$null,"User")
}
$p = [Environment]::GetEnvironmentVariable("Path","User")
if ($p) {
  $new = (($p -split ";") | Where-Object { $_ -notmatch "openclaw" }) -join ";"
  if ($new -ne $p) { [Environment]::SetEnvironmentVariable("Path",$new,"User") }
}

# 8. Remove npm global OpenClaw if present
if (Get-Command npm -ErrorAction SilentlyContinue) { npm uninstall -g openclaw 2>$null }

# 9. Remove Tailscale completely
if (Get-Command tailscale -ErrorAction SilentlyContinue) {
  tailscale logout 2>$null
  tailscale down 2>$null
}
winget list | Select-String -Pattern "Tailscale"
# If Tailscale is listed: winget uninstall --id Tailscale.Tailscale -e --silent
# or Settings -> Apps -> Tailscale -> Uninstall (also works if winget fails)
Remove-Item -Recurse -Force "C:\Program Files\Tailscale","C:\ProgramData\Tailscale" -ErrorAction SilentlyContinue
Get-Process | Where-Object { $_.ProcessName -like "*tailscale*" } | Stop-Process -Force -ErrorAction SilentlyContinue
Get-Service | Where-Object { $_.Name -like "*tailscale*" -or $_.DisplayName -like "*Tailscale*" } | ForEach-Object { Stop-Service $_.Name -Force -ErrorAction SilentlyContinue; sc.exe delete $_.Name }
```

Also manually:
- Settings -> Apps: uninstall OpenClaw and Tailscale if still listed.
- In Edge/Chrome, remove the OpenClaw extension if it appears (IDs: comagmmjnedhfbcjbddkcadjhckiflmj, dpekdgiopieghlfmkmiodcmepfojlgdn, kcdjddhmeafeomebliikmbpblkmkfoig).
- Close any Edge window that was opened for Tailscale admin (profile was inside .openclaw).
- If OpenClaw left a folder under `C:\Users\strul` (the Windows user on this laptop) or another user, delete `C:\Users\<user>\.openclaw` there too. Check with `Get-ChildItem C:\Users -Force -Directory | ForEach-Object { Test-Path (Join-Path $_.FullName ".openclaw") }`.

Verify in PowerShell on each Windows machine:

```powershell
Get-ScheduledTask | Where-Object { $_.TaskName -like "*OpenClaw*" } | Select TaskName
Get-Service | Where-Object { $_.Name -like "*openclaw*" -or $_.DisplayName -like "*OpenClaw*" } | Select Name,Status
Get-Process | Where-Object { $_.ProcessName -like "*openclaw*" -or $_.ProcessName -like "*tailscale*" } | Select ProcessName
where.exe openclaw 2>$null; where.exe tailscale 2>$null
Test-Path "$env:USERPROFILE\.openclaw"
Get-NetTCPConnection -LocalPort 18789 -ErrorAction SilentlyContinue
Get-Service | Where-Object { $_.Name -like "*tailscale*" -or $_.DisplayName -like "*Tailscale*" } | Select Name,Status
```
Expected: no rows, `False`, nothing on port 18789, no Tailscale service. Report exact leftovers if any.

## 4. Nir's web steps (only Nir can do these)

1. Tailscale admin: open https://login.tailscale.com/admin/machines and DELETE all remaining devices from the tailnet: new-laptop-linux, new-desktop-linux, new-desktop-windows, new-laptop-windows, ilan. Also delete any leftover Tailscale auth keys under Settings -> Keys. Turn off Tailscale Serve/Funnel if anything is listed. After this the tailnet has no devices.
2. OpenRouter: DO NOT change Nir's OpenRouter account or keys. He does not want his OpenRouter changed. Removing OpenClaw on each computer stops the spending. Do not delete, rotate, replace or limit any key unless Nir explicitly asks for it.

## 5. Final report

After a machine is clean, tell Nir in one short line: machine name + "OpenClaw removed, Tailscale removed, checks clean" or list the exact leftover. Do not write tokens or keys anywhere. Do not reinstall OpenClaw, A2A, Tailscale, or any background AI automation ever again. If any future task asks for a background AI agent, stop and ask Nir first and require a hard spending limit.

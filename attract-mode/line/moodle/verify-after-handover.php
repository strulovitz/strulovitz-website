<?php
// ATTRACT MODE -- verify the laptop after the Moodle hand-over.
// Part 08, 8.6/8.4; D107, D108/D112/D117/D118, D109, D110, D111, D113, D114, D116, D119, D122, D124.
//
// Run on the laptop, in Linux, as the user that runs Moodle's PHP:
//   php /home/nir/strulovitz-website/attract-mode/line/moodle/verify-after-handover.php
//
// It changes nothing. Every failure is one plain sentence. It checks the
// Moodle-side state that the database export and the data folder carry, plus
// the Hebrew pack. It does NOT test Caddy; the hand-off has the curl commands.

define('CLI_SCRIPT', true);
require('/var/www/moodle/config.php');
require_once($CFG->libdir . '/clilib.php');
$USER = get_admin();
\core\session\manager::set_user($USER);
$fails = [];
function check(string $name, bool $ok, string $detail = '') {
    echo ($ok ? '  PASS  ' : '  FAIL  ') . $name . ($ok || $detail === '' ? '' : '  --  ' . $detail) . "\n";
    if (!$ok) { $GLOBALS['fails'][] = $name . ($detail ? ': ' . $detail : ''); }
}
function setting(string $name) { return (string)get_config('core', $name); }
function course_by_shortname(string $shortname) { global $DB; return $DB->get_record('course', ['shortname' => $shortname]); }
function category_by_idnumber(string $idnumber) { global $DB; return $DB->get_record('course_categories', ['idnumber' => $idnumber]); }
function guest_on(stdClass $course): bool {
    foreach (enrol_get_instances($course->id, false) as $i) { if ($i->enrol === 'guest') { return (int)$i->status === ENROL_INSTANCE_ENABLED; } }
    return false;
}
function has_meta(stdClass $course, int $linked): bool {
    foreach (enrol_get_instances($course->id, false) as $i) { if ($i->enrol === 'meta' && (int)$i->customint1 === $linked && (int)$i->status === ENROL_INSTANCE_ENABLED) { return true; } }
    return false;
}

echo "THE LAPTOP AFTER THE HAND-OVER\n";
check('site full name is סטרולוביץ - קסם ה AI', setting('fullname') === 'סטרולוביץ - קסם ה AI', 'it says [' . setting('fullname') . ']');
check('site short name is סטרולוביץ', setting('shortname') === 'סטרולוביץ', 'it says [' . setting('shortname') . ']');
check('site default language is Hebrew', setting('lang') === 'he', 'it is [' . setting('lang') . ']');
check('language autodetection is OFF', (int)setting('autolang') === 0, 'it is [' . setting('autolang') . ']');
check('the language menu is OFF', (int)setting('langmenu') === 0, 'it is [' . setting('langmenu') . ']');
$guest = $DB->get_record('user', ['id' => $CFG->siteguest]);
check('the guest account language is Hebrew', $guest && $guest->lang === 'he', 'it is [' . ($guest->lang ?? 'none') . ']');
$site = get_course(SITEID);
check('the site home course language is Hebrew', $site->lang === 'he', 'it is [' . $site->lang . ']');
$sm = get_string_manager();
check('the Hebrew language pack is installed', isset($sm->get_list_of_translations()['he']), 'he is not in the translations list');
check('the Hebrew language folder is on disk', is_dir($CFG->dataroot . '/lang/he'), 'missing ' . $CFG->dataroot . '/lang/he');
check('the browser title uses the short name', setting('sitenameintitle') === 'shortname', 'it is [' . setting('sitenameintitle') . ']');
check('the top header carries the long name', strpos(setting('additionalhtmlhead'), 'navbar-brand::after') !== false && strpos(setting('additionalhtmlhead'), 'סטרולוביץ - קסם ה AI') !== false, 'additionalhtmlhead does not carry the brand CSS');

$school = category_by_idnumber('school');
$military = category_by_idnumber('military');
$career = category_by_idnumber('career');
$startup = category_by_idnumber('startup');
check('the school category has the backpack emoji', $school && strpos($school->name, '🎒') !== false, 'it says [' . ($school->name ?? 'missing') . ']');
check('the four doors exist', $school && $military && $career && $startup, 'one or more of school/military/career/startup is missing');
if ($school) { check('the school door is visible', (int)$school->visible === 1); }
if ($military) { check('the military door is visible', (int)$military->visible === 1); }
if ($career) { check('the career door is visible', (int)$career->visible === 1); }
if ($startup) { check('the startup door is visible', (int)$startup->visible === 1); }

$expected = [
  'free-play' => ['full' => 'Free Play 🎮', 'cat' => $school, 'sort' => 2, 'guest' => true],
  'insert-coin' => ['full' => 'Insert Coin 🪙', 'cat' => $school, 'sort' => 3, 'guest' => false],
  'loot-and-booty' => ['full' => 'Loot & Booty 🏴‍☠️', 'cat' => $military, 'sort' => 4, 'guest' => true],
  'pieces-of-eight' => ['full' => 'Pieces of Eight 💰', 'cat' => $military, 'sort' => 5, 'guest' => false],
  'open-bench' => ['full' => 'Open Bench 🛠️', 'cat' => $career, 'sort' => 6, 'guest' => true],
  'simulation-vault' => ['full' => 'Simulation Vault 🕹️', 'cat' => $career, 'sort' => 7, 'guest' => false],
  '2024-snapshot' => ['full' => 'The 2024 Snapshot 🗞️', 'cat' => $startup, 'sort' => 8, 'guest' => true],
  'frontiers-of-today' => ['full' => 'Frontiers of Today 🚀', 'cat' => $startup, 'sort' => 9, 'guest' => false],
];
foreach ($expected as $shortname => $want) {
  $c = course_by_shortname($shortname);
  check("course {$shortname} exists", $c !== false, 'missing');
  if (!$c) { continue; }
  check("course {$shortname} full name is {$want['full']}", $c->fullname === $want['full'], 'it says [' . $c->fullname . ']');
  check("course {$shortname} language is Hebrew", $c->lang === 'he', 'it is [' . $c->lang . ']');
  check("course {$shortname} is in the right category", $want['cat'] && (int)$c->category === (int)$want['cat']->id, 'it is in category ' . $c->category);
  check("course {$shortname} sort order is {$want['sort']}", (int)$c->sortorder === $want['sort'], 'it is ' . $c->sortorder);
  check("course {$shortname} guest access is " . ($want['guest'] ? 'on' : 'off'), guest_on($c) === $want['guest']);
}
$onecoin = $DB->get_record('course', ['idnumber' => 'am-membership']);
if ($onecoin && $onecoin->id) {
  foreach (['insert-coin', 'pieces-of-eight', 'simulation-vault', 'frontiers-of-today'] as $shortname) {
    $c = course_by_shortname($shortname);
    check("{$shortname} is meta-enrolled from One Coin", $c && has_meta($c, (int)$onecoin->id));
  }
}

$scorms = $DB->get_records('scorm');
$names = array_map(fn($s) => $s->name, array_values($scorms));
check('the Guide is a separate SCORM package', count(array_filter($names, fn($n) => strpos($n, '📖 Guide') !== false)) === 1);
check('the toy is a separate SCORM package', count(array_filter($names, fn($n) => strpos($n, '🎮 The Toy') !== false)) === 1);
check('the quiz is a separate SCORM package', count(array_filter($names, fn($n) => strpos($n, '🎯 The Challenge') !== false)) === 1);
check('the old combined Challenge is gone', count(array_filter($names, fn($n) => strpos($n, '🎮 Challenge —') !== false)) === 0);

$loot = course_by_shortname('loot-and-booty');
if ($loot) {
  $kali = array_filter($DB->get_records('url', ['course' => $loot->id]), fn($u) => strpos($u->name, 'סרטלוביץ') !== false || strpos($u->name, 'סטרולוביץ') !== false);
  check('Loot & Booty has the six Kali tutorials', count($kali) === 6, 'it has ' . count($kali));
  check('the Kali section label exists', $DB->get_record('label', ['course' => $loot->id, 'name' => 'Kali Linux tutorials 🏴‍☠️💻']) !== false);
}
$free = course_by_shortname('free-play');
if ($free) {
  check('Free Play has the video', $DB->get_record('url', ['course' => $free->id]) !== false);
  check('Free Play has the Guide SCORM', $DB->get_record('scorm', ['course' => $free->id]) !== false);
}
$site_home = $DB->get_record('course', ['id' => SITEID], '*', MUST_EXIST);
check('the site home course summary carries the eight-course list', strpos($site_home->summary, 'The eight courses') !== false && strpos($site_home->summary, 'Simulation Vault') !== false);
$site_label = $DB->get_record('label', ['course' => SITEID, 'name' => 'Attract Mode 🎮']);
check('the site home label carries the default front page', $site_label && strpos($site_label->intro, 'STRULOVITZ FRONT PAGE') !== false);
$pagemodule = $DB->get_field('modules', 'id', ['name' => 'page']);
$st_page = $DB->get_record('page', ['course' => SITEID, 'name' => 'Silver Tongue - The Overview Comic']);
check('the Silver Tongue comics Page exists', $st_page !== false, 'missing');
$st_cm = ($st_page && $pagemodule) ? $DB->get_record('course_modules', ['course' => SITEID, 'module' => $pagemodule, 'instance' => $st_page->id]) : false;
check('the Silver Tongue Page is linked from the site home', $site_label && $st_cm && strpos($site_label->intro, '/mod/page/view.php?id=' . $st_cm->id) !== false, 'the front page does not carry the Page URL');
check('the Silver Tongue Page is stealth (not in the course list)', $st_cm && (int)$st_cm->visible === 1 && (int)$st_cm->visibleoncoursepage === 0, 'visible=' . ($st_cm->visible ?? '?') . ' oncourse=' . ($st_cm->visibleoncoursepage ?? '?'));
check('the Silver Tongue Page carries the hero and the twelve panels', $st_page && strpos($st_page->content, '/am/images/silver-tongue/hero.png') !== false && strpos($st_page->content, 'The story in one comic') !== false && strpos($st_page->content, 'The Moment') !== false && strpos($st_page->content, '12. To Be Continued') !== false && strpos($st_page->content, 'Where to go next') !== false, 'the page content is incomplete');
$hero_at = $site_label ? strpos($site_label->intro, 'SILVER TONGUE - THE NEW PROJECT') : false;
$scene_at = $site_label ? strpos($site_label->intro, 'SCENE 01 - THE HERO') : false;
check('the site home opens with the Silver Tongue hero', $hero_at !== false && $scene_at !== false && $hero_at < $scene_at, 'the hero is not before the old front page');
$hero_file = dirname(__DIR__, 2) . '/public/images/silver-tongue/hero.png';
check('the Silver Tongue hero image is on disk', is_file($hero_file), 'missing ' . $hero_file);
check('the open no-login Guide link is gone', $DB->get_record('url', ['name' => '📖 Read the Guide (no login)']) === false);

echo "\n";
if ($fails) { echo count($fails) . " failure(s).\n"; exit(1); }
echo "All hand-over checks passed on this PC.\n";

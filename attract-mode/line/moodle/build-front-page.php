<?php
// ATTRACT MODE -- the front page text and pictures above the course list.
// Part 08, 8.4. Run from the serving PC, in Linux, as the user that runs
// Moodle's PHP:
//   php /home/nir/strulovitz-website/attract-mode/line/moodle/build-front-page.php
//
// It turns on the site home's topic section (the "Include a topic section"
// setting, stored as numsections) and adds one Text and media area (a label)
// above the course list. It is idempotent. It never prints a password.

define('CLI_SCRIPT', true);
require('/var/www/moodle/config.php');
require_once($CFG->libdir . '/clilib.php');
require_once($CFG->dirroot . '/course/lib.php');
require_once($CFG->dirroot . '/course/modlib.php');

$USER = get_admin();
\core\session\manager::set_user($USER);

set_config('numsections', 1);

$course = get_course(SITEID);
$COURSE = $course;
$course->numsections = 1;
update_course($course);

$PAGE = new moodle_page();
$PAGE->set_context(context_course::instance(SITEID));
$PAGE->set_course($course);
$PAGE->set_url('/course/view.php', ['id' => SITEID]);
$PAGE->set_pagelayout('incourse');

if (!$DB->get_records('course_sections', ['course' => SITEID])) {
    course_create_section(SITEID, 1);
}
$section = $DB->get_record('course_sections', ['course' => SITEID, 'section' => 1], '*', MUST_EXIST);

$name = 'Attract Mode 🎮';
$school = $DB->get_record('course_categories', ['idnumber' => 'school']);
$military = $DB->get_record('course_categories', ['idnumber' => 'military']);
$career = $DB->get_record('course_categories', ['idnumber' => 'career']);
$startup = $DB->get_record('course_categories', ['idnumber' => 'startup']);
$membership = $DB->get_record('course', ['idnumber' => 'am-membership']);
$html = '<h2>Attract Mode 🎮✨</h2>'
    . '<p><img src="' . $CFG->wwwroot . '/am/images/category-attract-mode.png" alt="Attract Mode -- every school subject works at a game studio." style="max-width:100%;height:auto;border-radius:10px"></p>'
    . '<p><strong>Every school subject works at a game studio.</strong> 🎬🧮</p>'
    . '<p>5 דולר 💵 (16.50 ₪), פעם אחת, כמו כוס קפה ☕<br>לא משנה איזה קורס בתשלום משך אתכם: משלמים פעם אחת, וכל ארבעת הקורסים בתשלום נפתחים 🔑🔑🔑🔑</p>'
    . '<p><a class="btn btn-primary" href="' . $CFG->wwwroot . '/enrol/index.php?id=' . ($membership ? $membership->id : 11) . '">🪙 להכניס מטבע ולפתוח את כל הארבעה</a></p>'
    . ($school ? '<p>🏫 <a href="' . $CFG->wwwroot . '/course/index.php?categoryid=' . $school->id . '">For School — Sciences through Gaming: Free Play (free) and Insert Coin (paid). 🎮</a></p>' : '')
    . ($military ? '<p>🏴‍☠️ <a href="' . $CFG->wwwroot . '/course/index.php?categoryid=' . $military->id . '">For Military — Cyber through Puzzles: Loot &amp; Booty (free) and Pieces of Eight (paid). 🏴‍☠️</a></p>' : '')
    . ($career ? '<p>🛠️ <a href="' . $CFG->wwwroot . '/course/index.php?categoryid=' . $career->id . '">For Career — Technology through Art: Open Bench (free) and Simulation Vault (paid). 🎨</a></p>' : '')
    . ($startup ? '<p>🚀 <a href="' . $CFG->wwwroot . '/course/index.php?categoryid=' . $startup->id . '">For Life — Startup through Inventions: The 2024 Snapshot (free) and Frontiers of Today (paid). 🗞️</a></p>' : '');
    '<h3>The eight courses, in order 🎮</h3><ol>' .
    '<li>🎒 <a href="' . $CFG->wwwroot . '/course/view.php?id=2">Free Play 🎮</a> — free</li>' .
    '<li>🎒 <a href="' . $CFG->wwwroot . '/course/view.php?id=3">Insert Coin 🪙</a> — paid</li>' .
    '<li>🪖 <a href="' . $CFG->wwwroot . '/course/view.php?id=5">Loot &amp; Booty 🏴‍☠️</a> — free</li>' .
    '<li>🪖 <a href="' . $CFG->wwwroot . '/course/view.php?id=6">Pieces of Eight 💰</a> — paid</li>' .
    '<li>💼 <a href="' . $CFG->wwwroot . '/course/view.php?id=7">Open Bench 🛠️</a> — free</li>' .
    '<li>💼 <a href="' . $CFG->wwwroot . '/course/view.php?id=8">Simulation Vault 🕹️</a> — paid</li>' .
    '<li>💡 <a href="' . $CFG->wwwroot . '/course/view.php?id=9">The 2024 Snapshot 🗞️</a> — free</li>' .
    '<li>💡 <a href="' . $CFG->wwwroot . '/course/view.php?id=10">Frontiers of Today 🚀</a> — paid</li>' .
    '</ol>';

$existing = $DB->get_record('label', ['course' => SITEID, 'name' => $name]);
if ($existing) {
    $existing->intro = $html;
    $existing->introformat = FORMAT_HTML;
    $existing->timemodified = time();
    $DB->update_record('label', $existing);
    echo "updated front page label\n";
} else {
    $module = $DB->get_record('modules', ['name' => 'label'], '*', MUST_EXIST);
    $data = (object)[
        'modulename' => 'label', 'module' => $module->id, 'course' => SITEID,
        'section' => 1, 'visible' => 1, 'name' => $name,
        'introeditor' => ['text' => $html, 'format' => FORMAT_HTML, 'itemid' => 0],
        'cmidnumber' => '', 'groupmode' => 0, 'groupingid' => 0,
        'completion' => 0, 'completionview' => 0, 'completionexpected' => 0,
        'showdescription' => 0, 'downloadcontent' => 1, 'lang' => '',
    ];
    add_moduleinfo($data, $course);
    echo "added front page label\n";
}

// The browser title stays the short name; the top header/navbar brand shows the long name.
$brandcss = '<style>
.navbar-brand { font-size: 0 !important; }
.navbar-brand::after {
  content: "סטרולוביץ - קסם ה AI";
  font-size: 20px; font-weight: 700; line-height: 1.2;
  direction: rtl; unicode-bidi: isolate; display: inline-block;
  white-space: nowrap;
}
@media (max-width: 767.98px) {
  .navbar-brand { display: flex !important; font-size: 0 !important; }
  .navbar-brand::after { font-size: 15px; font-weight: 700; direction: rtl; unicode-bidi: isolate; display: inline-block; white-space: nowrap; }
}
</style>';
$existinghead = (string)get_config('core', 'additionalhtmlhead');
if (strpos($existinghead, 'navbar-brand::after') === false) { set_config('additionalhtmlhead', $existinghead . "\n" . $brandcss); }

purge_all_caches();

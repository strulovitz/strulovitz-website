<?php
// ATTRACT MODE -- the four categories and their free and paid courses.
// Part 08, 8.4; D106/D107. Run from the serving PC, in Linux, as the user that
// runs Moodle's PHP:
//   php /home/nir/strulovitz-website/attract-mode/line/moodle/build-categories.php
//
// It is idempotent. One free course and one paid course in each category. The
// free courses are open to guests. The four paid courses each meta-link to the
// Membership course, so one payment of 16.50 ILS opens all four. It never
// prints a password.

define('CLI_SCRIPT', true);
require('/var/www/moodle/config.php');
require_once($CFG->libdir . '/clilib.php');
require_once($CFG->libdir . '/filelib.php');
require_once($CFG->dirroot . '/course/lib.php');
require_once($CFG->dirroot . '/mod/label/lib.php');
require_once($CFG->dirroot . '/mod/url/lib.php');
require_once($CFG->dirroot . '/enrol/meta/lib.php');

$USER = get_admin();
\core\session\manager::set_user($USER);
$AM = '/home/nir/strulovitz-website/attract-mode';
$IMAGES = $AM . '/packages/images';

function am_category(string $name, string $idnumber, string $summary, string $img, int $sortorder): core_course_category {
    global $DB, $IMAGES;
    $cat = $DB->get_record('course_categories', ['idnumber' => $idnumber]);
    if (!$cat) { $cat = $DB->get_record('course_categories', ['name' => $name]); }
    if (!$cat) {
        $cat = core_course_category::create((object)[
            'name' => $name, 'idnumber' => $idnumber, 'description' => $summary,
            'descriptionformat' => FORMAT_HTML, 'visible' => 1, 'sortorder' => $sortorder,
        ]);
        echo "created category $name id {$cat->id}\n";
    } else {
        $cat->name = $name; $cat->idnumber = $idnumber; $cat->description = $summary;
        $cat->descriptionformat = FORMAT_HTML; $cat->visible = 1; $cat->sortorder = $sortorder;
        $DB->update_record('course_categories', $cat);
        echo "updated category $name id {$cat->id}\n";
    }
    $ctx = context_coursecat::instance($cat->id);
    $fs = get_file_storage();
    $fs->delete_area_files($ctx->id, 'coursecat', 'image', 0);
    $fs->create_file_from_pathname([
        'contextid' => $ctx->id, 'component' => 'coursecat', 'filearea' => 'image',
        'itemid' => 0, 'filepath' => '/', 'filename' => basename($img),
    ], $img);
    return core_course_category::get($cat->id);
}

function am_course(string $shortname, string $fullname, int $category, string $summary, bool $guest, int $sortorder, string $img): stdClass {
    global $DB, $IMAGES;
    $course = $DB->get_record('course', ['shortname' => $shortname]);
    if (!$course) { $course = $DB->get_record('course', ['fullname' => $fullname]); }
    if (!$course) {
        $course = create_course((object)[
            'fullname' => $fullname, 'shortname' => $shortname, 'category' => $category,
            'summary' => $summary, 'summaryformat' => FORMAT_HTML, 'format' => 'topics',
            'numsections' => 1, 'visible' => 1, 'startdate' => time(), 'enablecompletion' => 1,
        ]);
        echo "created course $shortname id {$course->id}\n";
    } else {
        $course->fullname = $fullname; $course->shortname = $shortname; $course->category = $category;
        $course->summary = $summary; $course->summaryformat = FORMAT_HTML; $course->visible = 1;
        $course->sortorder = $sortorder;
        update_course($course);
        echo "updated course $shortname id {$course->id}\n";
    }
    $course = get_course($course->id);
    $course->sortorder = $sortorder;
    $DB->update_record('course', $course);
    $guestplugin = enrol_get_plugin('guest');
    $hasguest = false;
    foreach (enrol_get_instances($course->id, false) as $inst) {
        if ($inst->enrol === 'guest') { $inst->status = $guest ? ENROL_INSTANCE_ENABLED : ENROL_INSTANCE_DISABLED; $DB->update_record('enrol', $inst); $hasguest = true; }
    }
    if ($guest && !$hasguest) { $guestplugin->add_instance($course, ['status' => ENROL_INSTANCE_ENABLED]); }
    $ctx = context_course::instance($course->id);
    $fs = get_file_storage();
    $fs->delete_area_files($ctx->id, 'course', 'overviewfiles', 0);
    $fs->create_file_from_pathname([
        'contextid' => $ctx->id, 'component' => 'course', 'filearea' => 'overviewfiles',
        'itemid' => 0, 'filepath' => '/', 'filename' => basename($img),
    ], $img);
    return $course;
}

function am_label(stdClass $course, string $name, string $html): void {
    global $DB;
    if ($DB->get_record('label', ['course' => $course->id, 'name' => $name])) { return; }
    $section = $DB->get_record('course_sections', ['course' => $course->id, 'section' => 1]);
    if (!$section) { $section = course_create_section($course->id, 1); }
    $label = (object)['course' => $course->id, 'name' => $name, 'intro' => $html,
        'introformat' => FORMAT_HTML, 'timemodified' => time()];
    $label->id = label_add_instance($label);
    $module = $DB->get_record('modules', ['name' => 'label'], '*', MUST_EXIST);
    $cm = (object)['course' => $course->id, 'module' => $module->id, 'instance' => $label->id,
        'section' => 0, 'visible' => 1, 'visibleoncoursepage' => 1, 'added' => time(),
        'completion' => 0, 'completionview' => 0, 'completionexpected' => 0,
        'showdescription' => 0, 'groupmode' => 0, 'groupingid' => 0];
    $cm->id = add_course_module($cm);
    $DB->update_record('course_modules', $cm);
    course_add_cm_to_section($course->id, $cm->id, $section->section);
}

function am_url(stdClass $course, stdClass $section, string $name, string $url): void {
    global $DB;
    if ($DB->get_record('url', ['course' => $course->id, 'name' => $name])) { return; }
    $module = $DB->get_record('modules', ['name' => 'url'], '*', MUST_EXIST);
    $rec = (object)['course' => $course->id, 'name' => $name, 'externalurl' => $url,
        'display' => 1, 'popupwidth' => 1280, 'popupheight' => 720,
        'intro' => '<p>The full tutorial. Press play. 🎥</p>', 'introformat' => FORMAT_HTML,
        'timemodified' => time()];
    $rec->id = url_add_instance($rec, null);
    $cm = (object)['course' => $course->id, 'module' => $module->id, 'instance' => $rec->id,
        'section' => 0, 'visible' => 1, 'visibleoncoursepage' => 1, 'added' => time(),
        'completion' => 0, 'completionview' => 0, 'completionexpected' => 0,
        'showdescription' => 0, 'groupmode' => 0, 'groupingid' => 0];
    $cm->id = add_course_module($cm);
    $DB->update_record('course_modules', $cm);
    course_add_cm_to_section($course->id, $cm->id, $section->section);
}

function am_paid_meta(stdClass $course, int $insertid): void {
    global $DB;
    foreach (enrol_get_instances($course->id, false) as $inst) {
        if ($inst->enrol === 'meta' && $inst->customint1 == $insertid) { return; }
    }
    $plugin = enrol_get_plugin('meta');
    if (!$plugin) { echo "meta enrolment plugin not available\n"; return; }
    $plugin->add_instance($course, ['customint1' => $insertid, 'customint2' => 0,
        'status' => ENROL_INSTANCE_ENABLED]);
    enrol_meta_sync($course->id, false);
    echo "meta enrolment from Insert Coin into {$course->shortname}\n";
}

$school_summary = '<p>For School is the first door of the studio: sciences through gaming. 🏫🎮 Every school subject works at a game studio: maths, physics, chemistry, biology and computer science, one real game moment and one real olympiad problem at a time. 🧮✨ The free course, Free Play, holds the full beginning broadcast and the Guide. 📖 The paid course, Insert Coin, holds the toy and the Challenge for every Level; one payment unlocks all four paid courses. 🪙</p>';
$military_summary = '<p>For Military is the second door of the studio: cyber through puzzles. 🏴‍☠️💻 The free course, Loot &amp; Booty, holds the Kali Linux tutorials, parts 1, 1.5, 2, 3, 4 and 5 and the first footsteps. 🎥 The paid course, Pieces of Eight, holds the deeper puzzles and the scored Challenges; one payment unlocks all four paid courses. 🪙</p>';
$career_summary = '<p>For Career is the third door of the studio: technology through art. 🛠️🎥 The free course, Open Bench, is a binge and marathon vault of makers and DIY sources, for inspiration and a rough idea of how electronics, 3D printing and small projects work. 📚 The paid course, Simulation Vault, teaches the small projects in more detail using simulation software for electronic circuits and 3D printed parts. 🖥️ One payment unlocks all four paid courses. 🪙</p>';
$startup_summary = '<p>For Life is the fourth door of the studio: startup through inventions. 🚀🗞️ The free course, The 2024 Snapshot, is a time capsule from 2024, when the final printed issues collected what was known about robots, Mars and the rest of technology. 🤖 The paid course, Frontiers of Today, holds the most cutting-edge news and lets the AI test whether the 2024 predictions succeeded and what might happen if we project today\'s innovations into the future. 🔍 One payment unlocks all four paid courses. 🪙</p>';

$membership = $DB->get_record('course', ['idnumber' => 'am-membership']);
$payurl = $membership ? $CFG->wwwroot . '/enrol/index.php?id=' . $membership->id : '';
$paylink = $payurl ? '<p><a class="btn btn-primary" href="' . $payurl . '">🪙 מטבע אחד פותח את כל ארבעת הקורסים: 16.50 ₪, פעם אחת 👉 לתשלום</a></p>' : '';

$school = am_category('🎒 For School — Sciences through Gaming', 'school', $school_summary, $IMAGES . '/category-school.png', 1);
$military = am_category('🪖 For Military — Cyber through Puzzles', 'military', $military_summary, $IMAGES . '/category-military.png', 2);
$career = am_category('💼 For Career — Technology through Art', 'career', $career_summary, $IMAGES . '/category-career.png', 3);
$startup = am_category('💡 For Life — Startup through Inventions', 'startup', $startup_summary, $IMAGES . '/category-startup.png', 4);

$free = am_course('free-play', 'Free Play 🎮', $school->id, '<p>Free Play is the open door to the school studio: all the STEM topics — maths, physics, chemistry, biology and computer science — one real game moment and one real olympiad problem at a time. 🎮🧮 Every Level starts from “How did they do that?” and walks you by the hand to the idea, the plain numbers and the Boss. 🌱🏕️ The Guide is free; the toy and the Challenge are the paid parts in Insert Coin. 🪙</p>', true, 2, $IMAGES . '/course-free-play.png');
$insert = am_course('insert-coin', 'Insert Coin 🪙', $school->id, '<p>Insert Coin is the paid door of the school studio: the toy and the Challenge for every Level, across all the STEM topics. 🎮🎯</p><p>מטבע אחד פותח את כל ארבעת הקורסים בתשלום 🔑🔑🔑🔑</p>' . $paylink, false, 3, $IMAGES . '/course-insert-coin.png');
$loot = am_course('loot-and-booty', 'Loot & Booty 🏴‍☠️', $military->id, '<p>Loot &amp; Booty is the free door to the military studio: the Kali Linux tutorials, parts 1, 1.5, 2, 3, 4 and 5 and the first footsteps, one small step at a time. 🏴‍☠️💻 You learn how the tools work by using them, with no promise that you must become an expert. 🧭 The paid course, Pieces of Eight, holds the deeper puzzles and the scored Challenges in Insert Coin. 🪙</p>', true, 4, $IMAGES . '/course-loot-and-booty.png');
$pieces = am_course('pieces-of-eight', 'Pieces of Eight 💰', $military->id, '<p>Pieces of Eight is the paid door of the military studio: the deeper puzzles and the scored Challenges for every Level, across all the cyber topics. 🏴‍☠️🎯</p><p>נפתח באותו מטבע אחד 🔑</p>' . $paylink, false, 5, $IMAGES . '/course-pieces-of-eight.png');
$bench = am_course('open-bench', 'Open Bench 🛠️', $career->id, '<p>Open Bench is the free door to the career studio: a binge and marathon vault of makers and DIY sources, for inspiration and a rough idea of how electronics, 3D printing and small projects work. 🛠️🎥 You watch and read the makers in their own words, and you see the first footsteps. 👣 The paid course, Simulation Vault, teaches the small projects in more detail using simulation software. 🖥️</p>', true, 6, $IMAGES . '/course-open-bench.png');
$vault = am_course('simulation-vault', 'Simulation Vault 🕹️', $career->id, '<p>Simulation Vault is the paid door of the career studio: the small projects in more detail, using simulation software for electronic circuits and 3D printed parts. 🛠️🖥️</p>' . $paylink, false, 7, $IMAGES . '/course-simulation-vault.png');
$snapshot = am_course('2024-snapshot', 'The 2024 Snapshot 🗞️', $startup->id, '<p>The 2024 Snapshot is the free door to the startup studio: a time capsule from 2024, when the final printed issues collected what was known about robots, Mars and the rest of technology. 🗞️🤖 You see the world as it looked then, and you keep it beside today. 📸 The paid course, Frontiers of Today, tests those predictions against the present. 🔍</p>', true, 8, $IMAGES . '/course-2024-snapshot.png');
$frontiers = am_course('frontiers-of-today', 'Frontiers of Today 🚀', $startup->id, '<p>Frontiers of Today is the paid door of the startup studio: the most cutting-edge news of technology, and an AI analysis of whether the 2024 time capsule predicted the present. 🔍🤖 It deduces what might happen if we project today\'s innovations into the future, in each field of STEM. 🚀</p>' . $paylink, false, 9, $IMAGES . '/course-frontiers-of-today.png');

am_label($loot, 'Kali Linux tutorials 🏴‍☠️💻', '<p>The Kali Linux tutorials, parts 1, 1.5, 2, 3, 4 and 5, are placed here when Nir gives their YouTube addresses. 🎥 Each one is a short free lesson: what the tool is, how to use it, and what it teaches about the real thing. 🏴‍☠️✨ The deeper puzzles and the scored Challenges are in Pieces of Eight, the paid course. 🪙</p>');

$section = $DB->get_record('course_sections', ['course' => $loot->id, 'section' => 1], '*', MUST_EXIST);
$videos = [
    ['סטרולוביץ - חתיכות של שמונה - לינוקס ואינטיליגנציה מלאכותית להאקרים אתיים - חלק 1', 'https://www.youtube.com/watch?v=vyCl6KT0kLU'],
    ['סטרולוביץ - חתיכות של שמונה - לינוקס ואינטיליגנציה מלאכותית להאקרים אתיים - חלק 1.5', 'https://www.youtube.com/watch?v=TWUnHmyr4oo'],
    ['סטרולוביץ - חתיכות של שמונה - לינוקס ואינטיליגנציה מלאכותית להאקרים אתיים - חלק 2', 'https://www.youtube.com/watch?v=f8GOqrgazSA'],
    ['סטרולוביץ - חתיכות של שמונה - לינוקס ואינטיליגנציה מלאכותית להאקרים אתיים - חלק 3', 'https://www.youtube.com/watch?v=OsRILmbRDSs'],
    ['סטרולוביץ - חתיכות של שמונה - לינוקס ואינטיליגנציה מלאכותית להאקרים אתיים - חלק 4', 'https://www.youtube.com/watch?v=rZXF2Wj8r6s'],
    ['סטרולוביץ - חתיכות של שמונה - לינוקס ואינטיליגנציה מלאכותית להאקרים אתיים - חלק 5', 'https://www.youtube.com/watch?v=Vwo4RsI8W24'],
];
foreach ($videos as [$name, $url]) { am_url($loot, $section, $name, $url); }
am_label($pieces, 'The first puzzle 🏴‍☠️', '<p>The deeper puzzles and the scored Challenges are being prepared. 🏴‍☠️🎯 The free tutorials are in Loot &amp; Booty. 🎥</p>');
am_label($bench, 'The makers and DIY sources 📚', '<p>The binge and marathon list of makers and DIY sources is being prepared. 🛠️🎥 The small projects in simulation software are in Simulation Vault, the paid course. 🖥️</p>');
am_label($vault, 'The first small project 🛠️', '<p>The first small project in simulation software is being prepared. 🛠️🖥️ The free makers and DIY sources are in Open Bench. 📚</p>');
am_label($snapshot, 'The 2024 time capsule 🗞️', '<p>The 2024 snapshot is being prepared: robots, Mars and the rest of technology as the final printed issues saw them. 🤖🚀 The AI test of those predictions is in Frontiers of Today, the paid course. 🔍</p>');
am_label($frontiers, 'The first projection 🚀', '<p>The first projection is being prepared: the cutting-edge news, and the AI test of the 2024 predictions. 🔍🤖 The free 2024 snapshot is in The 2024 Snapshot. 📸</p>');

if ($membership) {
    foreach ([$insert, $pieces, $vault, $frontiers] as $paidcourse) {
        am_paid_meta($paidcourse, $membership->id);
    }
}

// Hide the stock "Category 1" so the four doors are the whole front.
$stock = $DB->get_record('course_categories', ['id' => 1]);
if ($stock && $stock->name === 'Category 1') { $stock->visible = 0; $DB->update_record('course_categories', $stock); echo "hid Category 1\n"; }

// The site home label: four doors and one payment.
$site_label = $DB->get_record('label', ['course' => SITEID, 'name' => 'Attract Mode 🎮']);
$site_html = '<h2>Attract Mode 🎮✨</h2>' .
    '<p><img src="' . $CFG->wwwroot . '/am/images/category-attract-mode.png" alt="Attract Mode -- every school subject works at a game studio." style="max-width:100%;height:auto;border-radius:10px"></p>' .
    '<p><strong>Every school subject works at a game studio.</strong> 🎬🧮</p>' .
    '<p>5 דולר 💵 (16.50 ₪), פעם אחת, כמו כוס קפה ☕<br>לא משנה איזה קורס בתשלום משך אתכם: משלמים פעם אחת, וכל ארבעת הקורסים בתשלום נפתחים 🔑🔑🔑🔑</p>' .
    '<p><a class="btn btn-primary" href="' . $CFG->wwwroot . '/enrol/index.php?id=' . ($membership ? $membership->id : 11) . '">🪙 להכניס מטבע ולפתוח את כל הארבעה</a></p>' .
    '<p>🏫 <a href="' . $CFG->wwwroot . '/course/index.php?categoryid=' . $school->id . '">For School — Sciences through Gaming: Free Play (free) and Insert Coin (paid). 🎮</a></p>' .
    '<p>🏴‍☠️ <a href="' . $CFG->wwwroot . '/course/index.php?categoryid=' . $military->id . '">For Military — Cyber through Puzzles: Loot &amp; Booty (free) and Pieces of Eight (paid). 🏴‍☠️</a></p>' .
    '<p>🛠️ <a href="' . $CFG->wwwroot . '/course/index.php?categoryid=' . $career->id . '">For Career — Technology through Art: Open Bench (free) and Simulation Vault (paid). 🎨</a></p>' .
    '<p>💡 <a href="' . $CFG->wwwroot . '/course/index.php?categoryid=' . $startup->id . '">For Life — Startup through Inventions: The 2024 Snapshot (free) and Frontiers of Today (paid). 🗞️</a></p>' .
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
if ($site_label) { $site_label->intro = $site_html; $site_label->introformat = FORMAT_HTML; $DB->update_record('label', $site_label); echo "updated site home label\n"; }
$site = get_course(SITEID);
$site->summary = $site_html; $site->summaryformat = FORMAT_HTML; $DB->update_record('course', $site);

rebuild_course_cache(SITEID, true);
foreach ([$free, $insert, $loot, $pieces, $vault, $bench, $snapshot, $frontiers] as $c) { rebuild_course_cache($c->id, true); }
echo "FOUR DOORS\n";
foreach ([$school, $military, $career, $startup] as $c) { echo "{$c->name} https://www.strulovitz.org/course/index.php?categoryid={$c->id}\n"; }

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

<?php
// ATTRACT MODE -- the first Level in Moodle. Part 08, 8.9.
//
// Run from the serving PC, in Linux, as the user that runs Moodle's PHP:
//   php /home/nir/strulovitz-website/attract-mode/line/moodle/build-first-level.php
//
// It is idempotent: a second run changes nothing. It never prints or writes a
// password. It builds the category, the free course, the paid course, the Level
// section, the video, the Guide, the Challenge, the pictures and the front page
// summary. The packages are the zips built by "am level pack".

define('CLI_SCRIPT', true);
require('/var/www/moodle/config.php');
require_once($CFG->libdir . '/clilib.php');
require_once($CFG->libdir . '/filelib.php');
require_once($CFG->dirroot . '/course/lib.php');
require_once($CFG->dirroot . '/mod/label/lib.php');
require_once($CFG->dirroot . '/mod/url/lib.php');
require_once($CFG->dirroot . '/mod/scorm/lib.php');

$admin = get_admin();
$USER = $admin;
\core\session\manager::set_user($USER);

$AM = '/home/nir/strulovitz-website/attract-mode';
$LEVEL = 'silent-hill-2';
$VIDEO = 'https://www.youtube.com/watch?v=aW7qt7-wqG8';
$OPEN_GUIDE = $CFG->wwwroot . '/am/guide/silent-hill-2/index.html';
$GUIDE_ZIP = $AM . '/packages/level-silent-hill-2/guide.zip';
$TOY_ZIP = $AM . '/packages/level-silent-hill-2/toy.zip';
$QUIZ_ZIP = $AM . '/packages/level-silent-hill-2/quiz.zip';
$CAT_IMG = $AM . '/packages/images/category-attract-mode.png';

function am_course_by_shortname(string $shortname) {
    global $DB;
    return $DB->get_record('course', ['shortname' => $shortname]);
}

function am_ensure_course(string $shortname, string $fullname, int $categoryid, string $summary, bool $guest): stdClass {
    global $DB;
    $course = am_course_by_shortname($shortname);
    if (!$course) {
        $course = create_course((object)[
            'fullname' => $fullname, 'shortname' => $shortname, 'category' => $categoryid,
            'summary' => $summary, 'summaryformat' => FORMAT_HTML, 'format' => 'topics',
            'numsections' => 1, 'visible' => 1, 'startdate' => time(), 'enablecompletion' => 1,
        ]);
        echo "created course $shortname id {$course->id}\n";
    } else {
        $course->fullname = $fullname;
        $course->summary = $summary;
        $course->summaryformat = FORMAT_HTML;
        $course->visible = 1;
        update_course($course);
        echo "updated course $shortname id {$course->id}\n";
    }
    foreach (enrol_get_instances($course->id, false) as $inst) {
        if ($inst->enrol === 'guest') {
            $inst->status = $guest ? ENROL_INSTANCE_ENABLED : ENROL_INSTANCE_DISABLED;
            $DB->update_record('enrol', $inst);
        }
    }
    return $course;
}

function am_ensure_section(stdClass $course, string $name, string $summary): stdClass {
    global $DB;
    foreach ($DB->get_records('course_sections', ['course' => $course->id], 'section ASC') as $s) {
        if ($s->name === $name) { return $s; }
    }
    $sections = $DB->get_records('course_sections', ['course' => $course->id], 'section ASC');
    $s = course_create_section($course->id, count($sections));
    $s->name = $name;
    $s->summary = $summary;
    $s->summaryformat = FORMAT_HTML;
    $DB->update_record('course_sections', $s);
    return $s;
}

function am_make_cm(stdClass $course, string $modulename): stdClass {
    global $DB;
    $module = $DB->get_record('modules', ['name' => $modulename], '*', MUST_EXIST);
    $cm = (object)[
        'course' => $course->id, 'module' => $module->id, 'instance' => 0,
        'section' => 0, 'visible' => 1, 'visibleoncoursepage' => 1, 'added' => time(),
        'completion' => 0, 'completionview' => 0, 'completionexpected' => 0,
        'showdescription' => 0, 'groupmode' => 0, 'groupingid' => 0,
    ];
    $cm->id = add_course_module($cm);
    return $cm;
}

function am_ensure_label(stdClass $course, stdClass $section, string $name, string $html): void {
    global $DB;
    if ($DB->get_record('label', ['course' => $course->id, 'name' => $name])) {
        echo "label exists $name\n";
        return;
    }
    $label = (object)['course' => $course->id, 'name' => $name, 'intro' => $html,
        'introformat' => FORMAT_HTML, 'timemodified' => time()];
    $label->id = label_add_instance($label);
    $cm = am_make_cm($course, 'label');
    $cm->instance = $label->id;
    $DB->update_record('course_modules', $cm);
    course_add_cm_to_section($course->id, $cm->id, $section->section);
    echo "added label $name\n";
}

function am_ensure_url(stdClass $course, stdClass $section, string $name, string $url, int $display = 0): void {
    global $DB;
    if ($DB->get_record('url', ['course' => $course->id, 'name' => $name])) {
        echo "url exists $name\n";
        return;
    }
    $rec = (object)['course' => $course->id, 'name' => $name, 'externalurl' => $url,
        'display' => $display, 'popupwidth' => 1280, 'popupheight' => 720,
        'intro' => '<p>One hour of Silent Hill 2 (2024) opens the door: a mirror in the dark, and the wet town upside down. 🎮🪞 This Level is the base camp of a real IMO problem, walked step by step, with no promise that you must solve it. 🏕️🏔️ The Guide is free here; the toy and the Challenge are the paid parts in Insert Coin. 🪙</p>',
        'introformat' => FORMAT_HTML, 'timemodified' => time()];
    $rec->id = url_add_instance($rec, null);
    $cm = am_make_cm($course, 'url');
    $cm->instance = $rec->id;
    $DB->update_record('course_modules', $cm);
    course_add_cm_to_section($course->id, $cm->id, $section->section);
    echo "added url $name\n";
}

function am_ensure_scorm(stdClass $course, stdClass $section, string $name, string $zippath, string $intro): void {
    global $DB;
    if ($DB->get_record('scorm', ['course' => $course->id, 'name' => $name])) {
        echo "scorm exists $name\n";
        return;
    }
    $admin = get_admin();
    $draftid = file_get_unused_draft_itemid();
    $usercontext = context_user::instance($admin->id);
    $fs = get_file_storage();
    $fs->create_file_from_pathname([
        'contextid' => $usercontext->id, 'component' => 'user', 'filearea' => 'draft',
        'itemid' => $draftid, 'filepath' => '/', 'filename' => basename($zippath),
    ], $zippath);
    $cm = am_make_cm($course, 'scorm');
    $scorm = (object)[
        'course' => $course->id, 'name' => $name, 'intro' => $intro, 'introformat' => FORMAT_HTML,
        'scormtype' => SCORM_TYPE_LOCAL, 'packagefile' => $draftid,
        'width' => '100%', 'height' => '800', 'skipview' => 0, 'hidebrowse' => 0,
        'hidetoc' => 0, 'nav' => 0, 'displaycoursestructure' => 1, 'popup' => 0,
        'framed' => 1, 'auto' => 1, 'grademethod' => 1, 'maxgrade' => 100,
        'maxattempt' => 0, 'whatgrade' => 0, 'forcenewattempt' => 0,
        'lastattemptlock' => 0, 'masteryoverride' => 0, 'updatefreq' => 0,
        'completionstatusrequired' => null, 'completionscorerequired' => null,
        'completionstatusallscos' => 0, 'autocommit' => 0, 'timemodified' => time(),
        'coursemodule' => $cm->id, 'cmidnumber' => '', 'section' => $section->section,
        'module' => $cm->module, 'modulename' => 'scorm', 'visible' => 1,
        'groupmode' => 0, 'groupingid' => 0, 'completion' => 0,
        'completionview' => 0, 'completionexpected' => 0, 'showdescription' => 0,
        'downloadcontent' => 1, 'lang' => '',
    ];
    $scorm->id = scorm_add_instance($scorm, null);
    $cm->instance = $scorm->id;
    $DB->update_record('course_modules', $cm);
    course_add_cm_to_section($course->id, $cm->id, $section->section);
    echo "added scorm $name\n";
}

$top = core_course_category::top();
$cat = null;
foreach ($top->get_children() as $c) {
    if ($c->name === 'Attract Mode') { $cat = $c; }
}
if (!$cat) {
    $cat = core_course_category::create((object)[
        'name' => 'Attract Mode',
        'description' => '<p>Every school subject works at a game studio. 🎮✨</p>',
        'descriptionformat' => FORMAT_HTML, 'visible' => 1,
    ]);
    echo "created category Attract Mode id {$cat->id}\n";
} else {
    echo "found category Attract Mode id {$cat->id}\n";
}

$maths = am_ensure_course('mathematics', 'Free Play', $cat->id,
    '<p>Free Play is the open door to the game studio: all the STEM topics — maths, physics, chemistry, biology and computer science — one real game moment and one real olympiad problem at a time. 🎮🧮 Every Level starts from “How did they do that?” and walks you by the hand to the idea, the plain numbers and the Boss. 🌱🏕️ The Guide is free; the toy and the Challenge are the paid parts in Insert Coin. 🪙</p>', true);
$insert = am_ensure_course('insert-coin', 'Insert Coin', $cat->id,
    '<p>Insert Coin is the paid side of the same studio: the toy and the Challenge for every Level, across all the STEM topics. 🎮🎯 5 dollars, once. The price of one coffee. Yours for ever. ☕✨ The Guide stays free in Free Play. 📖</p>', false);

$level_name = 'IMO 1973, Problem 4 — The Soldier and the Detector — Silent Hill 2 (2024) 🎮🪞';
$free = am_ensure_section($maths, $level_name, '<p>The free Guide and the full beginning broadcast. 🎬</p>');
$paid = am_ensure_section($insert, 'Mathematics — IMO 1973, Problem 4 🧮', '<p>The toy and the Challenge of this Level. 🎮</p>');

am_ensure_label($maths, $free, 'The Level',
    '<h2>IMO 1973, Problem 4 — The Soldier and the Detector 🧮🪞</h2>' .
    '<p>Play Silent Hill 2 (2024) for one hour, then ask: <strong>how does a mirror know what stands in front of it?</strong> 🎮👀</p>' .
    '<p>This Level is the base camp of a real IMO problem. You walk the footsteps: the mirror twin, the unfold, the reach circle, the corner rule. At the end you will see the whole mountain, and you can decide if you want to climb it one day. 🏕️🏔️</p>' .
    '<p><strong>Free here:</strong> the full beginning broadcast and the Guide. 📖 <strong>Paid in Insert Coin:</strong> the toy and the Challenge. 🪙</p>');
am_ensure_url($maths, $free, 'Silent Hill 2 (2024) — IMO 1973, Problem 4: The Soldier and the Detector 🎮🪞', $VIDEO, 1);
am_ensure_scorm($maths, $free, '📖 Guide — How does a mirror know what stands in front of it?',
    $GUIDE_ZIP, '<p>The free Guide: the idea, the plain numbers, the four checkpoints and the Boss. 🪞✨</p>');

am_ensure_label($insert, $paid, 'The toy and the Challenge',
    '<h2>Insert Coin 🪙</h2><p>This is the paid half of the Level. The toy and the Challenge are separate links. 🎮🎯</p>' .
    '<p>5 dollars, once. The price of one coffee. Yours for ever. ☕✨</p>' .
    '<p>The Guide stays free in Mathematics. 💪</p>');
am_ensure_scorm($insert, $paid, '🎮 The Toy — Silent Hill 2 (2024) / IMO 1973, Problem 4',
    $TOY_ZIP, '<p>The toy is the job of the moment: slide the spot, then let the machine do it. 🎮✨</p>');
am_ensure_scorm($insert, $paid, '🎯 The Challenge — Silent Hill 2 (2024) / IMO 1973, Problem 4',
    $QUIZ_ZIP, '<p>The ten scored questions. 🎯 You can go back and try again as many times as you want. 🙂💪</p>');

// Course and category pictures.
$fs = get_file_storage();
$cctx = context_course::instance($maths->id);
$fs->delete_area_files($cctx->id, 'course', 'overviewfiles', 0);
$fs->create_file_from_pathname([
    'contextid' => $cctx->id, 'component' => 'course', 'filearea' => 'overviewfiles',
    'itemid' => 0, 'filepath' => '/', 'filename' => 'course-mathematics.png',
], $AM . '/packages/images/course-mathematics.png');
$cctx2 = context_course::instance($insert->id);
$fs->delete_area_files($cctx2->id, 'course', 'overviewfiles', 0);
$fs->create_file_from_pathname([
    'contextid' => $cctx2->id, 'component' => 'course', 'filearea' => 'overviewfiles',
    'itemid' => 0, 'filepath' => '/', 'filename' => 'course-insert-coin.png',
], $AM . '/packages/images/course-insert-coin.png');
$catctx = context_coursecat::instance($cat->id);
$fs->delete_area_files($catctx->id, 'coursecat', 'image', 0);
$fs->create_file_from_pathname([
    'contextid' => $catctx->id, 'component' => 'coursecat', 'filearea' => 'image',
    'itemid' => 0, 'filepath' => '/', 'filename' => 'category-attract-mode.png',
], $CAT_IMG);
$catimg = $CFG->wwwroot . '/am/images/category-attract-mode.png';
$cat->description = '<p><img src="' . $catimg . '" alt="Attract Mode -- every school subject works at a game studio." style="max-width:100%;height:auto;border-radius:10px"></p><p><strong>Every school subject works at a game studio.</strong> 🎮✨</p>';
$cat->descriptionformat = FORMAT_HTML;
$DB->update_record('course_categories', $cat);

$site = $DB->get_record('course', ['id' => SITEID], '*', MUST_EXIST);
$site->summary = '<h2>Attract Mode 🎮✨</h2><p><img src="' . $catimg . '" alt="Attract Mode" style="max-width:100%;height:auto;border-radius:10px"></p>' .
    '<p><strong>Every school subject works at a game studio.</strong> 🎬🧮</p>' .
    '<p>Play a real game, ask how it was made, and walk the base camp of a real IMO problem. 🏕️🏔️</p>' .
    '<p><a class="btn btn-primary" href="' . $CFG->wwwroot . '/course/view.php?id=' . $maths->id . '">▶️ Enter Free Play — the free STEM Levels 🪞</a></p>' .
    '<p><a href="' . $CFG->wwwroot . '/course/view.php?id=' . $insert->id . '">🪙 Insert Coin: the toy and the Challenge</a></p>';
$site->summaryformat = FORMAT_HTML;
$DB->update_record('course', $site);

echo "MATHEMATICS " . $CFG->wwwroot . "/course/view.php?id={$maths->id}\n";
echo "INSERT COIN " . $CFG->wwwroot . "/course/view.php?id={$insert->id}\n";
echo "CATEGORY " . $CFG->wwwroot . "/course/index.php?categoryid={$cat->id}\n";
echo "OPEN GUIDE " . $OPEN_GUIDE . "\n";

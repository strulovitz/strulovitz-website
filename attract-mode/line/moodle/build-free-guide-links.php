<?php
// ATTRACT MODE -- the FREE Guide, open to guests, in English and Hebrew.
// Part 08, 8.10 T1: if Moodle refuses guests the Guide, it is also served as
// plain files under /am/guide/NAME/ and linked here. D100: a clear large link.
//
// Run: php attract-mode/line/moodle/build-free-guide-links.php
// Idempotent.

define('CLI_SCRIPT', true);
require('/var/www/moodle/config.php');
require_once($CFG->libdir . '/clilib.php');
require_once($CFG->dirroot . '/course/lib.php');
require_once($CFG->dirroot . '/mod/url/lib.php');

$admin = get_admin();
$USER = $admin;
\core\session\manager::set_user($USER);

$COURSE_SHORT = 'free-play';
$SECTION_NAME = 'IMO 1973, Problem 4 — The Soldier and the Detector — Silent Hill 2 (2024) 🎮🪞';
$ROOT = 'https://www.strulovitz.org/am/guide';
$LINKS = [
    [
        'name' => '📖 Guide — open to guests (English)',
        'url'  => $ROOT . '/silent-hill-2/index.html',
        'intro' => '<p>The whole Guide in English, with no login. The same pages as the SCORM Guide above, for a visitor who is not signed in. 📖🪞</p>',
    ],
    [
        'name' => '📖 מדריך — פתוח לאורחים (עברית)',
        'url'  => $ROOT . '/silent-hill-2-he/index.html',
        'intro' => '<p>המדריך כולו בעברית, בלי התחברות. אותם דפים כמו מדריך ה-SCORM, לאורח שאינו מחובר. 📖🪞</p>',
    ],
];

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

$course = $DB->get_record('course', ['shortname' => $COURSE_SHORT], '*', MUST_EXIST);
$section = $DB->get_record('course_sections', ['course' => $course->id, 'name' => $SECTION_NAME], '*', MUST_EXIST);

foreach ($LINKS as $link) {
    $existing = $DB->get_record('url', ['course' => $course->id, 'name' => $link['name']]);
    if ($existing) {
        if ($existing->externalurl !== $link['url']) {
            $existing->externalurl = $link['url'];
            $existing->timemodified = time();
            $DB->update_record('url', $existing);
            echo "updated url {$link['name']}\n";
        } else {
            echo "url exists {$link['name']}\n";
        }
        continue;
    }
    $rec = (object)[
        'course' => $course->id, 'name' => $link['name'], 'externalurl' => $link['url'],
        'display' => 1, 'popupwidth' => 1280, 'popupheight' => 800,
        'intro' => $link['intro'], 'introformat' => FORMAT_HTML, 'timemodified' => time(),
    ];
    $rec->id = url_add_instance($rec, null);
    $cm = am_make_cm($course, 'url');
    $cm->instance = $rec->id;
    $DB->update_record('course_modules', $cm);
    course_add_cm_to_section($course->id, $cm->id, $section->section);
    echo "added url {$link['name']}\n";
}
echo "FREE PLAY {$CFG->wwwroot}/course/view.php?id={$course->id}\n";

<?php
// ATTRACT MODE -- the two PUBLISHED Walkthrough links on the Level page.
// D149: produce four, publish two.
//
// Run from the serving PC, in Linux, as the user that runs Moodle's PHP:
//   php /home/nir/strulovitz-website/attract-mode/line/moodle/build-walkthrough-links.php
//
// It is idempotent: a second run changes nothing except a changed address.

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
$LINKS = [
    [
        'name' => '🎬 Walkthrough — Drama 3, English (best)',
        'url'  => 'https://www.youtube.com/watch?v=9sQV3RXsyrw',
        'intro' => '<p>The whole Guide, spoken by Nir\'s cloned voice with Drama 3, in English. The best English version. 🎧🪞</p>',
    ],
    [
        'name' => '🎬 Walkthrough — VoxCPM2, Hebrew (best)',
        'url'  => 'https://www.youtube.com/watch?v=HEmTzQrg2b4',
        'intro' => '<p>המדריך כולו, בקולו של ניר, עם VoxCPM2, בעברית. הגרסה העברית הטובה. 🎧🪞</p>',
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
        'display' => 1, 'popupwidth' => 1280, 'popupheight' => 720,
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

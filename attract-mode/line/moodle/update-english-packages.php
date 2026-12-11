<?php
// ATTRACT MODE -- replace the three ENGLISH SCORM packages with the current
// builds (the quiz {…} slips and the corrected pictures). Same scorm ids, so
// scores and completion stay. D106/D114. Run when packages change.
//
//   php attract-mode/line/moodle/update-english-packages.php

define('CLI_SCRIPT', true);
require('/var/www/moodle/config.php');
require_once($CFG->libdir . '/clilib.php');
require_once($CFG->libdir . '/filelib.php');
require_once($CFG->dirroot . '/course/lib.php');
require_once($CFG->dirroot . '/mod/scorm/lib.php');
require_once($CFG->dirroot . '/mod/scorm/locallib.php');

$admin = get_admin();
$USER = $admin;
\core\session\manager::set_user($USER);

$AM = '/home/nir/strulovitz-website/attract-mode';
$PACK = $AM . '/packages/level-silent-hill-2';

$UPDATES = [
    ['cmid' => 9,  'zip' => $PACK . '/guide.zip',
     'name' => '📖 Guide — How does a mirror know what stands in front of it? (English)',
     'intro' => '<p>The whole Guide in English: the idea, the plain numbers, the four checkpoints and the Boss. Free. 🪞✨</p>'],
    ['cmid' => 12, 'zip' => $PACK . '/toy.zip',
     'name' => '🎮 The Toy — Silent Hill 2 (2024) / IMO 1973, Problem 4',
     'intro' => '<p>The toy is the job of the moment: slide the spot, then let the machine do it. 🎮✨</p>'],
    ['cmid' => 13, 'zip' => $PACK . '/quiz.zip',
     'name' => '🎯 The Challenge — Silent Hill 2 (2024) / IMO 1973, Problem 4',
     'intro' => '<p>The ten scored questions. 🎯 You can go back and try again as many times as you want. 🙂💪</p>'],
];

foreach ($UPDATES as $u) {
    $cm = $DB->get_record('course_modules', ['id' => $u['cmid']], '*', MUST_EXIST);
    $scorm = $DB->get_record('scorm', ['id' => $cm->instance], '*', MUST_EXIST);
    $draftid = file_get_unused_draft_itemid();
    $usercontext = context_user::instance($admin->id);
    $fs = get_file_storage();
    $fs->create_file_from_pathname([
        'contextid' => $usercontext->id, 'component' => 'user', 'filearea' => 'draft',
        'itemid' => $draftid, 'filepath' => '/', 'filename' => basename($u['zip']),
    ], $u['zip']);
    $scorm->packagefile = $draftid;
    $scorm->coursemodule = $cm->id;
    $scorm->cmidnumber = $cm->idnumber;
    $scorm->course = $cm->course;
    $scorm->scormtype = SCORM_TYPE_LOCAL;
    $scorm->instance = $scorm->id;
    $scorm->name = $u['name'];
    $scorm->intro = $u['intro'];
    $scorm->introformat = FORMAT_HTML;
    $scorm->showdescription = 1;
    $scorm->width = '100%';
    $scorm->height = '800';
    $scorm->updatefreq = 0;
    if (scorm_update_instance($scorm)) {
        echo "updated scorm {$scorm->name}\n";
    } else {
        echo "FAILED {$scorm->name}\n";
    }
    $DB->set_field('course_modules', 'showdescription', 1, ['id' => $cm->id]);
}

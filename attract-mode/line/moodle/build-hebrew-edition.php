<?php
// ATTRACT MODE -- the HEBREW edition of the golden Level, beside the English.
// D138: every Level has a Hebrew and an English edition, side by side.
//
// Run from the serving PC, in Linux, as the user that runs Moodle's PHP:
//   php /home/nir/strulovitz-website/attract-mode/line/moodle/build-hebrew-edition.php
//
// Idempotent: a second run changes nothing.

define('CLI_SCRIPT', true);
require('/var/www/moodle/config.php');
require_once($CFG->libdir . '/clilib.php');
require_once($CFG->libdir . '/filelib.php');
require_once($CFG->dirroot . '/course/lib.php');
require_once($CFG->dirroot . '/mod/label/lib.php');
require_once($CFG->dirroot . '/mod/scorm/lib.php');

$admin = get_admin();
$USER = $admin;
\core\session\manager::set_user($USER);

$AM = '/home/nir/strulovitz-website/attract-mode';
$FREE_SHORT = 'free-play';
$PAID_SHORT = 'insert-coin';
$FREE_SECTION = 'IMO 1973, Problem 4 — The Soldier and the Detector — Silent Hill 2 (2024) 🎮🪞';
$PAID_SECTION = 'Mathematics — IMO 1973, Problem 4 🧮';
$HE = $AM . '/packages/level-silent-hill-2-he';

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
        'downloadcontent' => 1, 'lang' => 'he',
    ];
    $scorm->id = scorm_add_instance($scorm, null);
    $cm->instance = $scorm->id;
    $DB->update_record('course_modules', $cm);
    course_add_cm_to_section($course->id, $cm->id, $section->section);
    echo "added scorm $name (cmid {$cm->id})\n";
}

$free = $DB->get_record('course', ['shortname' => $FREE_SHORT], '*', MUST_EXIST);
$paid = $DB->get_record('course', ['shortname' => $PAID_SHORT], '*', MUST_EXIST);
$free_section = $DB->get_record('course_sections',
    ['course' => $free->id, 'name' => $FREE_SECTION], '*', MUST_EXIST);
$paid_section = $DB->get_record('course_sections',
    ['course' => $paid->id, 'name' => $PAID_SECTION], '*', MUST_EXIST);

am_ensure_label($free, $free_section, '🇮🇱 המהדורה העברית — המדריך',
    '<h2>המהדורה העברית 🇮🇱</h2><p>אותו מדריך, בעברית, מימין לשמאל. הקריינות בעברית נמצאת בקישורי הצפייה. 📖🪞</p>');
am_ensure_scorm($free, $free_section,
    '📖 מדריך בעברית — איך הראי יודע מה עומד מולו?',
    $HE . '/guide.zip',
    '<p>המדריך בעברית: הרעיון, המספרים הפשוטים, ארבע נקודות הביקורת והבוס. 🪞✨</p>');

am_ensure_label($paid, $paid_section, '🇮🇱 המהדורה העברית — הצעצוע והאתגר',
    '<h2>המהדורה העברית 🇮🇱</h2><p>הצעצוע והאתגר בעברית, לצד האנגלית. 🎮🎯</p>');
am_ensure_scorm($paid, $paid_section,
    '🎮 הצעצוע בעברית — סיילנט היל 2 (2024) / IMO 1973, בעיה 4',
    $HE . '/toy.zip',
    '<p>הצעצוע בעברית: הזיזו את הנקודה, ואז תנו למכונה לעשות זאת. 🎮✨</p>');
am_ensure_scorm($paid, $paid_section,
    '🎯 האתגר בעברית — סיילנט היל 2 (2024) / IMO 1973, בעיה 4',
    $HE . '/quiz.zip',
    '<p>עשר שאלות בעברית, עם ציונים. אפשר לחזור ולנסות שוב. 🙂💪</p>');

echo "FREE PLAY {$CFG->wwwroot}/course/view.php?id={$free->id}\n";
echo "INSERT COIN {$CFG->wwwroot}/course/view.php?id={$paid->id}\n";

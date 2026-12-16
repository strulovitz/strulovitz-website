<?php
// ATTRACT MODE -- the three styles: six Pages, the switcher, the site home and
// the category/course pictures. Fable 5.2, Part 7. Run as the user that runs
// Moodle's PHP:
//   php /home/nir/strulovitz-website/attract-mode/line/moodle/build-three-styles.php
//
// It is idempotent. It never prints a password.

define('CLI_SCRIPT', true);
require('/var/www/moodle/config.php');
require_once($CFG->libdir . '/clilib.php');
require_once($CFG->libdir . '/filelib.php');
require_once($CFG->libdir . '/resourcelib.php');
require_once($CFG->dirroot . '/course/lib.php');
require_once($CFG->dirroot . '/mod/page/lib.php');
require_once($CFG->dirroot . '/mod/label/lib.php');

$USER = get_admin();
\core\session\manager::set_user($USER);
$overviewonly = in_array('--overview-only', $argv, true);
if (!$overviewonly) {
    set_config('allowstealth', 1);
}

$AM = '/home/nir/strulovitz-website/attract-mode';
$PAGES = $AM . '/pages';
$URLS_JSON = $PAGES . '/page-urls.json';
$GEN = $PAGES . '/generate.py';
$MANIFEST = $PAGES . '/generated/manifest.json';

$STYLES = [
    'impressionist' => ['label' => 'אימפרסיוניזם', 'emoji' => '🎨'],
    'heroes' => ['label' => 'גיבורי-על', 'emoji' => '🦸'],
    'anime' => ['label' => 'אנימה', 'emoji' => '🌸'],
];

$course = get_course(SITEID);
$COURSE = $course;
if (!$DB->get_record('course_sections', ['course' => SITEID, 'section' => 1])) {
    course_create_section(SITEID, 1);
}
$section = $DB->get_record('course_sections', ['course' => SITEID, 'section' => 1], '*', MUST_EXIST);

function am_ensure_page(stdClass $course, stdClass $section, string $name, string $content): stdClass {
    global $DB;
    $module = $DB->get_record('modules', ['name' => 'page'], '*', MUST_EXIST);
    $page = $DB->get_record('page', ['course' => $course->id, 'name' => $name]);
    if ($page) {
        $page->content = $content;
        $page->contentformat = FORMAT_HTML;
        $page->displayoptions = serialize(['printintro' => 0, 'printlastmodified' => 0]);
        $page->timemodified = time();
        $DB->update_record('page', $page);
        $cm = $DB->get_record('course_modules', ['course' => $course->id, 'module' => $module->id, 'instance' => $page->id], '*', MUST_EXIST);
        $cm->visible = 1;
        $cm->visibleoncoursepage = 0;
        $cm->showdescription = 0;
        $DB->update_record('course_modules', $cm);
        echo "updated page $name\n";
        return $cm;
    }

    $cm = (object)[
        'course' => $course->id, 'module' => $module->id, 'instance' => 0,
        'section' => 0, 'visible' => 1, 'visibleoncoursepage' => 0, 'added' => time(),
        'completion' => 0, 'completionview' => 0, 'completionexpected' => 0,
        'showdescription' => 0, 'groupmode' => 0, 'groupingid' => 0,
    ];
    $cm->id = add_course_module($cm);

    $data = (object)[
        'course' => $course->id, 'name' => $name, 'intro' => '', 'introformat' => FORMAT_HTML,
        'content' => $content, 'contentformat' => FORMAT_HTML,
        'legacyfiles' => 0, 'legacyfileslast' => null,
        'display' => 0, 'displayoptions' => '', 'revision' => 1,
        'timemodified' => time(), 'coursemodule' => $cm->id,
        'printintro' => 0, 'printlastmodified' => 0,
    ];
    $data->id = page_add_instance($data, null);
    course_add_cm_to_section($course->id, $cm->id, $section->section);
    echo "created page $name\n";
    return $DB->get_record('course_modules', ['id' => $cm->id], '*', MUST_EXIST);
}

function am_set_category_image(int $catid, string $file): void {
    $ctx = context_coursecat::instance($catid);
    $fs = get_file_storage();
    $fs->delete_area_files($ctx->id, 'coursecat', 'image', 0);
    $fs->create_file_from_pathname([
        'contextid' => $ctx->id, 'component' => 'coursecat', 'filearea' => 'image',
        'itemid' => 0, 'filepath' => '/', 'filename' => basename($file),
    ], $file);
}

function am_set_course_image(int $courseid, string $file): void {
    $ctx = context_course::instance($courseid);
    $fs = get_file_storage();
    $fs->delete_area_files($ctx->id, 'course', 'overviewfiles', 0);
    $fs->create_file_from_pathname([
        'contextid' => $ctx->id, 'component' => 'course', 'filearea' => 'overviewfiles',
        'itemid' => 0, 'filepath' => '/', 'filename' => basename($file),
    ], $file);
}

function am_picture(string $dir, string $number): string {
    $files = glob($dir . '/' . $number . '-*.jpg');
    if (!$files) {
        throw new \moodle_exception("picture $number not found in $dir");
    }
    return $files[0];
}

// The new project's overview comic: one stealth Page in the site home course.
// The site home banner links to it; it does not appear in the course list.
$stemplate = file_get_contents($PAGES . '/silver-tongue-template.html');
if ($stemplate === false) {
    fwrite(STDERR, "silver-tongue-template.html not found\n");
    exit(1);
}
$scontent = str_replace('SILVER_TONGUE_HERO', $CFG->wwwroot . '/am/images/silver-tongue/hero.png', $stemplate);
$episode = $DB->get_record('course_modules', [
    'course' => SITEID, 'idnumber' => 'silver-tongue-002', 'visible' => 1, 'deletioninprogress' => 0,
]);
$next = 'Read the series: Strulovitz and the 12 Apostles (coming soon)';
if ($episode) {
    $url = new moodle_url('/mod/page/view.php', ['id' => $episode->id]);
    $next = '<a href="' . $url->out() . '">Continue the series: Episode 002 — What If You Could Rehearse Tomorrow?</a>';
}
$scontent = str_replace('SILVER_TONGUE_NEXT_EPISODE', $next, $scontent);
$stcm = am_ensure_page($course, $section, 'Silver Tongue - The Overview Comic', $scontent);
if ($overviewonly) {
    rebuild_course_cache(SITEID, true);
    exit(0);
}

$cms = [];
foreach ($STYLES as $style => $info) {
    $front = am_ensure_page($course, $section, 'סטרולוביץ - קסם ה-AI — ' . $info['label'], '<p>בקרוב.</p>');
    $about = am_ensure_page($course, $section, 'אודות — ' . $info['label'], '<p>בקרוב.</p>');
    $cms[$style] = ['front' => $front, 'about' => $about];
}

$urls = [];
foreach ($STYLES as $style => $info) {
    $urls[$style] = [
        'front' => $CFG->wwwroot . '/mod/page/view.php?id=' . $cms[$style]['front']->id,
        'about' => $CFG->wwwroot . '/mod/page/view.php?id=' . $cms[$style]['about']->id,
    ];
}
$urls['silver_tongue'] = ['comics' => $CFG->wwwroot . '/mod/page/view.php?id=' . $stcm->id];
file_put_contents($URLS_JSON, json_encode($urls, JSON_PRETTY_PRINT | JSON_UNESCAPED_UNICODE) . "\n");

$cmd = 'python3 ' . escapeshellarg($GEN) . ' --urls ' . escapeshellarg($URLS_JSON) . ' 2>&1';
exec($cmd, $output, $code);
if ($code !== 0) {
    fwrite(STDERR, implode("\n", $output) . "\n");
    exit(1);
}
foreach ($output as $line) {
    echo $line . "\n";
}

$manifest = json_decode(file_get_contents($MANIFEST), true);
$default = $manifest['default_style'];

foreach ($STYLES as $style => $info) {
    $front = file_get_contents($PAGES . '/generated/front-' . $style . '.html');
    $about = file_get_contents($PAGES . '/generated/about-' . $style . '.html');
    am_ensure_page($course, $section, 'סטרולוביץ - קסם ה-AI — ' . $info['label'], $front);
    am_ensure_page($course, $section, 'אודות — ' . $info['label'], $about);
}

$default_front = file_get_contents($PAGES . '/generated/front-' . $default . '.html');
$label = $DB->get_record('label', ['course' => SITEID, 'name' => 'Attract Mode 🎮']);
if (!$label) {
    $label = $DB->get_record('label', ['course' => SITEID, 'name' => 'סטרולוביץ - קסם ה-AI']);
}
if ($label) {
    $label->intro = $default_front;
    $label->introformat = FORMAT_HTML;
    $label->timemodified = time();
    $DB->update_record('label', $label);
    echo "updated site home label\n";
} else {
    $label = (object)['course' => SITEID, 'name' => 'סטרולוביץ - קסם ה-AI',
        'intro' => $default_front, 'introformat' => FORMAT_HTML, 'timemodified' => time()];
    $label->id = label_add_instance($label);
    $module = $DB->get_record('modules', ['name' => 'label'], '*', MUST_EXIST);
    $cm = (object)['course' => SITEID, 'module' => $module->id, 'instance' => $label->id,
        'section' => 0, 'visible' => 1, 'visibleoncoursepage' => 1, 'added' => time(),
        'completion' => 0, 'completionview' => 0, 'completionexpected' => 0,
        'showdescription' => 0, 'groupmode' => 0, 'groupingid' => 0];
    $cm->id = add_course_module($cm);
    $DB->update_record('course_modules', $cm);
    course_add_cm_to_section(SITEID, $cm->id, $section->section);
    echo "created site home label\n";
}

$imgdir = $AM . '/public/images/pages/' . $default;
$category_pictures = ['school' => 'P03', 'military' => 'P06', 'career' => 'P09', 'startup' => 'P12'];
foreach ($category_pictures as $idnumber => $number) {
    $cat = $DB->get_record('course_categories', ['idnumber' => $idnumber]);
    if ($cat) {
        am_set_category_image($cat->id, am_picture($imgdir, $number));
        echo "category $idnumber image -> $number\n";
    }
}

$course_pictures = [
    'free-play' => 'P04', 'insert-coin' => 'P05',
    'loot-and-booty' => 'P07', 'pieces-of-eight' => 'P08',
    'open-bench' => 'P10', 'simulation-vault' => 'P11',
    '2024-snapshot' => 'P13', 'frontiers-of-today' => 'P14',
];
foreach ($course_pictures as $shortname => $number) {
    $c = $DB->get_record('course', ['shortname' => $shortname]);
    if ($c) {
        am_set_course_image($c->id, am_picture($imgdir, $number));
        echo "course $shortname image -> $number\n";
    }
}

purge_all_caches();

echo "DEFAULT STYLE $default\n";
foreach ($STYLES as $style => $info) {
    echo strtoupper($style) . " front {$urls[$style]['front']}\n";
    echo strtoupper($style) . " about {$urls[$style]['about']}\n";
}
echo "SILVER TONGUE comic {$urls['silver_tongue']['comics']}\n";
echo "THREE STYLES READY\n";

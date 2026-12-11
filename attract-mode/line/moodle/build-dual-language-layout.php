<?php
// ATTRACT MODE -- the dual-language Level layout (D138, D150).
//
// One Level section per course. A common introduction and the game broadcast,
// then a clear ENGLISH block and a clear HEBREW block. Each block has its own
// links, each with a description in its own language; every Hebrew description
// is a translation of the English one. The course and section summaries carry
// both languages.
//
// Run: php attract-mode/line/moodle/build-dual-language-layout.php
// Idempotent.

define('CLI_SCRIPT', true);
require('/var/www/moodle/config.php');
require_once($CFG->libdir . '/clilib.php');
require_once($CFG->dirroot . '/course/lib.php');
require_once($CFG->dirroot . '/mod/label/lib.php');

$admin = get_admin();
$USER = $admin;
\core\session\manager::set_user($USER);

$FREE = 'free-play';
$PAID = 'insert-coin';
$FREE_SECTION = 'IMO 1973, Problem 4 — The Soldier and the Detector — Silent Hill 2 (2024) 🎮🪞';
$PAID_SECTION = 'Mathematics — IMO 1973, Problem 4 🧮';

function am_cm_by_module(string $mod, int $instance): int {
    global $DB;
    $mid = $DB->get_field('modules', 'id', ['name' => $mod], MUST_EXIST);
    return (int)$DB->get_field('course_modules', 'id', ['module' => $mid, 'instance' => $instance], MUST_EXIST);
}

function am_update_activity(int $cmid, string $name, string $intro): void {
    global $DB;
    $cm = $DB->get_record('course_modules', ['id' => $cmid], '*', MUST_EXIST);
    $mod = $DB->get_field('modules', 'name', ['id' => $cm->module], MUST_EXIST);
    if (!in_array($mod, ['url', 'scorm', 'label'], true)) { return; }
    $table = $mod;
    $DB->update_record($table, (object)[
        'id' => $cm->instance, 'name' => $name, 'intro' => $intro,
        'introformat' => FORMAT_HTML, 'timemodified' => time(),
    ]);
    if ($mod !== 'label') {
        $DB->set_field('course_modules', 'showdescription', 1, ['id' => $cmid]);
    }
    echo "updated $mod cmid $cmid :: $name\n";
}

function am_ensure_label(stdClass $course, stdClass $section, string $name, string $html): int {
    global $DB;
    $label = $DB->get_record('label', ['course' => $course->id, 'name' => $name]);
    if ($label) {
        $label->intro = $html; $label->introformat = FORMAT_HTML; $label->timemodified = time();
        $DB->update_record('label', $label);
        echo "label exists $name\n";
        return am_cm_by_module('label', (int)$label->id);
    }
    $rec = (object)['course' => $course->id, 'name' => $name, 'intro' => $html,
        'introformat' => FORMAT_HTML, 'timemodified' => time()];
    $rec->id = label_add_instance($rec);
    $mid = $DB->get_field('modules', 'id', ['name' => 'label'], MUST_EXIST);
    $cm = (object)['course' => $course->id, 'module' => $mid, 'instance' => $rec->id,
        'section' => $section->section, 'visible' => 1, 'visibleoncoursepage' => 1,
        'added' => time(), 'completion' => 0, 'completionview' => 0,
        'completionexpected' => 0, 'showdescription' => 0, 'groupmode' => 0, 'groupingid' => 0];
    $cm->id = add_course_module($cm);
    course_add_cm_to_section($course->id, $cm->id, $section->section);
    echo "added label $name (cmid {$cm->id})\n";
    return (int)$cm->id;
}

function am_set_sequence(stdClass $course, stdClass $section, array $cmids): void {
    global $DB;
    $DB->set_field('course_sections', 'sequence', implode(',', $cmids), ['id' => $section->id]);
    rebuild_course_cache($course->id, true);
    echo "sequence set: " . implode(',', $cmids) . "\n";
}

$free = $DB->get_record('course', ['shortname' => $FREE], '*', MUST_EXIST);
$paid = $DB->get_record('course', ['shortname' => $PAID], '*', MUST_EXIST);
$fs = $DB->get_record('course_sections', ['course' => $free->id, 'name' => $FREE_SECTION], '*', MUST_EXIST);
$ps = $DB->get_record('course_sections', ['course' => $paid->id, 'name' => $PAID_SECTION], '*', MUST_EXIST);

// ---- 1. the level introduction, both languages -----------------------------
$free->summary = '<p>Free Play is the open door to the game studio: all the STEM topics — maths, physics, chemistry, biology and computer science — one real game moment and one real olympiad problem at a time. 🎮🧮 Every Level starts from “How did they do that?” and walks you by the hand to the idea, the plain numbers and the Boss. 🌱🏕️ The Guide is free; the toy and the Challenge are the paid parts in Insert Coin. 🪙</p>' .
    '<hr><div dir="rtl" lang="he"><p>Free Play היא הדלת הפתוחה לסטודיו המשחקים: כל נושאי ה-STEM — מתמטיקה, פיזיקה, כימיה, ביולוגיה ומדעי המחשב — רגע אמיתי אחד ממשחק ובעיה אולימפיאדית אמיתית בכל פעם. 🎮🧮 כל רמה מתחילה מ״איך הם עשו את זה?״ ומלווה אותך ביד עד הרעיון, המספרים הפשוטים והבוס. 🌱🏕️ המדריך חינם; הצעצוע והאתגר הם החלקים בתשלום ב-Insert Coin. 🪙</p></div>';
$free->summaryformat = FORMAT_HTML;
update_course($free);

$paid->summary = '<p>Insert Coin is the paid side of the same studio: the toy and the Challenge for every Level, across all the STEM topics. 🎮🎯 5 dollars, once. The price of one coffee. Yours for ever. ☕✨ The Guide stays free in Free Play. 📖</p>' .
    '<hr><div dir="rtl" lang="he"><p>Insert Coin הוא הצד בתשלום של אותו סטודיו: הצעצוע והאתגר לכל רמה, בכל נושאי ה-STEM. 🎮🎯 5 דולר, פעם אחת. מחיר של קפה אחד. שלך לתמיד. ☕✨ המדריך נשאר חינם ב-Free Play. 📖</p></div>';
$paid->summaryformat = FORMAT_HTML;
update_course($paid);

$fs->summary = '<p>The free Guide, the walkthrough and the full beginning broadcast — in English and in Hebrew. 🎬🇬🇧🇮🇱</p><p dir="rtl" lang="he">המדריך החינמי, הצפייה והשידור המלא מתחילת המשחק — באנגלית ובעברית. 🎬🇬🇧🇮🇱</p>';
$fs->summaryformat = FORMAT_HTML;
$DB->update_record('course_sections', $fs);
$ps->summary = '<p>The toy and the Challenge of this Level — in English and in Hebrew. 🎮🎯</p><p dir="rtl" lang="he">הצעצוע והאתגר של הרמה — באנגלית ובעברית. 🎮🎯</p>';
$ps->summaryformat = FORMAT_HTML;
$DB->update_record('course_sections', $ps);

// ---- 2. the block labels ---------------------------------------------------
$free_intro = am_ensure_label($free, $fs, 'The Level',
    '<h2>IMO 1973, Problem 4 — The Soldier and the Detector 🧮🪞</h2>' .
    '<p>Play Silent Hill 2 (2024) for one hour, then ask: <strong>how does a mirror know what stands in front of it?</strong> 🎮👀</p>' .
    '<p>This Level is the base camp of a real IMO problem: the mirror twin, the unfold, the reach circle, the corner rule. 🏕️🏔️ Free here: the broadcast and the Guide. Paid in Insert Coin: the toy and the Challenge. 🪙</p>' .
    '<div dir="rtl" lang="he"><h2>IMO 1973, בעיה 4 — החייל והגלאי 🧮🪞</h2>' .
    '<p>שחקו בשכבת הפנים 2 (2024) שעה אחת, ואז שאלו: <strong>איך הראי יודע מה עומד מולו?</strong> 🎮👀</p>' .
    '<p>הרמה הזאת היא מחנה הבסיס של בעיית IMO אמיתית: תאומת הראי, הקיפול, מעגל הטווח וכלל הקודקודים. 🏕️🏔️ חינם כאן: השידור והמדריך. בתשלום ב-Insert Coin: הצעצוע והאתגר. 🪙</p></div>');
$free_en = am_ensure_label($free, $fs, '🇬🇧 English edition',
    '<h3>🇬🇧 English edition</h3><p>The broadcast, the Guide and the walkthrough in English.</p>');
$free_he = am_ensure_label($free, $fs, '🇮🇱 המהדורה העברית',
    '<h3>🇮🇱 המהדורה העברית</h3><p>המדריך, הקישור הפתוח לאורחים והצפייה בעברית.</p>');

$paid_intro = am_ensure_label($paid, $ps, 'The toy and the Challenge / הצעצוע והאתגר',
    '<h2>The toy and the Challenge 🎮🎯</h2><p>The paid half of the Level, in English and in Hebrew. 5 dollars, once; the Guide stays free. ☕✨</p>' .
    '<div dir="rtl" lang="he"><h2>הצעצוע והאתגר 🎮🎯</h2><p>החצי בתשלום של הרמה, באנגלית ובעברית. 5 דולר, פעם אחת; המדריך נשאר חינם. ☕✨</p></div>');
$paid_en = am_ensure_label($paid, $ps, '🇬🇧 English edition',
    '<h3>🇬🇧 English edition</h3><p>The toy and the Challenge in English.</p>');
$paid_he = am_ensure_label($paid, $ps, '🇮🇱 המהדורה העברית',
    '<h3>🇮🇱 המהדורה העברית</h3><p>הצעצוע והאתגר בעברית.</p>');

// ---- 3. the links, names and descriptions ---------------------------------
$cm = [
    'broadcast' => 5, 'en_guide' => 9, 'en_guest' => 54, 'en_film' => 47,
    'he_guide' => 50, 'he_guest' => 55, 'he_film' => 48,
    'en_toy' => 12, 'en_quiz' => 13, 'he_toy' => 52, 'he_quiz' => 53,
];

am_update_activity($cm['broadcast'],
    '🎮 The game — Silent Hill 2 (2024): the full beginning broadcast (English audio)',
    '<p>One hour of Silent Hill 2 (2024) opens the door: a mirror in the dark, and the wet town upside down. 🎮🪞 The game\'s own sound; Nir speaks English.</p>');
am_update_activity($cm['en_guide'],
    '📖 Guide — How does a mirror know what stands in front of it? (English)',
    '<p>The whole Guide in English: the idea, the plain numbers, the four checkpoints and the Boss. Free. 🪞✨</p>');
am_update_activity($cm['en_guest'],
    '📖 Guide — open to guests (English)',
    '<p>The same Guide in English, open to guests with no login. 🔓📖</p>');
am_update_activity($cm['en_film'],
    '🎬 Walkthrough — Drama 3, English (best)',
    '<p>The whole Guide, spoken by Nir\'s cloned voice with Drama 3, in English. The best English version. 🎧🪞</p>');
am_update_activity($cm['he_guide'],
    '📖 מדריך — איך הראי יודע מה עומד מולו? (עברית)',
    '<p>המדריך כולו בעברית: הרעיון, המספרים הפשוטים, ארבע נקודות הביקורת והבוס. חינם. 🪞✨</p>');
am_update_activity($cm['he_guest'],
    '📖 מדריך — פתוח לאורחים (עברית)',
    '<p>אותו מדריך בעברית, פתוח לאורחים בלי התחברות. 🔓📖</p>');
am_update_activity($cm['he_film'],
    '🎬 צפייה — VoxCPM2, עברית (הטוב ביותר)',
    '<p>המדריך כולו, בקולו של ניר, עם VoxCPM2, בעברית. הגרסה העברית הטובה. 🎧🪞</p>');
am_update_activity($cm['en_toy'],
    '🎮 The Toy — Silent Hill 2 (2024) / IMO 1973, Problem 4',
    '<p>The toy is the job of the moment: slide the spot, then let the machine do it. 🎮✨</p>');
am_update_activity($cm['en_quiz'],
    '🎯 The Challenge — Silent Hill 2 (2024) / IMO 1973, Problem 4',
    '<p>The ten scored questions. 🎯 You can go back and try again as many times as you want. 🙂💪</p>');
am_update_activity($cm['he_toy'],
    '🎮 הצעצוע — סיילנט היל 2 (2024) / IMO 1973, בעיה 4 (עברית)',
    '<p>הצעצוע בעברית: הזיזו את הנקודה, ואז תנו למכונה לעשות זאת. 🎮✨</p>');
am_update_activity($cm['he_quiz'],
    '🎯 האתגר — סיילנט היל 2 (2024) / IMO 1973, בעיה 4 (עברית)',
    '<p>עשר שאלות בעברית, עם ציונים. אפשר לחזור ולנסות שוב. 🙂💪</p>');

// ---- 4. the order ----------------------------------------------------------
am_set_sequence($free, $fs, [
    $free_intro, $cm['broadcast'], $free_en,
    $cm['en_guide'], $cm['en_guest'], $cm['en_film'],
    $free_he, $cm['he_guide'], $cm['he_guest'], $cm['he_film'],
]);
am_set_sequence($paid, $ps, [
    $paid_intro, $paid_en, $cm['en_toy'], $cm['en_quiz'],
    $paid_he, $cm['he_toy'], $cm['he_quiz'],
]);
echo "FREE PLAY {$CFG->wwwroot}/course/view.php?id={$free->id}\n";
echo "INSERT COIN {$CFG->wwwroot}/course/view.php?id={$paid->id}\n";

<?php
// ATTRACT MODE -- the One Coin hub. Part 08, 8.4 and 8.8; D127, D132, D133.
// Run from the serving PC, in Linux, as the user that runs Moodle's PHP:
//   php /home/nir/strulovitz-website/attract-mode/line/moodle/build-membership.php
//
// It is idempotent. It creates the hidden One Coin category and course, the
// 16.50 ILS payment method, and one meta link from each of the four paid courses
// to One Coin. It never prints a password.

define('CLI_SCRIPT', true);
require('/var/www/moodle/config.php');
require_once($CFG->libdir . '/enrollib.php');
require_once($CFG->dirroot . '/course/lib.php');

$USER = get_admin();
\core\session\manager::set_user($USER);
global $DB;

$summary = '<p>🪙 מטבע אחד. כל הדלתות. לתמיד ♾️ תשלום אחד של 16.50 ₪ (כ-5 דולר) פותח את כל ארבעת הקורסים בתשלום: Insert Coin 🪙, Pieces of Eight 💰, Simulation Vault 🕹️ ו-Frontiers of Today 🚀 בלי מנוי ובלי חיוב חוזר 🚫 התשלום ב-PayPal 💳</p>'
    . '<p>מה יש היום: Insert Coin 🪙 — הצעצוע והאתגר (10 שאלות) של שלב Silent Hill 2. Pieces of Eight 💰 — החידות העמוקות בהכנה. Simulation Vault 🕹️ — הפרויקט הקטן הראשון בהכנה. Frontiers of Today 🚀 — התחזית הראשונה בהכנה.</p>'
    . '<p>כל מה שיתווסף בעתיד כלול ✨</p>'
    . '<p>⚠️ אחרי התשלום אין לסגור את הדפדפן. המתינו עד שהאתר חוזר והקורסים נפתחים.</p>';
$feedesc = 'תשלום אחד של 16.50 ₪ פותח את כל ארבעת הקורסים בתשלום. PayPal ישלח אישור תשלום. ⚠️ אחרי התשלום אין לסגור את הדפדפן; המתינו לחזרה לאתר.';
$paytext = '🪙 מטבע אחד פותח את כל ארבעת הקורסים: 16.50 ₪, פעם אחת 👉 לתשלום';

// 1. Hidden category.
$cat = $DB->get_record('course_categories', ['idnumber' => 'am-membership-cat']);
if (!$cat) {
    $cat = \core_course_category::create((object)[
        'name' => 'One Coin', 'idnumber' => 'am-membership-cat',
        'description' => '', 'descriptionformat' => FORMAT_HTML,
        'visible' => 0, 'parent' => 0, 'sortorder' => 99,
    ]);
    echo "created hidden category id {$cat->id}\n";
} else {
    echo "category exists id {$cat->id}\n";
}

// 2. One Coin course.
$course = $DB->get_record('course', ['idnumber' => 'am-membership']);
if (!$course) {
    $course = create_course((object)[
        'fullname' => 'One Coin 🔑', 'shortname' => 'one-coin',
        'idnumber' => 'am-membership', 'category' => $cat->id,
        'summary' => $summary, 'summaryformat' => FORMAT_HTML,
        'format' => 'topics', 'numsections' => 1, 'visible' => 1,
        'startdate' => time(), 'enablecompletion' => 1,
    ]);
    echo "created One Coin course id {$course->id}\n";
} else {
    $course->fullname = 'One Coin 🔑';
    $course->shortname = 'one-coin';
    $course->category = $cat->id;
    $course->summary = $summary;
    $course->summaryformat = FORMAT_HTML;
    $course->visible = 1;
    update_course($course);
    echo "updated One Coin course id {$course->id}\n";
}
$course = get_course($course->id);

// 3. The 16.50 ILS payment method.
$fee = null;
foreach (enrol_get_instances($course->id, false) as $i) {
    if ($i->enrol === 'fee') { $fee = $i; break; }
}
$studentrole = $DB->get_field('role', 'id', ['shortname' => 'student']);
if (!$fee) {
    $feeid = enrol_get_plugin('fee')->add_instance($course, [
        'name' => 'One Coin 🔑', 'customint1' => 1, 'cost' => '16.50',
        'currency' => 'ILS', 'roleid' => $studentrole, 'enrolperiod' => 0,
        'status' => ENROL_INSTANCE_ENABLED, 'customchar1' => $feedesc,
    ]);
    echo "created fee instance id $feeid\n";
} else {
    enrol_get_plugin('fee')->update_instance($fee, (object)[
        'name' => 'One Coin 🔑', 'customint1' => 1, 'cost' => '16.50',
        'currency' => 'ILS', 'roleid' => $studentrole, 'enrolperiod' => 0,
        'status' => ENROL_INSTANCE_ENABLED, 'customchar1' => $feedesc,
    ]);
    echo "updated fee instance id {$fee->id}\n";
}

// 4. One meta link from each of the four paid courses to One Coin.
foreach ([3, 6, 8, 10] as $cid) {
    $paid = get_course($cid);
    $exists = false;
    foreach (enrol_get_instances($paid->id, false) as $i) {
        if ($i->enrol === 'meta' && (int)$i->customint1 === (int)$course->id) { $exists = true; break; }
    }
    if ($exists) { echo "meta link exists on course $cid\n"; continue; }
    $id = enrol_get_plugin('meta')->add_instance($paid, [
        'customint1' => $course->id, 'status' => ENROL_INSTANCE_ENABLED,
    ]);
    echo "added meta link on course $cid (instance $id)\n";
}

// 5. The Hebrew pay link in the four summaries.
$url = $CFG->wwwroot . '/enrol/index.php?id=' . $course->id;
$link = '<p><a class="btn btn-primary" href="' . $url . '">' . $paytext . '</a></p>';
foreach ([3, 6, 8, 10] as $cid) {
    $paid = $DB->get_record('course', ['id' => $cid]);
    if (strpos($paid->summary, '/enrol/index.php?id=' . $course->id) === false) {
        $paid->summary = $paid->summary . $link;
        update_course($paid);
        echo "added pay link to course $cid\n";
    } else {
        echo "pay link already on course $cid\n";
    }
}
echo "ONE COIN id=".$course->id."\n";

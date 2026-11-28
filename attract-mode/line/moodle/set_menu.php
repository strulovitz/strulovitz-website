<?php
// Part 08, 8.9 -- one of "the hands": it changes Moodle through Moodle's OWN
// functions, never by writing into the database and never by editing a core
// file. Safe across upgrades.
//
// It reads the menu from attract-mode/site-pages/menu.txt (one "Text|URL" per
// line, content lives in Git) and sets it as the theme's custom menu.
//
// Run as the same user Moodle runs as:
//   sudo -u nir php attract-mode/line/moodle/set_menu.php

define('CLI_SCRIPT', true);
require('/var/www/moodle/config.php');
require_once($CFG->libdir . '/clilib.php');
require_once($CFG->libdir . '/adminlib.php');

$menuFile = __DIR__ . '/../../site-pages/menu.txt';
if (!is_file($menuFile)) {
    fwrite(STDERR, "menu.txt not found: $menuFile\n");
    exit(1);
}

$lines = array_filter(array_map('trim', file($menuFile)));
$items = array();
foreach ($lines as $n => $line) {
    if ($line === '' || $line[0] === '#') {
        continue;
    }
    if (strpos($line, '|') === false) {
        fwrite(STDERR, "line " . ($n + 1) . " has no | : $line\n");
        exit(1);
    }
    list($text, $url) = array_map('trim', explode('|', $line, 2));
    $items[] = $text . '|' . $url;
    echo "  menu item: $text -> $url\n";
}

// Moodle 5 renders the primary navigation from $CFG->custommenuitems (core),
// while older themes read their own copy. Both are set, so the menu appears
// whichever way the theme asks for it.
$menuText = implode("\n", $items);
set_config('custommenuitems', $menuText);
set_config('custommenuitems', $menuText, 'theme_boost');
// Part 08, 8.6: a visitor is let in as a guest with no click.
set_config('autologinguests', 1);
purge_all_caches();

echo "menu items set: " . count($items) . "\n";
echo "guest auto-login: on\n";
echo "caches purged\n";

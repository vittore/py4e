<?php

/**
 * These are some configuration variables that are not secure / sensitive
 *
 * This file is included at the end of tsugi/config.php
 */

// This is how the system will refer to itself.
$CFG->servicename = 'PY4E-IT';
$CFG->servicedesc = 'Python per Tutti';

// Default theme

$CFG->context_title = 'Python per Tutti';
$CFG->tool_folders = array("admin", "../tools", "../mod", "tool");

$CFG->youtube_playlist = 'PLlRFEj9H3Oj7Bp8-DfGpfAfDBiblRfl5p';

$CFG->sessionlifetime = 18*60*60;  // 18 hours

$CFG->privacy_url = $CFG->apphome . '/privacy';

$CFG->lessons = $CFG->dirroot.'/../lessons.json';

$CFG->youtube_url = $CFG->apphome . '/mod/youtube/';
$CFG->tdiscus = $CFG->wwwroot . '/tool/tdiscus/';
$CFG->google_login_redirect = $CFG->apphome . "/login";

$CFG->top_menu_callback = function() {
    global $CFG;
    $buildmenu = $CFG->dirroot.'/../buildmenu.php';
    if ( ! file_exists($buildmenu) ) {
        return false;
    }
    require_once $buildmenu;
    return buildMenu();
};

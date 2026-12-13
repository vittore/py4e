<?php

use \Tsugi\Util\U;

function buildMenu() {
    global $CFG, $USER;
    $R = $CFG->apphome . '/';
    $T = $CFG->wwwroot . '/';
    $adminmenu = isset($_COOKIE['adminmenu']) && $_COOKIE['adminmenu'] == "true";
    $isInstructor = (isset($USER) && $USER && isset($USER->instructor) && $USER->instructor)
        || (isset($_SESSION['instructor']) && $_SESSION['instructor']);
    $showCalendarDueUi = isset($_SESSION['id'])
        && U::isNotEmpty($CFG->lessons)
        && \Tsugi\Grades\GradeUtil::showDueDates(U::get($_SESSION, 'context_id', 0));

    $set = new \Tsugi\UI\MenuSet();
    $set->setHome($CFG->servicename, $CFG->apphome);
    $set->addLeft('Iniziare', $R.'install');
    $set->addLeft('Lezioni', $R.'lessons');
    if ( isset($_SESSION['id']) ) {
        $set->addLeft('Compiti', $R.'assignments');
    } else {
        $set->addLeft('Materiali', $R.'materials');
    }
    $set->addLeft('Libro', $R . 'book');

    $imenu = new \Tsugi\UI\Menu();
    $imenu->addLink('Insegnante', 'http://www.dr-chuck.com');
    $imenu->addLink('Office Hours', 'http://www.dr-chuck.com/office/');

    if ( isset($_SESSION['id']) ) {
        $submenu = new \Tsugi\UI\Menu();
        $submenu->addLink('Annunci', $R.'announcements');
        $submenu->addLink('Voti', $R.'grades');
        $submenu->addLink('Pagine', $R.'pages');
        if ( $isInstructor ) {
            $submenu->addLink('Notifiche', $R.'notifications');
        }
        $submenu->addLink('Corsi', 'https://online.dr-chuck.com', false, 'target="_self"');
        if ( isset($CFG->google_map_api_key) ) {
            $submenu->addLink('Mappa', $R.'map');
        }
        $submenu->addLink('Profilo', $R.'profile');
        if ( $showCalendarDueUi ) {
            $submenu->addLink('Calendario', $R.'calendar');
        }

        if ( \Tsugi\Core\Badges::checkBadgeConfig(false) === false ) {
            $submenu->addLink('Badge', $R.'badges');
        }
        $submenu->addLink('Materiali', $R.'materials');
        if ( $CFG->providekeys ) {
            $submenu->addLink('Integrazioni con LMS', $T . 'settings');
        }
        if ( isset($CFG->google_classroom_secret) && (int) ($_SESSION['gc_count'] ?? 0) > 0 ) {
            $submenu->addLink('Google Classroom', $T.'gclass/courses');
        }
        $submenu->addLink('App Store gratuito', 'https://www.tsugicloud.org');
        $submenu->addLink('Valuta questo corso', 'https://www.class-central.com/mooc/7363/python-for-everybody');
        $submenu->addLink('Privacy', $R.'privacy');
        if ( $adminmenu ) {
            $submenu->addLink('Amministra', $T . 'admin/');
        }
        $submenu->addLink('Esci', $R.'logout');

        if ( isset($_SESSION['avatar']) ) {
            $set->addRight('<img src="'.$_SESSION['avatar'].'" title="'.htmlentities(__('User Profile Menu - Includes logout')).'" style="height: 2em;" referrerpolicy="no-referrer" alt="Avatar" loading="lazy"/>', $submenu);
        } else {
            $set->addRight(htmlentities($_SESSION['displayname']), $submenu);
        }
    } else {
        $set->addRight('Accedi', $R.'login');
        $set->addRight('Corsi', 'https://online.dr-chuck.com', true, 'target="_self"');
    }

    $set->addRight('Insegnante', $imenu);

    if ( isset($_SESSION['id']) ) {
        $set->addRight(
            '<tsugi-notifications api-url="'. htmlspecialchars($T . 'api/notifications.php') . '" notifications-view-url="'. htmlspecialchars($R . 'notifications') . '" announcements-view-url="'. htmlspecialchars($R . 'announcements') . '"></tsugi-notifications>',
            false,
            true,
            'hidden-xs tsugi-wc-nav-item'
        );

        if ( $showCalendarDueUi ) {
            $set->addRight(
                '<tsugi-calendar-due api-url="'. htmlspecialchars($R . 'calendar/json') . '" lessons-url="'. htmlspecialchars($R . 'calendar') . '" calendar-url="'. htmlspecialchars($R . 'calendar') . '"></tsugi-calendar-due>',
                false,
                true,
                'hidden-xs tsugi-wc-nav-item'
            );
        }

        if ( \Tsugi\Controllers\Courses::showCoursesWidget() ) {
            $set->addRight(
                '<tsugi-courses api-url="'. htmlspecialchars($T . 'courses/json') . '" all-url="'. htmlspecialchars($T . 'courses') . '" enter-url="'. htmlspecialchars($T . 'courses') . '"></tsugi-courses>',
                false,
                true,
                'hidden-xs tsugi-wc-nav-item'
            );
        }
    }

    return($set);
}

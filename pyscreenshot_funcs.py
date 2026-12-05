"""مولّد تلقائياً — مكتبة pyscreenshot لـ APL.

مكتبة pyscreenshot للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pyscreenshot، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYSCREENSHOT_FUNCS = {
    "بيسكرينشوت_باكيند_فيرسيون": "pyscreenshot.backend_version",
    "بيسكرينشوت_باكيندس": "pyscreenshot.backends",
    "بيسكرينشوت_بلوجينس_باكيند_C_باكيند": "pyscreenshot.plugins.backend.CBackend",
    "بيسكرينشوت_بلوجينس_بيسيد_2_جرابويندو_بي_سيد_2_بوج_خطأ": "pyscreenshot.plugins.pyside2_grabwindow.PySide2BugError",
    "بيسكرينشوت_بلوجينس_بيسيد_2_جرابويندو_بي_سيد_2_جراب_نافذة": "pyscreenshot.plugins.pyside2_grabwindow.PySide2GrabWindow",
    "بيسكرينشوت_بلوجينس_بيسيد_2_جرابويندو_بي_سيد_2_جراب_نافذة_باكيند_فيرسيون": "pyscreenshot.plugins.pyside2_grabwindow.PySide2GrabWindow.backend_version",
    "بيسكرينشوت_بلوجينس_بيسيد_2_جرابويندو_بي_سيد_2_جراب_نافذة_جراب": "pyscreenshot.plugins.pyside2_grabwindow.PySide2GrabWindow.grab",
    "بيسكرينشوت_بلوجينس_بيسيد_2_جرابويندو_بي_سيد_2_جراب_نافذة_جراب_إلى_بوفير": "pyscreenshot.plugins.pyside2_grabwindow.PySide2GrabWindow.grab_to_buffer",
    "بيسكرينشوت_بلوجينس_بيسيد_جرابويندو_بي_سيد_جراب_نافذة": "pyscreenshot.plugins.pyside_grabwindow.PySideGrabWindow",
    "بيسكرينشوت_بلوجينس_بيسيد_جرابويندو_بي_سيد_جراب_نافذة_باكيند_فيرسيون": "pyscreenshot.plugins.pyside_grabwindow.PySideGrabWindow.backend_version",
    "بيسكرينشوت_بلوجينس_بيسيد_جرابويندو_بي_سيد_جراب_نافذة_جراب": "pyscreenshot.plugins.pyside_grabwindow.PySideGrabWindow.grab",
    "بيسكرينشوت_بلوجينس_بيسيد_جرابويندو_بي_سيد_جراب_نافذة_جراب_إلى_بوفير": "pyscreenshot.plugins.pyside_grabwindow.PySideGrabWindow.grab_to_buffer",
    "بيسكرينشوت_بلوجينس_بيلوراب_بيل_غلاف": "pyscreenshot.plugins.pilwrap.PilWrapper",
    "بيسكرينشوت_بلوجينس_بيلوراب_بيل_غلاف_باكيند_فيرسيون": "pyscreenshot.plugins.pilwrap.PilWrapper.backend_version",
    "بيسكرينشوت_بلوجينس_بيلوراب_بيل_غلاف_جراب": "pyscreenshot.plugins.pilwrap.PilWrapper.grab",
    "بيسكرينشوت_بلوجينس_جدك_3_بيكسبوف_جدك_3_باكيند_خطأ": "pyscreenshot.plugins.gdk3pixbuf.Gdk3BackendError",
    "بيسكرينشوت_بلوجينس_جدك_3_بيكسبوف_جدك_3_بيكسبوف_غلاف": "pyscreenshot.plugins.gdk3pixbuf.Gdk3PixbufWrapper",
    "بيسكرينشوت_بلوجينس_جدك_3_بيكسبوف_جدك_3_بيكسبوف_غلاف_باكيند_فيرسيون": "pyscreenshot.plugins.gdk3pixbuf.Gdk3PixbufWrapper.backend_version",
    "بيسكرينشوت_بلوجينس_جدك_3_بيكسبوف_جدك_3_بيكسبوف_غلاف_جراب": "pyscreenshot.plugins.gdk3pixbuf.Gdk3PixbufWrapper.grab",
    "بيسكرينشوت_بلوجينس_جريم_جريم_غلاف": "pyscreenshot.plugins.grim.GrimWrapper",
    "بيسكرينشوت_بلوجينس_جريم_جريم_غلاف_باكيند_فيرسيون": "pyscreenshot.plugins.grim.GrimWrapper.backend_version",
    "بيسكرينشوت_بلوجينس_جريم_جريم_غلاف_جراب": "pyscreenshot.plugins.grim.GrimWrapper.grab",
    "بيسكرينشوت_بلوجينس_جنوم_دبوس_جنوم_D_بوس_خطأ": "pyscreenshot.plugins.gnome_dbus.GnomeDBusError",
    "بيسكرينشوت_بلوجينس_جنوم_دبوس_جنوم_D_بوس_غلاف": "pyscreenshot.plugins.gnome_dbus.GnomeDBusWrapper",
    "بيسكرينشوت_بلوجينس_جنوم_دبوس_جنوم_D_بوس_غلاف_باكيند_فيرسيون": "pyscreenshot.plugins.gnome_dbus.GnomeDBusWrapper.backend_version",
    "بيسكرينشوت_بلوجينس_جنوم_دبوس_جنوم_D_بوس_غلاف_جراب": "pyscreenshot.plugins.gnome_dbus.GnomeDBusWrapper.grab",
    "بيسكرينشوت_بلوجينس_جنوم_سكرينشوت_جنوم_سكرينشوت_غلاف": "pyscreenshot.plugins.gnome_screenshot.GnomeScreenshotWrapper",
    "بيسكرينشوت_بلوجينس_جنوم_سكرينشوت_جنوم_سكرينشوت_غلاف_باكيند_فيرسيون": "pyscreenshot.plugins.gnome_screenshot.GnomeScreenshotWrapper.backend_version",
    "بيسكرينشوت_بلوجينس_جنوم_سكرينشوت_جنوم_سكرينشوت_غلاف_جراب": "pyscreenshot.plugins.gnome_screenshot.GnomeScreenshotWrapper.grab",
    "بيسكرينشوت_بلوجينس_سكروت_سكروت_غلاف": "pyscreenshot.plugins.scrot.ScrotWrapper",
    "بيسكرينشوت_بلوجينس_سكروت_سكروت_غلاف_باكيند_فيرسيون": "pyscreenshot.plugins.scrot.ScrotWrapper.backend_version",
    "بيسكرينشوت_بلوجينس_سكروت_سكروت_غلاف_جراب": "pyscreenshot.plugins.scrot.ScrotWrapper.grab",
    "بيسكرينشوت_بلوجينس_فريديسكتوب_دبوس_فريديسكتوب_D_بوس_خطأ": "pyscreenshot.plugins.freedesktop_dbus.FreedesktopDBusError",
    "بيسكرينشوت_بلوجينس_فريديسكتوب_دبوس_فريديسكتوب_D_بوس_غلاف": "pyscreenshot.plugins.freedesktop_dbus.FreedesktopDBusWrapper",
    "بيسكرينشوت_بلوجينس_فريديسكتوب_دبوس_فريديسكتوب_D_بوس_غلاف_باكيند_فيرسيون": "pyscreenshot.plugins.freedesktop_dbus.FreedesktopDBusWrapper.backend_version",
    "بيسكرينشوت_بلوجينس_فريديسكتوب_دبوس_فريديسكتوب_D_بوس_غلاف_جراب": "pyscreenshot.plugins.freedesktop_dbus.FreedesktopDBusWrapper.grab",
    "بيسكرينشوت_بلوجينس_قت_4_جرابويندو_قت_4_جراب_نافذة": "pyscreenshot.plugins.qt4grabwindow.Qt4GrabWindow",
    "بيسكرينشوت_بلوجينس_قت_4_جرابويندو_قت_4_جراب_نافذة_باكيند_فيرسيون": "pyscreenshot.plugins.qt4grabwindow.Qt4GrabWindow.backend_version",
    "بيسكرينشوت_بلوجينس_قت_4_جرابويندو_قت_4_جراب_نافذة_جراب": "pyscreenshot.plugins.qt4grabwindow.Qt4GrabWindow.grab",
    "بيسكرينشوت_بلوجينس_قت_4_جرابويندو_قت_4_جراب_نافذة_جراب_إلى_بوفير": "pyscreenshot.plugins.qt4grabwindow.Qt4GrabWindow.grab_to_buffer",
    "بيسكرينشوت_بلوجينس_قت_5_جرابويندو_قت_5_جراب_نافذة": "pyscreenshot.plugins.qt5grabwindow.Qt5GrabWindow",
    "بيسكرينشوت_بلوجينس_قت_5_جرابويندو_قت_5_جراب_نافذة_باكيند_فيرسيون": "pyscreenshot.plugins.qt5grabwindow.Qt5GrabWindow.backend_version",
    "بيسكرينشوت_بلوجينس_قت_5_جرابويندو_قت_5_جراب_نافذة_جراب": "pyscreenshot.plugins.qt5grabwindow.Qt5GrabWindow.grab",
    "بيسكرينشوت_بلوجينس_قت_5_جرابويندو_قت_5_جراب_نافذة_جراب_إلى_بوفير": "pyscreenshot.plugins.qt5grabwindow.Qt5GrabWindow.grab_to_buffer",
    "بيسكرينشوت_بلوجينس_كسنيب_كسنيب_غلاف": "pyscreenshot.plugins.ksnip.KsnipWrapper",
    "بيسكرينشوت_بلوجينس_كسنيب_كسنيب_غلاف_باكيند_فيرسيون": "pyscreenshot.plugins.ksnip.KsnipWrapper.backend_version",
    "بيسكرينشوت_بلوجينس_كسنيب_كسنيب_غلاف_جراب": "pyscreenshot.plugins.ksnip.KsnipWrapper.grab",
    "بيسكرينشوت_بلوجينس_كسود_اقرأ_كسود_يمج": "pyscreenshot.plugins.xwd.read_xwd_img",
    "بيسكرينشوت_بلوجينس_كسود_كسود_غلاف": "pyscreenshot.plugins.xwd.XwdWrapper",
    "بيسكرينشوت_بلوجينس_كسود_كسود_غلاف_باكيند_فيرسيون": "pyscreenshot.plugins.xwd.XwdWrapper.backend_version",
    "بيسكرينشوت_بلوجينس_كسود_كسود_غلاف_جراب": "pyscreenshot.plugins.xwd.XwdWrapper.grab",
    "بيسكرينشوت_بلوجينس_كوين_دبوس_كد_D_بوس_خطأ": "pyscreenshot.plugins.kwin_dbus.KdeDBusError",
    "بيسكرينشوت_بلوجينس_كوين_دبوس_كوين_D_بوس_غلاف": "pyscreenshot.plugins.kwin_dbus.KwinDBusWrapper",
    "بيسكرينشوت_بلوجينس_كوين_دبوس_كوين_D_بوس_غلاف_باكيند_فيرسيون": "pyscreenshot.plugins.kwin_dbus.KwinDBusWrapper.backend_version",
    "بيسكرينشوت_بلوجينس_كوين_دبوس_كوين_D_بوس_غلاف_جراب": "pyscreenshot.plugins.kwin_dbus.KwinDBusWrapper.grab",
    "بيسكرينشوت_بلوجينس_ماك_سكرينكابتور_سكرينكابتور_خطأ": "pyscreenshot.plugins.mac_screencapture.ScreencaptureError",
    "بيسكرينشوت_بلوجينس_ماك_سكرينكابتور_سكرينكابتور_غلاف": "pyscreenshot.plugins.mac_screencapture.ScreencaptureWrapper",
    "بيسكرينشوت_بلوجينس_ماك_سكرينكابتور_سكرينكابتور_غلاف_باكيند_فيرسيون": "pyscreenshot.plugins.mac_screencapture.ScreencaptureWrapper.backend_version",
    "بيسكرينشوت_بلوجينس_ماك_سكرينكابتور_سكرينكابتور_غلاف_جراب": "pyscreenshot.plugins.mac_screencapture.ScreencaptureWrapper.grab",
    "بيسكرينشوت_بلوجينس_ماك_كوارتز_ماك_كوارتز_غلاف": "pyscreenshot.plugins.mac_quartz.MacQuartzWrapper",
    "بيسكرينشوت_بلوجينس_ماك_كوارتز_ماك_كوارتز_غلاف_باكيند_فيرسيون": "pyscreenshot.plugins.mac_quartz.MacQuartzWrapper.backend_version",
    "بيسكرينشوت_بلوجينس_ماك_كوارتز_ماك_كوارتز_غلاف_جراب": "pyscreenshot.plugins.mac_quartz.MacQuartzWrapper.grab",
    "بيسكرينشوت_بلوجينس_مسوراب_مس_خطأ": "pyscreenshot.plugins.msswrap.MssError",
    "بيسكرينشوت_بلوجينس_مسوراب_مس_غلاف": "pyscreenshot.plugins.msswrap.MssWrapper",
    "بيسكرينشوت_بلوجينس_مسوراب_مس_غلاف_باكيند_فيرسيون": "pyscreenshot.plugins.msswrap.MssWrapper.backend_version",
    "بيسكرينشوت_بلوجينس_مسوراب_مس_غلاف_جراب": "pyscreenshot.plugins.msswrap.MssWrapper.grab",
    "بيسكرينشوت_بلوجينس_ميم_ميم_غلاف": "pyscreenshot.plugins.maim.MaimWrapper",
    "بيسكرينشوت_بلوجينس_ميم_ميم_غلاف_باكيند_فيرسيون": "pyscreenshot.plugins.maim.MaimWrapper.backend_version",
    "بيسكرينشوت_بلوجينس_ميم_ميم_غلاف_جراب": "pyscreenshot.plugins.maim.MaimWrapper.grab",
    "بيسكرينشوت_بلوجينس_وكسكرين_وكس_باكيند_خطأ": "pyscreenshot.plugins.wxscreen.WxBackendError",
    "بيسكرينشوت_بلوجينس_وكسكرين_وكس_سكرين": "pyscreenshot.plugins.wxscreen.WxScreen",
    "بيسكرينشوت_بلوجينس_وكسكرين_وكس_سكرين_باكيند_فيرسيون": "pyscreenshot.plugins.wxscreen.WxScreen.backend_version",
    "بيسكرينشوت_بلوجينس_وكسكرين_وكس_سكرين_جراب": "pyscreenshot.plugins.wxscreen.WxScreen.grab",
    "بيسكرينشوت_بلوجينس_يماجيماجيك_يماجيماجيك_باكيند_خطأ": "pyscreenshot.plugins.imagemagick.ImagemagickBackendError",
    "بيسكرينشوت_بلوجينس_يماجيماجيك_يماجيماجيك_غلاف": "pyscreenshot.plugins.imagemagick.ImagemagickWrapper",
    "بيسكرينشوت_بلوجينس_يماجيماجيك_يماجيماجيك_غلاف_باكيند_فيرسيون": "pyscreenshot.plugins.imagemagick.ImagemagickWrapper.backend_version",
    "بيسكرينشوت_بلوجينس_يماجيماجيك_يماجيماجيك_غلاف_جراب": "pyscreenshot.plugins.imagemagick.ImagemagickWrapper.grab",
    "بيسكرينشوت_تشيك_سبيدتيست_سبيدتيست": "pyscreenshot.check.speedtest.speedtest",
    "بيسكرينشوت_تشيك_سبيدتيست_شغّل": "pyscreenshot.check.speedtest.run",
    "بيسكرينشوت_تشيك_سبيدتيست_شغّل_كل": "pyscreenshot.check.speedtest.run_all",
    "بيسكرينشوت_تشيك_شوال_شو": "pyscreenshot.check.showall.show",
    "بيسكرينشوت_تشيك_فيرسيونس_برينت_اسم_فيرسيون": "pyscreenshot.check.versions.print_name_version",
    "بيسكرينشوت_تشيك_فيرسيونس_برينت_فيرسيونس": "pyscreenshot.check.versions.print_versions",
    "بيسكرينشوت_تشيلدبروك_تشيلدبروسيس_باكيند_فيرسيون": "pyscreenshot.childproc.childprocess_backend_version",
    "بيسكرينشوت_تشيلدبروك_تشيلدبروسيس_جراب": "pyscreenshot.childproc.childprocess_grab",
    "بيسكرينشوت_تيمبيكسبورت_اقرأ_بروج_يمج": "pyscreenshot.tempexport.read_prog_img",
    "بيسكرينشوت_تيمبيكسبورت_اقرأ_فونك_يمج": "pyscreenshot.tempexport.read_func_img",
    "بيسكرينشوت_تيمبيكسبورت_شغّل_بروج_خطأ": "pyscreenshot.tempexport.RunProgError",
    "بيسكرينشوت_جراب": "pyscreenshot.grab",
    "بيسكرينشوت_كلي_برينت_باكيند_فيرسيون_مين": "pyscreenshot.cli.print_backend_version.main",
    "بيسكرينشوت_كلي_جراب_مين": "pyscreenshot.cli.grab.main",
    "بيسكرينشوت_لودير_اوتو": "pyscreenshot.loader.auto",
    "بيسكرينشوت_لودير_باكيند_جراب": "pyscreenshot.loader.backend_grab",
    "بيسكرينشوت_لودير_باكيند_فيرسيون_2": "pyscreenshot.loader.backend_version2",
    "بيسكرينشوت_لودير_باكيندس": "pyscreenshot.loader.backends",
    "بيسكرينشوت_لودير_سيليكت_تشيلدبروسيس": "pyscreenshot.loader.select_childprocess",
    "بيسكرينشوت_لودير_فورك": "pyscreenshot.loader.force",
    "بيسكرينشوت_لودير_قت": "pyscreenshot.loader.qt",
    "بيسكرينشوت_وتيل_بلاتفورم_هل_لينوكس": "pyscreenshot.util.platform_is_linux",
    "بيسكرينشوت_وتيل_بلاتفورم_هل_وسكس": "pyscreenshot.util.platform_is_osx",
    "بيسكرينشوت_وتيل_بلاتفورم_هل_وين": "pyscreenshot.util.platform_is_win",
    "بيسكرينشوت_وتيل_بي_مينور": "pyscreenshot.util.py_minor",
    "بيسكرينشوت_وتيل_شغّل_مود_اس_سوبروك": "pyscreenshot.util.run_mod_as_subproc",
    "بيسكرينشوت_وتيل_وس_كس_ديسبلي": "pyscreenshot.util.use_x_display",
    "بيسكرينشوت_وتيل_يكستراكت_فيرسيون": "pyscreenshot.util.extract_version",
    "بيسكرينشوت_ير_فيليد_باكيند_خطأ": "pyscreenshot.err.FailedBackendError",
}

PYSCREENSHOT_CONSTS = {
    "بيسكرينشوت_بلوجينس_باكيند_ونكنون_فيرسيون": "pyscreenshot.plugins.backend.UNKNOWN_VERSION",
    "بيسكرينشوت_بلوجينس_جريم_بروجرام": "pyscreenshot.plugins.grim.PROGRAM",
    "بيسكرينشوت_بلوجينس_جريم_ونكنون_فيرسيون": "pyscreenshot.plugins.grim.UNKNOWN_VERSION",
    "بيسكرينشوت_بلوجينس_جنوم_دبوس_ونكنون_فيرسيون": "pyscreenshot.plugins.gnome_dbus.UNKNOWN_VERSION",
    "بيسكرينشوت_بلوجينس_جنوم_سكرينشوت_بروجرام": "pyscreenshot.plugins.gnome_screenshot.PROGRAM",
    "بيسكرينشوت_بلوجينس_سكروت_بروجرام": "pyscreenshot.plugins.scrot.PROGRAM",
    "بيسكرينشوت_بلوجينس_فريديسكتوب_دبوس_ونكنون_فيرسيون": "pyscreenshot.plugins.freedesktop_dbus.UNKNOWN_VERSION",
    "بيسكرينشوت_بلوجينس_كسنيب_بروجرام": "pyscreenshot.plugins.ksnip.PROGRAM",
    "بيسكرينشوت_بلوجينس_كسود_بروجرام": "pyscreenshot.plugins.xwd.PROGRAM",
    "بيسكرينشوت_بلوجينس_كوين_دبوس_ونكنون_فيرسيون": "pyscreenshot.plugins.kwin_dbus.UNKNOWN_VERSION",
    "بيسكرينشوت_بلوجينس_ماك_سكرينكابتور_بروجرام": "pyscreenshot.plugins.mac_screencapture.PROGRAM",
    "بيسكرينشوت_بلوجينس_ماك_سكرينكابتور_ونكنون_فيرسيون": "pyscreenshot.plugins.mac_screencapture.UNKNOWN_VERSION",
    "بيسكرينشوت_بلوجينس_ميم_بروجرام": "pyscreenshot.plugins.maim.PROGRAM",
    "بيسكرينشوت_بلوجينس_يماجيماجيك_بروجرام": "pyscreenshot.plugins.imagemagick.PROGRAM",
}

IMPORT_MODULES = ['pyscreenshot', 'pyscreenshot.check.showall', 'pyscreenshot.check.speedtest', 'pyscreenshot.check.versions', 'pyscreenshot.childproc', 'pyscreenshot.cli.grab', 'pyscreenshot.cli.print_backend_version', 'pyscreenshot.err', 'pyscreenshot.loader', 'pyscreenshot.plugins.backend', 'pyscreenshot.plugins.freedesktop_dbus', 'pyscreenshot.plugins.gdk3pixbuf', 'pyscreenshot.plugins.gnome_dbus', 'pyscreenshot.plugins.gnome_screenshot', 'pyscreenshot.plugins.grim', 'pyscreenshot.plugins.imagemagick', 'pyscreenshot.plugins.ksnip', 'pyscreenshot.plugins.kwin_dbus', 'pyscreenshot.plugins.mac_quartz', 'pyscreenshot.plugins.mac_screencapture', 'pyscreenshot.plugins.maim', 'pyscreenshot.plugins.msswrap', 'pyscreenshot.plugins.pilwrap', 'pyscreenshot.plugins.pyside2_grabwindow', 'pyscreenshot.plugins.pyside_grabwindow', 'pyscreenshot.plugins.qt4grabwindow', 'pyscreenshot.plugins.qt5grabwindow', 'pyscreenshot.plugins.scrot', 'pyscreenshot.plugins.wxscreen', 'pyscreenshot.plugins.xwd', 'pyscreenshot.tempexport', 'pyscreenshot.util']
IMPORT_CHECK = r"(?<![\w.])(?:pyscreenshot)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYSCREENSHOT_HELP = [
    "# pyscreenshot - مكتبة pyscreenshot للغة APL",
]

_PYSCREENSHOT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pyscreenshot_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYSCREENSHOT_CONSTS:
        return PYSCREENSHOT_CONSTS[word]
    if word in PYSCREENSHOT_FUNCS:
        return PYSCREENSHOT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYSCREENSHOT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYSCREENSHOT_TOKEN.sub(_pyscreenshot_replace, text)

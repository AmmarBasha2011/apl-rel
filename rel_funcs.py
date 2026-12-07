"""مولّد تلقائياً — مكتبة rel لـ APL.

مكتبة rel للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية rel، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

REL_FUNCS = {
    "ريل_بوف_بوف_اكتب": "rel.buff.BuffWrite",
    "ريل_بوف_بوف_اكتب_اكتب": "rel.buff.BuffWrite.write",
    "ريل_بوف_بوف_اكتب_ريسيت": "rel.buff.BuffWrite.reset",
    "ريل_بوف_بوف_اكتب_سجل": "rel.buff.BuffWrite.log",
    "ريل_بوف_بوف_اكتب_ينجيست": "rel.buff.BuffWrite.ingest",
    "ريل_بوف_بوف_وريتير": "rel.buff.BuffWriter",
    "ريل_بوف_بوف_وريتير_اكتب": "rel.buff.BuffWriter.write",
    "ريل_بوف_بوف_وريتير_خطأ": "rel.buff.BuffWriter.error",
    "ريل_بوف_بوف_وريتير_ريليس": "rel.buff.BuffWriter.release",
    "ريل_بوف_بوف_وريتير_سجل": "rel.buff.BuffWriter.log",
    "ريل_بوف_بوف_وريتير_ليستين": "rel.buff.BuffWriter.listen",
    "ريل_بوف_بوف_وريتير_ينجيست": "rel.buff.BuffWriter.ingest",
    "ريل_بوف_بوفوريت": "rel.buff.buffwrite",
    "ريل_بوف_ريليس_بوف": "rel.buff.release_buff",
    "ريل_تولس_تيمير": "rel.tools.Timer",
    "ريل_تولس_تيمير_CLI": "rel.tools.timerCLI",
    "ريل_تولس_تيمير_إيقاف": "rel.tools.Timer.stop",
    "ريل_تولس_تيمير_الارم": "rel.tools.Timer.alarm",
    "ريل_تولس_تيمير_بدء": "rel.tools.Timer.start",
    "ريل_تولس_تيمير_حدّث": "rel.tools.Timer.update",
    "ريل_تولس_خطأ": "rel.tools.error",
    "ريل_تولس_نوتيك": "rel.tools.notice",
    "ريل_تولس_يكسيت": "rel.tools.exit",
    "ريل_ريجيسترار_بول_ريجيسترار": "rel.registrar.PollRegistrar",
    "ريل_ريجيسترار_بول_ريجيسترار_أضف": "rel.registrar.PollRegistrar.add",
    "ريل_ريجيسترار_بول_ريجيسترار_احذف": "rel.registrar.PollRegistrar.remove",
    "ريل_ريجيسترار_بول_ريجيسترار_تشيك_يفينتس": "rel.registrar.PollRegistrar.check_events",
    "ريل_ريجيسترار_بول_ريجيسترار_ريجيستير": "rel.registrar.PollRegistrar.register",
    "ريل_ريجيسترار_ريجيسترار": "rel.registrar.Registrar",
    "ريل_ريجيسترار_ريجيسترار_أضف_تيمير": "rel.registrar.Registrar.add_timer",
    "ريل_ريجيسترار_ريجيسترار_ابورت": "rel.registrar.Registrar.abort",
    "ريل_ريجيسترار_ريجيسترار_ابورت_برانتش": "rel.registrar.Registrar.abort_branch",
    "ريل_ريجيسترار_ريجيسترار_احذف_تيمير": "rel.registrar.Registrar.remove_timer",
    "ريل_ريجيسترار_ريجيسترار_اقرأ": "rel.registrar.Registrar.read",
    "ريل_ريجيسترار_ريجيسترار_اكتب": "rel.registrar.Registrar.write",
    "ريل_ريجيسترار_ريجيسترار_باوس": "rel.registrar.Registrar.pause",
    "ريل_ريجيسترار_ريجيسترار_تشيك_تيميرس": "rel.registrar.Registrar.check_timers",
    "ريل_ريجيسترار_ريجيسترار_خطأ": "rel.registrar.Registrar.error",
    "ريل_ريجيسترار_ريجيسترار_ديسباتش": "rel.registrar.Registrar.dispatch",
    "ريل_ريجيسترار_ريجيسترار_رد_نداء": "rel.registrar.Registrar.callback",
    "ريل_ريجيسترار_ريجيسترار_ريبورت": "rel.registrar.Registrar.report",
    "ريل_ريجيسترار_ريجيسترار_سيجنال": "rel.registrar.Registrar.signal",
    "ريل_ريجيسترار_ريجيسترار_سيجنال_أضف": "rel.registrar.Registrar.signal_add",
    "ريل_ريجيسترار_ريجيسترار_سيجنال_احذف": "rel.registrar.Registrar.signal_remove",
    "ريل_ريجيسترار_ريجيسترار_لوب": "rel.registrar.Registrar.loop",
    "ريل_ريجيسترار_ريجيسترار_مهلة": "rel.registrar.Registrar.timeout",
    "ريل_ريجيسترار_ريجيسترار_هاندل_خطأ": "rel.registrar.Registrar.handle_error",
    "ريل_ريجيسترار_ريجيسترار_هاندل_خطأ_ناه": "rel.registrar.Registrar.handle_error_nah",
    "ريل_ريجيسترار_ريجيسترار_يفينت": "rel.registrar.Registrar.event",
    "ريل_ريجيسترار_ريجيسترار_ينيت": "rel.registrar.Registrar.init",
    "ريل_ريجيسترار_سيليكت_ريجيسترار": "rel.registrar.SelectRegistrar",
    "ريل_ريجيسترار_سيليكت_ريجيسترار_أضف": "rel.registrar.SelectRegistrar.add",
    "ريل_ريجيسترار_سيليكت_ريجيسترار_احذف": "rel.registrar.SelectRegistrar.remove",
    "ريل_ريجيسترار_سيليكت_ريجيسترار_تشيك_يفينتس": "rel.registrar.SelectRegistrar.check_events",
    "ريل_ريجيسترار_سيليكت_ريجيسترار_دو_تشيك": "rel.registrar.SelectRegistrar.do_check",
    "ريل_ريجيسترار_ضبط_توربو": "rel.registrar.set_turbo",
    "ريل_ريجيسترار_ضبط_نوم": "rel.registrar.set_sleep",
    "ريل_ريجيسترار_كبينت": "rel.registrar.kbint",
    "ريل_ريجيسترار_كويوي_ريجيسترار": "rel.registrar.KqueueRegistrar",
    "ريل_ريجيسترار_كويوي_ريجيسترار_أضف": "rel.registrar.KqueueRegistrar.add",
    "ريل_ريجيسترار_كويوي_ريجيسترار_ابورت": "rel.registrar.KqueueRegistrar.abort",
    "ريل_ريجيسترار_كويوي_ريجيسترار_احذف": "rel.registrar.KqueueRegistrar.remove",
    "ريل_ريجيسترار_كويوي_ريجيسترار_تشيك_يفينتس": "rel.registrar.KqueueRegistrar.check_events",
    "ريل_ريجيسترار_يبول_ريجيسترار": "rel.registrar.EpollRegistrar",
    "ريل_ريل_إيقاف": "rel.rel.stop",
    "ريل_ريل_ابورت": "rel.rel.abort",
    "ريل_ريل_ابورت_برانتش": "rel.rel.abort_branch",
    "ريل_ريل_اقرأ": "rel.rel.read",
    "ريل_ريل_اكتب": "rel.rel.write",
    "ريل_ريل_باوس": "rel.rel.pause",
    "ريل_ريل_بدء": "rel.rel.start",
    "ريل_ريل_تشيك_ينيت": "rel.rel.check_init",
    "ريل_ريل_تيك": "rel.rel.tick",
    "ريل_ريل_ثريد": "rel.rel.thread",
    "ريل_ريل_ثريد_تشيكير": "rel.rel.Thread_Checker",
    "ريل_ريل_ثريد_تشيكير_إيقاف": "rel.rel.Thread_Checker.stop",
    "ريل_ريل_ثريد_تشيكير_تشيك": "rel.rel.Thread_Checker.check",
    "ريل_ريل_ثريد_تشيكير_جو": "rel.rel.Thread_Checker.go",
    "ريل_ريل_ثريد_تشيكير_ريليس": "rel.rel.Thread_Checker.release",
    "ريل_ريل_جلب_ريجيسترار": "rel.rel.get_registrar",
    "ريل_ريل_خطأ": "rel.rel.error",
    "ريل_ريل_ديسباتش": "rel.rel.dispatch",
    "ريل_ريل_ريبورت": "rel.rel.report",
    "ريل_ريل_ريسوم": "rel.rel.resume",
    "ريل_ريل_ساف_اقرأ": "rel.rel.safe_read",
    "ريل_ريل_سيجنال": "rel.rel.signal",
    "ريل_ريل_لوب": "rel.rel.loop",
    "ريل_ريل_مهلة": "rel.rel.timeout",
    "ريل_ريل_هل_رونينج": "rel.rel.is_running",
    "ريل_ريل_وفيريد": "rel.rel.override",
    "ريل_ريل_يفينت": "rel.rel.event",
    "ريل_ريل_ينيت": "rel.rel.init",
    "ريل_ريل_ينيتياليز": "rel.rel.initialize",
    "ريل_ليستينير_تيمير": "rel.listener.Timer",
    "ريل_ليستينير_تيمير_أضف": "rel.listener.Timer.add",
    "ريل_ليستينير_تيمير_احذف": "rel.listener.Timer.delete",
    "ريل_ليستينير_تيمير_بيندينج": "rel.listener.Timer.pending",
    "ريل_ليستينير_تيمير_تشيك": "rel.listener.Timer.check",
    "ريل_ليستينير_سوكيت_IO": "rel.listener.SocketIO",
    "ريل_ليستينير_سوكيت_IO_أضف": "rel.listener.SocketIO.add",
    "ريل_ليستينير_سوكيت_IO_احذف": "rel.listener.SocketIO.delete",
    "ريل_ليستينير_سوكيت_IO_بيرسيستينت": "rel.listener.SocketIO.persistent",
    "ريل_ليستينير_سوكيت_IO_بيندينج": "rel.listener.SocketIO.pending",
    "ريل_ليستينير_سوكيت_IO_ديريفيرينك": "rel.listener.SocketIO.dereference",
    "ريل_ليستينير_سوكيت_IO_رد_نداء": "rel.listener.SocketIO.callback",
    "ريل_ليستينير_سيجنال": "rel.listener.Signal",
    "ريل_ليستينير_سيجنال_أضف": "rel.listener.Signal.add",
    "ريل_ليستينير_سيجنال_احذف": "rel.listener.Signal.delete",
    "ريل_ليستينير_سيجنال_بيندينج": "rel.listener.Signal.pending",
    "ريل_ليستينير_سيجنال_رد_نداء": "rel.listener.Signal.callback",
    "ريل_ليستينير_سيجنال_ريسيت": "rel.listener.Signal.reset",
    "ريل_ليستينير_يحتوي": "rel.listener.contains",
    "ريل_ليستينير_يفينت": "rel.listener.Event",
    "ريل_ليستينير_يفينت_أضف": "rel.listener.Event.add",
    "ريل_ليستينير_يفينت_احذف": "rel.listener.Event.delete",
    "ريل_ليستينير_يفينت_بيندينج": "rel.listener.Event.pending",
    "ريل_ليستينير_يفينت_رد_نداء": "rel.listener.Event.callback",
    "ريل_ليستينير_يفينت_سباون_تشيلدرين": "rel.listener.Event.spawn_children",
    "ريل_وتيل_اسك": "rel.util.ask",
    "ريل_وتيل_باسيك": "rel.util.Basic",
    "ريل_وتيل_باسيك_سجل": "rel.util.Basic.log",
    "ريل_وتيل_ترانسبير": "rel.util.transpire",
    "ريل_وتيل_سجل": "rel.util.log",
    "ريل_وتيل_ضبط_فيربوس": "rel.util.set_verbose",
    "ريل_وتيل_لاود_ليستين": "rel.util.loudListen",
    "ريل_وتيل_ليستين": "rel.util.listen",
    "ريل_وتيل_نوت_ليستينينج": "rel.util.notListening",
    "ريل_وتيل_وهين": "rel.util.when",
    "ريل_وتيل_يميت": "rel.util.emit",
    "ريل_يرورس_ابورت_برانتش": "rel.errors.AbortBranch",
}

REL_CONSTS = {
    "ريل_EV_READ": "rel.EV_READ",
    "ريل_EV_WRITE": "rel.EV_WRITE",
    "ريل_EV_بيرسيست": "rel.EV_PERSIST",
    "ريل_EV_سيجنال": "rel.EV_SIGNAL",
    "ريل_EV_مهلة": "rel.EV_TIMEOUT",
    "ريل_بوف_WMAX": "rel.buff.WMAX",
    "ريل_تولس_RT_MEDIA": "rel.tools.RT_MEDIA",
    "ريل_تولس_RT_USAGE": "rel.tools.RT_USAGE",
    "ريل_ريجيسترار_SEL_MAX_FD": "rel.registrar.SEL_MAX_FD",
    "ريل_ريجيسترار_SLEEP_SEC": "rel.registrar.SLEEP_SEC",
    "ريل_ريجيسترار_SLEEP_TURBO": "rel.registrar.SLEEP_TURBO",
    "ريل_ريجيسترار_ليستين_POLL": "rel.registrar.LISTEN_POLL",
    "ريل_ريجيسترار_ليستين_سيليكت": "rel.registrar.LISTEN_SELECT",
    "ريل_ريجيسترار_ليستين_كويوي": "rel.registrar.LISTEN_KQUEUE",
    "ريل_ريل_EV_READ": "rel.rel.EV_READ",
    "ريل_ريل_EV_WRITE": "rel.rel.EV_WRITE",
    "ريل_ريل_EV_بيرسيست": "rel.rel.EV_PERSIST",
    "ريل_ريل_EV_سيجنال": "rel.rel.EV_SIGNAL",
    "ريل_ريل_EV_مهلة": "rel.rel.EV_TIMEOUT",
    "ريل_ريل_SAFE_READ": "rel.rel.SAFE_READ",
    "ريل_ليستينير_EV_READ": "rel.listener.EV_READ",
    "ريل_ليستينير_EV_WRITE": "rel.listener.EV_WRITE",
    "ريل_ليستينير_EV_بيرسيست": "rel.listener.EV_PERSIST",
    "ريل_ليستينير_EV_سيجنال": "rel.listener.EV_SIGNAL",
    "ريل_ليستينير_EV_مهلة": "rel.listener.EV_TIMEOUT",
    "ريل_وتيل_LOUD": "rel.util.LOUD",
}

IMPORT_MODULES = ['rel', 'rel.buff', 'rel.errors', 'rel.listener', 'rel.registrar', 'rel.rel', 'rel.tools', 'rel.util']
IMPORT_CHECK = r"(?<![\w.])(?:rel)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

REL_HELP = [
    "# rel - مكتبة rel للغة APL",
]

_REL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _rel_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in REL_CONSTS:
        return REL_CONSTS[word]
    if word in REL_FUNCS:
        return REL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def REL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _REL_TOKEN.sub(_rel_replace, text)

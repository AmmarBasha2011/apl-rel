# مكتبة rel للغة APL

مكتبة rel للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `rel`.

## التثبيت

```
عمار مكتبة تحميل rel
```

أو من داخل مشروعك:

```apl
استورد rel
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `rel`، فلازم تكون متسطبة:

```
pip install rel
```

## الكلمات اللي بتضيفها

**156 عنصراً عربياً** (الدوال: 130، الثوابت: 26).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ريل_بوف_بوف_اكتب` | `rel.buff.BuffWrite` | دالة |
| `ريل_بوف_بوف_اكتب_اكتب` | `rel.buff.BuffWrite.write` | دالة |
| `ريل_بوف_بوف_اكتب_ريسيت` | `rel.buff.BuffWrite.reset` | دالة |
| `ريل_بوف_بوف_اكتب_سجل` | `rel.buff.BuffWrite.log` | دالة |
| `ريل_بوف_بوف_اكتب_ينجيست` | `rel.buff.BuffWrite.ingest` | دالة |
| `ريل_بوف_بوف_وريتير` | `rel.buff.BuffWriter` | دالة |
| `ريل_بوف_بوف_وريتير_اكتب` | `rel.buff.BuffWriter.write` | دالة |
| `ريل_بوف_بوف_وريتير_خطأ` | `rel.buff.BuffWriter.error` | دالة |
| `ريل_بوف_بوف_وريتير_ريليس` | `rel.buff.BuffWriter.release` | دالة |
| `ريل_بوف_بوف_وريتير_سجل` | `rel.buff.BuffWriter.log` | دالة |
| `ريل_بوف_بوف_وريتير_ليستين` | `rel.buff.BuffWriter.listen` | دالة |
| `ريل_بوف_بوف_وريتير_ينجيست` | `rel.buff.BuffWriter.ingest` | دالة |
| `ريل_بوف_بوفوريت` | `rel.buff.buffwrite` | دالة |
| `ريل_بوف_ريليس_بوف` | `rel.buff.release_buff` | دالة |
| `ريل_تولس_تيمير` | `rel.tools.Timer` | دالة |
| `ريل_تولس_تيمير_CLI` | `rel.tools.timerCLI` | دالة |
| `ريل_تولس_تيمير_إيقاف` | `rel.tools.Timer.stop` | دالة |
| `ريل_تولس_تيمير_الارم` | `rel.tools.Timer.alarm` | دالة |
| `ريل_تولس_تيمير_بدء` | `rel.tools.Timer.start` | دالة |
| `ريل_تولس_تيمير_حدّث` | `rel.tools.Timer.update` | دالة |
| `ريل_تولس_خطأ` | `rel.tools.error` | دالة |
| `ريل_تولس_نوتيك` | `rel.tools.notice` | دالة |
| `ريل_تولس_يكسيت` | `rel.tools.exit` | دالة |
| `ريل_ريجيسترار_بول_ريجيسترار` | `rel.registrar.PollRegistrar` | دالة |
| `ريل_ريجيسترار_بول_ريجيسترار_أضف` | `rel.registrar.PollRegistrar.add` | دالة |
| `ريل_ريجيسترار_بول_ريجيسترار_احذف` | `rel.registrar.PollRegistrar.remove` | دالة |
| `ريل_ريجيسترار_بول_ريجيسترار_تشيك_يفينتس` | `rel.registrar.PollRegistrar.check_events` | دالة |
| `ريل_ريجيسترار_بول_ريجيسترار_ريجيستير` | `rel.registrar.PollRegistrar.register` | دالة |
| `ريل_ريجيسترار_ريجيسترار` | `rel.registrar.Registrar` | دالة |
| `ريل_ريجيسترار_ريجيسترار_أضف_تيمير` | `rel.registrar.Registrar.add_timer` | دالة |
| `ريل_ريجيسترار_ريجيسترار_ابورت` | `rel.registrar.Registrar.abort` | دالة |
| `ريل_ريجيسترار_ريجيسترار_ابورت_برانتش` | `rel.registrar.Registrar.abort_branch` | دالة |
| `ريل_ريجيسترار_ريجيسترار_احذف_تيمير` | `rel.registrar.Registrar.remove_timer` | دالة |
| `ريل_ريجيسترار_ريجيسترار_اقرأ` | `rel.registrar.Registrar.read` | دالة |
| `ريل_ريجيسترار_ريجيسترار_اكتب` | `rel.registrar.Registrar.write` | دالة |
| `ريل_ريجيسترار_ريجيسترار_باوس` | `rel.registrar.Registrar.pause` | دالة |
| `ريل_ريجيسترار_ريجيسترار_تشيك_تيميرس` | `rel.registrar.Registrar.check_timers` | دالة |
| `ريل_ريجيسترار_ريجيسترار_خطأ` | `rel.registrar.Registrar.error` | دالة |
| `ريل_ريجيسترار_ريجيسترار_ديسباتش` | `rel.registrar.Registrar.dispatch` | دالة |
| `ريل_ريجيسترار_ريجيسترار_رد_نداء` | `rel.registrar.Registrar.callback` | دالة |
| `ريل_ريجيسترار_ريجيسترار_ريبورت` | `rel.registrar.Registrar.report` | دالة |
| `ريل_ريجيسترار_ريجيسترار_سيجنال` | `rel.registrar.Registrar.signal` | دالة |
| `ريل_ريجيسترار_ريجيسترار_سيجنال_أضف` | `rel.registrar.Registrar.signal_add` | دالة |
| `ريل_ريجيسترار_ريجيسترار_سيجنال_احذف` | `rel.registrar.Registrar.signal_remove` | دالة |
| `ريل_ريجيسترار_ريجيسترار_لوب` | `rel.registrar.Registrar.loop` | دالة |
| `ريل_ريجيسترار_ريجيسترار_مهلة` | `rel.registrar.Registrar.timeout` | دالة |
| `ريل_ريجيسترار_ريجيسترار_هاندل_خطأ` | `rel.registrar.Registrar.handle_error` | دالة |
| `ريل_ريجيسترار_ريجيسترار_هاندل_خطأ_ناه` | `rel.registrar.Registrar.handle_error_nah` | دالة |
| `ريل_ريجيسترار_ريجيسترار_يفينت` | `rel.registrar.Registrar.event` | دالة |
| `ريل_ريجيسترار_ريجيسترار_ينيت` | `rel.registrar.Registrar.init` | دالة |
| `ريل_ريجيسترار_سيليكت_ريجيسترار` | `rel.registrar.SelectRegistrar` | دالة |
| `ريل_ريجيسترار_سيليكت_ريجيسترار_أضف` | `rel.registrar.SelectRegistrar.add` | دالة |
| `ريل_ريجيسترار_سيليكت_ريجيسترار_احذف` | `rel.registrar.SelectRegistrar.remove` | دالة |
| `ريل_ريجيسترار_سيليكت_ريجيسترار_تشيك_يفينتس` | `rel.registrar.SelectRegistrar.check_events` | دالة |
| `ريل_ريجيسترار_سيليكت_ريجيسترار_دو_تشيك` | `rel.registrar.SelectRegistrar.do_check` | دالة |
| `ريل_ريجيسترار_ضبط_توربو` | `rel.registrar.set_turbo` | دالة |
| `ريل_ريجيسترار_ضبط_نوم` | `rel.registrar.set_sleep` | دالة |
| `ريل_ريجيسترار_كبينت` | `rel.registrar.kbint` | دالة |
| `ريل_ريجيسترار_كويوي_ريجيسترار` | `rel.registrar.KqueueRegistrar` | دالة |
| `ريل_ريجيسترار_كويوي_ريجيسترار_أضف` | `rel.registrar.KqueueRegistrar.add` | دالة |
| `ريل_ريجيسترار_كويوي_ريجيسترار_ابورت` | `rel.registrar.KqueueRegistrar.abort` | دالة |
| `ريل_ريجيسترار_كويوي_ريجيسترار_احذف` | `rel.registrar.KqueueRegistrar.remove` | دالة |
| `ريل_ريجيسترار_كويوي_ريجيسترار_تشيك_يفينتس` | `rel.registrar.KqueueRegistrar.check_events` | دالة |
| `ريل_ريجيسترار_يبول_ريجيسترار` | `rel.registrar.EpollRegistrar` | دالة |
| `ريل_ريل_إيقاف` | `rel.rel.stop` | دالة |
| `ريل_ريل_ابورت` | `rel.rel.abort` | دالة |
| `ريل_ريل_ابورت_برانتش` | `rel.rel.abort_branch` | دالة |
| `ريل_ريل_اقرأ` | `rel.rel.read` | دالة |
| `ريل_ريل_اكتب` | `rel.rel.write` | دالة |
| `ريل_ريل_باوس` | `rel.rel.pause` | دالة |
| `ريل_ريل_بدء` | `rel.rel.start` | دالة |
| `ريل_ريل_تشيك_ينيت` | `rel.rel.check_init` | دالة |
| `ريل_ريل_تيك` | `rel.rel.tick` | دالة |
| `ريل_ريل_ثريد` | `rel.rel.thread` | دالة |
| `ريل_ريل_ثريد_تشيكير` | `rel.rel.Thread_Checker` | دالة |
| `ريل_ريل_ثريد_تشيكير_إيقاف` | `rel.rel.Thread_Checker.stop` | دالة |
| `ريل_ريل_ثريد_تشيكير_تشيك` | `rel.rel.Thread_Checker.check` | دالة |
| `ريل_ريل_ثريد_تشيكير_جو` | `rel.rel.Thread_Checker.go` | دالة |
| `ريل_ريل_ثريد_تشيكير_ريليس` | `rel.rel.Thread_Checker.release` | دالة |
| `ريل_ريل_جلب_ريجيسترار` | `rel.rel.get_registrar` | دالة |
| `ريل_ريل_خطأ` | `rel.rel.error` | دالة |
| `ريل_ريل_ديسباتش` | `rel.rel.dispatch` | دالة |
| `ريل_ريل_ريبورت` | `rel.rel.report` | دالة |
| `ريل_ريل_ريسوم` | `rel.rel.resume` | دالة |
| `ريل_ريل_ساف_اقرأ` | `rel.rel.safe_read` | دالة |
| `ريل_ريل_سيجنال` | `rel.rel.signal` | دالة |
| `ريل_ريل_لوب` | `rel.rel.loop` | دالة |
| `ريل_ريل_مهلة` | `rel.rel.timeout` | دالة |
| `ريل_ريل_هل_رونينج` | `rel.rel.is_running` | دالة |
| `ريل_ريل_وفيريد` | `rel.rel.override` | دالة |
| `ريل_ريل_يفينت` | `rel.rel.event` | دالة |
| `ريل_ريل_ينيت` | `rel.rel.init` | دالة |
| `ريل_ريل_ينيتياليز` | `rel.rel.initialize` | دالة |
| `ريل_ليستينير_تيمير` | `rel.listener.Timer` | دالة |
| `ريل_ليستينير_تيمير_أضف` | `rel.listener.Timer.add` | دالة |
| `ريل_ليستينير_تيمير_احذف` | `rel.listener.Timer.delete` | دالة |
| `ريل_ليستينير_تيمير_بيندينج` | `rel.listener.Timer.pending` | دالة |
| `ريل_ليستينير_تيمير_تشيك` | `rel.listener.Timer.check` | دالة |
| `ريل_ليستينير_سوكيت_IO` | `rel.listener.SocketIO` | دالة |
| `ريل_ليستينير_سوكيت_IO_أضف` | `rel.listener.SocketIO.add` | دالة |
| `ريل_ليستينير_سوكيت_IO_احذف` | `rel.listener.SocketIO.delete` | دالة |
| `ريل_ليستينير_سوكيت_IO_بيرسيستينت` | `rel.listener.SocketIO.persistent` | دالة |
| `ريل_ليستينير_سوكيت_IO_بيندينج` | `rel.listener.SocketIO.pending` | دالة |
| `ريل_ليستينير_سوكيت_IO_ديريفيرينك` | `rel.listener.SocketIO.dereference` | دالة |
| `ريل_ليستينير_سوكيت_IO_رد_نداء` | `rel.listener.SocketIO.callback` | دالة |
| `ريل_ليستينير_سيجنال` | `rel.listener.Signal` | دالة |
| `ريل_ليستينير_سيجنال_أضف` | `rel.listener.Signal.add` | دالة |
| `ريل_ليستينير_سيجنال_احذف` | `rel.listener.Signal.delete` | دالة |
| `ريل_ليستينير_سيجنال_بيندينج` | `rel.listener.Signal.pending` | دالة |
| `ريل_ليستينير_سيجنال_رد_نداء` | `rel.listener.Signal.callback` | دالة |
| `ريل_ليستينير_سيجنال_ريسيت` | `rel.listener.Signal.reset` | دالة |
| `ريل_ليستينير_يحتوي` | `rel.listener.contains` | دالة |
| `ريل_ليستينير_يفينت` | `rel.listener.Event` | دالة |
| `ريل_ليستينير_يفينت_أضف` | `rel.listener.Event.add` | دالة |
| `ريل_ليستينير_يفينت_احذف` | `rel.listener.Event.delete` | دالة |
| `ريل_ليستينير_يفينت_بيندينج` | `rel.listener.Event.pending` | دالة |
| `ريل_ليستينير_يفينت_رد_نداء` | `rel.listener.Event.callback` | دالة |
| `ريل_ليستينير_يفينت_سباون_تشيلدرين` | `rel.listener.Event.spawn_children` | دالة |
| `ريل_وتيل_اسك` | `rel.util.ask` | دالة |
| `ريل_وتيل_باسيك` | `rel.util.Basic` | دالة |
| `ريل_وتيل_باسيك_سجل` | `rel.util.Basic.log` | دالة |
| `ريل_وتيل_ترانسبير` | `rel.util.transpire` | دالة |
| `ريل_وتيل_سجل` | `rel.util.log` | دالة |
| `ريل_وتيل_ضبط_فيربوس` | `rel.util.set_verbose` | دالة |
| `ريل_وتيل_لاود_ليستين` | `rel.util.loudListen` | دالة |
| `ريل_وتيل_ليستين` | `rel.util.listen` | دالة |
| `ريل_وتيل_نوت_ليستينينج` | `rel.util.notListening` | دالة |
| `ريل_وتيل_وهين` | `rel.util.when` | دالة |
| `ريل_وتيل_يميت` | `rel.util.emit` | دالة |
| `ريل_يرورس_ابورت_برانتش` | `rel.errors.AbortBranch` | دالة |
| `ريل_EV_READ` | `rel.EV_READ` | ثابت |
| `ريل_EV_WRITE` | `rel.EV_WRITE` | ثابت |
| `ريل_EV_بيرسيست` | `rel.EV_PERSIST` | ثابت |
| `ريل_EV_سيجنال` | `rel.EV_SIGNAL` | ثابت |
| `ريل_EV_مهلة` | `rel.EV_TIMEOUT` | ثابت |
| `ريل_بوف_WMAX` | `rel.buff.WMAX` | ثابت |
| `ريل_تولس_RT_MEDIA` | `rel.tools.RT_MEDIA` | ثابت |
| `ريل_تولس_RT_USAGE` | `rel.tools.RT_USAGE` | ثابت |
| `ريل_ريجيسترار_SEL_MAX_FD` | `rel.registrar.SEL_MAX_FD` | ثابت |
| `ريل_ريجيسترار_SLEEP_SEC` | `rel.registrar.SLEEP_SEC` | ثابت |
| `ريل_ريجيسترار_SLEEP_TURBO` | `rel.registrar.SLEEP_TURBO` | ثابت |
| `ريل_ريجيسترار_ليستين_POLL` | `rel.registrar.LISTEN_POLL` | ثابت |
| `ريل_ريجيسترار_ليستين_سيليكت` | `rel.registrar.LISTEN_SELECT` | ثابت |
| `ريل_ريجيسترار_ليستين_كويوي` | `rel.registrar.LISTEN_KQUEUE` | ثابت |
| `ريل_ريل_EV_READ` | `rel.rel.EV_READ` | ثابت |
| `ريل_ريل_EV_WRITE` | `rel.rel.EV_WRITE` | ثابت |
| `ريل_ريل_EV_بيرسيست` | `rel.rel.EV_PERSIST` | ثابت |
| `ريل_ريل_EV_سيجنال` | `rel.rel.EV_SIGNAL` | ثابت |
| `ريل_ريل_EV_مهلة` | `rel.rel.EV_TIMEOUT` | ثابت |
| `ريل_ريل_SAFE_READ` | `rel.rel.SAFE_READ` | ثابت |
| `ريل_ليستينير_EV_READ` | `rel.listener.EV_READ` | ثابت |
| `ريل_ليستينير_EV_WRITE` | `rel.listener.EV_WRITE` | ثابت |
| `ريل_ليستينير_EV_بيرسيست` | `rel.listener.EV_PERSIST` | ثابت |
| `ريل_ليستينير_EV_سيجنال` | `rel.listener.EV_SIGNAL` | ثابت |
| `ريل_ليستينير_EV_مهلة` | `rel.listener.EV_TIMEOUT` | ثابت |
| `ريل_وتيل_LOUD` | `rel.util.LOUD` | ثابت |

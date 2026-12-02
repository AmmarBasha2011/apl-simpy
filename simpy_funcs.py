"""مولّد تلقائياً — مكتبة simpy لـ APL.

محاكاة الأحداث المتقطعة.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية simpy، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SIMPY_FUNCS = {
    "سيمبي_رت_ريلتيم_ينفيرونمينت": "simpy.rt.RealtimeEnvironment",
    "سيمبي_رت_ريلتيم_ينفيرونمينت_تزامن": "simpy.rt.RealtimeEnvironment.sync",
    "سيمبي_رت_ريلتيم_ينفيرونمينت_ستيب": "simpy.rt.RealtimeEnvironment.step",
    "سيمبي_ريساورسيس_أساس_أساس_ريساورك": "simpy.resources.base.BaseResource",
    "سيمبي_ريساورسيس_أساس_أساس_ريساورك_بوت": "simpy.resources.base.BaseResource.put",
    "سيمبي_ريساورسيس_أساس_أساس_ريساورك_جلب": "simpy.resources.base.BaseResource.get",
    "سيمبي_ريساورسيس_أساس_بوت": "simpy.resources.base.Put",
    "سيمبي_ريساورسيس_أساس_بوت_كانسيل": "simpy.resources.base.Put.cancel",
    "سيمبي_ريساورسيس_أساس_جلب": "simpy.resources.base.Get",
    "سيمبي_ريساورسيس_أساس_جلب_كانسيل": "simpy.resources.base.Get.cancel",
    "سيمبي_ريساورسيس_ريساورك_بريمبتيد": "simpy.resources.resource.Preempted",
    "سيمبي_ريساورسيس_ريساورك_بريمبتيف_ريساورك": "simpy.resources.resource.PreemptiveResource",
    "سيمبي_ريساورسيس_ريساورك_بريوريتي_ريساورك": "simpy.resources.resource.PriorityResource",
    "سيمبي_ريساورسيس_ريساورك_بريوريتي_ريساورك_ريكويست": "simpy.resources.resource.PriorityResource.request",
    "سيمبي_ريساورسيس_ريساورك_بريوريتي_ريساورك_ريليس": "simpy.resources.resource.PriorityResource.release",
    "سيمبي_ريساورسيس_ريساورك_بريوريتي_ريكويست": "simpy.resources.resource.PriorityRequest",
    "سيمبي_ريساورسيس_ريساورك_ريساورك": "simpy.resources.resource.Resource",
    "سيمبي_ريساورسيس_ريساورك_ريساورك_ريكويست": "simpy.resources.resource.Resource.request",
    "سيمبي_ريساورسيس_ريساورك_ريساورك_ريليس": "simpy.resources.resource.Resource.release",
    "سيمبي_ريساورسيس_ريساورك_ريكويست": "simpy.resources.resource.Request",
    "سيمبي_ريساورسيس_ريساورك_ريليس": "simpy.resources.resource.Release",
    "سيمبي_ريساورسيس_ريساورك_مرتب_كويوي": "simpy.resources.resource.SortedQueue",
    "سيمبي_ريساورسيس_ريساورك_مرتب_كويوي_ألحق": "simpy.resources.resource.SortedQueue.append",
    "سيمبي_ريساورسيس_ستور_بريوريتي_ستور": "simpy.resources.store.PriorityStore",
    "سيمبي_ريساورسيس_ستور_بريوريتي_عنصر": "simpy.resources.store.PriorityItem",
    "سيمبي_ريساورسيس_ستور_ستور": "simpy.resources.store.Store",
    "سيمبي_ريساورسيس_ستور_ستور_بوت": "simpy.resources.store.Store.put",
    "سيمبي_ريساورسيس_ستور_ستور_بوت_2": "simpy.resources.store.StorePut",
    "سيمبي_ريساورسيس_ستور_ستور_جلب": "simpy.resources.store.Store.get",
    "سيمبي_ريساورسيس_ستور_ستور_جلب_2": "simpy.resources.store.StoreGet",
    "سيمبي_ريساورسيس_ستور_صفّي_ستور": "simpy.resources.store.FilterStore",
    "سيمبي_ريساورسيس_ستور_صفّي_ستور_جلب": "simpy.resources.store.FilterStore.get",
    "سيمبي_ريساورسيس_ستور_صفّي_ستور_جلب_2": "simpy.resources.store.FilterStoreGet",
    "سيمبي_ريساورسيس_كونتينير_كونتينير": "simpy.resources.container.Container",
    "سيمبي_ريساورسيس_كونتينير_كونتينير_بوت": "simpy.resources.container.Container.put",
    "سيمبي_ريساورسيس_كونتينير_كونتينير_بوت_2": "simpy.resources.container.ContainerPut",
    "سيمبي_ريساورسيس_كونتينير_كونتينير_جلب": "simpy.resources.container.Container.get",
    "سيمبي_ريساورسيس_كونتينير_كونتينير_جلب_2": "simpy.resources.container.ContainerGet",
    "سيمبي_كور_إيقاف_سيمولاتيون": "simpy.core.StopSimulation",
    "سيمبي_كور_إيقاف_سيمولاتيون_رد_نداء": "simpy.core.StopSimulation.callback",
    "سيمبي_كور_باوند_كلاس": "simpy.core.BoundClass",
    "سيمبي_كور_باوند_كلاس_بيند_يرلي": "simpy.core.BoundClass.bind_early",
    "سيمبي_كور_يمبتي_ستشيدول": "simpy.core.EmptySchedule",
    "سيمبي_كور_ينفيرونمينت": "simpy.core.Environment",
    "سيمبي_كور_ينفيرونمينت_أي_من": "simpy.core.Environment.any_of",
    "سيمبي_كور_ينفيرونمينت_اطّلع": "simpy.core.Environment.peek",
    "سيمبي_كور_ينفيرونمينت_بروسيس": "simpy.core.Environment.process",
    "سيمبي_كور_ينفيرونمينت_ستشيدول": "simpy.core.Environment.schedule",
    "سيمبي_كور_ينفيرونمينت_ستيب": "simpy.core.Environment.step",
    "سيمبي_كور_ينفيرونمينت_شغّل": "simpy.core.Environment.run",
    "سيمبي_كور_ينفيرونمينت_كل_من": "simpy.core.Environment.all_of",
    "سيمبي_كور_ينفيرونمينت_مهلة": "simpy.core.Environment.timeout",
    "سيمبي_كور_ينفيرونمينت_يفينت": "simpy.core.Environment.event",
    "سيمبي_وتيل_بدء_ديليد": "simpy.util.start_delayed",
    "سيمبي_وتيل_سوبسكريب_عند": "simpy.util.subscribe_at",
    "سيمبي_يفينتس_أي_من": "simpy.events.AnyOf",
    "سيمبي_يفينتس_بروسيس": "simpy.events.Process",
    "سيمبي_يفينتس_بروسيس_ينتيروبت": "simpy.events.Process.interrupt",
    "سيمبي_يفينتس_شرط": "simpy.events.Condition",
    "سيمبي_يفينتس_شرط_أي_يفينتس": "simpy.events.Condition.any_events",
    "سيمبي_يفينتس_شرط_قيمة": "simpy.events.ConditionValue",
    "سيمبي_يفينتس_شرط_قيمة_توديكت": "simpy.events.ConditionValue.todict",
    "سيمبي_يفينتس_شرط_قيمة_عناصر": "simpy.events.ConditionValue.items",
    "سيمبي_يفينتس_شرط_قيمة_قيم": "simpy.events.ConditionValue.values",
    "سيمبي_يفينتس_شرط_قيمة_مفاتيح": "simpy.events.ConditionValue.keys",
    "سيمبي_يفينتس_شرط_كل_يفينتس": "simpy.events.Condition.all_events",
    "سيمبي_يفينتس_كل_من": "simpy.events.AllOf",
    "سيمبي_يفينتس_مهلة": "simpy.events.Timeout",
    "سيمبي_يفينتس_يفينت": "simpy.events.Event",
    "سيمبي_يفينتس_يفينت_تريجير": "simpy.events.Event.trigger",
    "سيمبي_يفينتس_يفينت_سوكسيد": "simpy.events.Event.succeed",
    "سيمبي_يفينتس_يفينت_فيل": "simpy.events.Event.fail",
    "سيمبي_يفينتس_ينتيروبتيون": "simpy.events.Interruption",
    "سيمبي_يفينتس_ينيتياليز": "simpy.events.Initialize",
    "سيمبي_يكسيبتيونس_سيم_بي_استثناء": "simpy.exceptions.SimPyException",
    "سيمبي_يكسيبتيونس_ينتيروبت": "simpy.exceptions.Interrupt",
}

SIMPY_CONSTS = {
    "سيمبي_ريساورسيس_أساس_TYPE_تشيكينج": "simpy.resources.base.TYPE_CHECKING",
    "سيمبي_ريساورسيس_ريساورك_TYPE_تشيكينج": "simpy.resources.resource.TYPE_CHECKING",
    "سيمبي_ريساورسيس_ستور_TYPE_تشيكينج": "simpy.resources.store.TYPE_CHECKING",
    "سيمبي_ريساورسيس_كونتينير_TYPE_تشيكينج": "simpy.resources.container.TYPE_CHECKING",
    "سيمبي_كور_TYPE_تشيكينج": "simpy.core.TYPE_CHECKING",
    "سيمبي_كور_نورمال": "simpy.core.NORMAL",
    "سيمبي_كور_ورجينت": "simpy.core.URGENT",
    "سيمبي_يفينتس_TYPE_تشيكينج": "simpy.events.TYPE_CHECKING",
    "سيمبي_يفينتس_نورمال": "simpy.events.NORMAL",
    "سيمبي_يفينتس_ورجينت": "simpy.events.URGENT",
}

IMPORT_MODULES = ['simpy', 'simpy.core', 'simpy.events', 'simpy.exceptions', 'simpy.resources.base', 'simpy.resources.container', 'simpy.resources.resource', 'simpy.resources.store', 'simpy.rt', 'simpy.util']
IMPORT_CHECK = r"(?<![\w.])(?:simpy)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SIMPY_HELP = [
    "# simpy - محاكاة الأحداث المتقطعة",
]

_SIMPY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _simpy_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SIMPY_CONSTS:
        return SIMPY_CONSTS[word]
    if word in SIMPY_FUNCS:
        return SIMPY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SIMPY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SIMPY_TOKEN.sub(_simpy_replace, text)

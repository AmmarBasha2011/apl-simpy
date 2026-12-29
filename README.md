Last updated: 2026-12-02

# مكتبة simpy للغة APL

محاكاة الأحداث المتقطعة. كلمات عربية للغة APL تلف حزمة Python الحقيقية `simpy`.

## التثبيت

```
عمار مكتبة تحميل simpy
```

أو من داخل مشروعك:

```apl
استورد simpy
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `simpy`، فلازم تكون متسطبة:

```
pip install simpy
```

## الكلمات اللي بتضيفها

**86 عنصراً عربياً** (الدوال: 76، الثوابت: 10).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `سيمبي_رت_ريلتيم_ينفيرونمينت` | `simpy.rt.RealtimeEnvironment` | دالة |
| `سيمبي_رت_ريلتيم_ينفيرونمينت_تزامن` | `simpy.rt.RealtimeEnvironment.sync` | دالة |
| `سيمبي_رت_ريلتيم_ينفيرونمينت_ستيب` | `simpy.rt.RealtimeEnvironment.step` | دالة |
| `سيمبي_ريساورسيس_أساس_أساس_ريساورك` | `simpy.resources.base.BaseResource` | دالة |
| `سيمبي_ريساورسيس_أساس_أساس_ريساورك_بوت` | `simpy.resources.base.BaseResource.put` | دالة |
| `سيمبي_ريساورسيس_أساس_أساس_ريساورك_جلب` | `simpy.resources.base.BaseResource.get` | دالة |
| `سيمبي_ريساورسيس_أساس_بوت` | `simpy.resources.base.Put` | دالة |
| `سيمبي_ريساورسيس_أساس_بوت_كانسيل` | `simpy.resources.base.Put.cancel` | دالة |
| `سيمبي_ريساورسيس_أساس_جلب` | `simpy.resources.base.Get` | دالة |
| `سيمبي_ريساورسيس_أساس_جلب_كانسيل` | `simpy.resources.base.Get.cancel` | دالة |
| `سيمبي_ريساورسيس_ريساورك_بريمبتيد` | `simpy.resources.resource.Preempted` | دالة |
| `سيمبي_ريساورسيس_ريساورك_بريمبتيف_ريساورك` | `simpy.resources.resource.PreemptiveResource` | دالة |
| `سيمبي_ريساورسيس_ريساورك_بريوريتي_ريساورك` | `simpy.resources.resource.PriorityResource` | دالة |
| `سيمبي_ريساورسيس_ريساورك_بريوريتي_ريساورك_ريكويست` | `simpy.resources.resource.PriorityResource.request` | دالة |
| `سيمبي_ريساورسيس_ريساورك_بريوريتي_ريساورك_ريليس` | `simpy.resources.resource.PriorityResource.release` | دالة |
| `سيمبي_ريساورسيس_ريساورك_بريوريتي_ريكويست` | `simpy.resources.resource.PriorityRequest` | دالة |
| `سيمبي_ريساورسيس_ريساورك_ريساورك` | `simpy.resources.resource.Resource` | دالة |
| `سيمبي_ريساورسيس_ريساورك_ريساورك_ريكويست` | `simpy.resources.resource.Resource.request` | دالة |
| `سيمبي_ريساورسيس_ريساورك_ريساورك_ريليس` | `simpy.resources.resource.Resource.release` | دالة |
| `سيمبي_ريساورسيس_ريساورك_ريكويست` | `simpy.resources.resource.Request` | دالة |
| `سيمبي_ريساورسيس_ريساورك_ريليس` | `simpy.resources.resource.Release` | دالة |
| `سيمبي_ريساورسيس_ريساورك_مرتب_كويوي` | `simpy.resources.resource.SortedQueue` | دالة |
| `سيمبي_ريساورسيس_ريساورك_مرتب_كويوي_ألحق` | `simpy.resources.resource.SortedQueue.append` | دالة |
| `سيمبي_ريساورسيس_ستور_بريوريتي_ستور` | `simpy.resources.store.PriorityStore` | دالة |
| `سيمبي_ريساورسيس_ستور_بريوريتي_عنصر` | `simpy.resources.store.PriorityItem` | دالة |
| `سيمبي_ريساورسيس_ستور_ستور` | `simpy.resources.store.Store` | دالة |
| `سيمبي_ريساورسيس_ستور_ستور_بوت` | `simpy.resources.store.Store.put` | دالة |
| `سيمبي_ريساورسيس_ستور_ستور_بوت_2` | `simpy.resources.store.StorePut` | دالة |
| `سيمبي_ريساورسيس_ستور_ستور_جلب` | `simpy.resources.store.Store.get` | دالة |
| `سيمبي_ريساورسيس_ستور_ستور_جلب_2` | `simpy.resources.store.StoreGet` | دالة |
| `سيمبي_ريساورسيس_ستور_صفّي_ستور` | `simpy.resources.store.FilterStore` | دالة |
| `سيمبي_ريساورسيس_ستور_صفّي_ستور_جلب` | `simpy.resources.store.FilterStore.get` | دالة |
| `سيمبي_ريساورسيس_ستور_صفّي_ستور_جلب_2` | `simpy.resources.store.FilterStoreGet` | دالة |
| `سيمبي_ريساورسيس_كونتينير_كونتينير` | `simpy.resources.container.Container` | دالة |
| `سيمبي_ريساورسيس_كونتينير_كونتينير_بوت` | `simpy.resources.container.Container.put` | دالة |
| `سيمبي_ريساورسيس_كونتينير_كونتينير_بوت_2` | `simpy.resources.container.ContainerPut` | دالة |
| `سيمبي_ريساورسيس_كونتينير_كونتينير_جلب` | `simpy.resources.container.Container.get` | دالة |
| `سيمبي_ريساورسيس_كونتينير_كونتينير_جلب_2` | `simpy.resources.container.ContainerGet` | دالة |
| `سيمبي_كور_إيقاف_سيمولاتيون` | `simpy.core.StopSimulation` | دالة |
| `سيمبي_كور_إيقاف_سيمولاتيون_رد_نداء` | `simpy.core.StopSimulation.callback` | دالة |
| `سيمبي_كور_باوند_كلاس` | `simpy.core.BoundClass` | دالة |
| `سيمبي_كور_باوند_كلاس_بيند_يرلي` | `simpy.core.BoundClass.bind_early` | دالة |
| `سيمبي_كور_يمبتي_ستشيدول` | `simpy.core.EmptySchedule` | دالة |
| `سيمبي_كور_ينفيرونمينت` | `simpy.core.Environment` | دالة |
| `سيمبي_كور_ينفيرونمينت_أي_من` | `simpy.core.Environment.any_of` | دالة |
| `سيمبي_كور_ينفيرونمينت_اطّلع` | `simpy.core.Environment.peek` | دالة |
| `سيمبي_كور_ينفيرونمينت_بروسيس` | `simpy.core.Environment.process` | دالة |
| `سيمبي_كور_ينفيرونمينت_ستشيدول` | `simpy.core.Environment.schedule` | دالة |
| `سيمبي_كور_ينفيرونمينت_ستيب` | `simpy.core.Environment.step` | دالة |
| `سيمبي_كور_ينفيرونمينت_شغّل` | `simpy.core.Environment.run` | دالة |
| `سيمبي_كور_ينفيرونمينت_كل_من` | `simpy.core.Environment.all_of` | دالة |
| `سيمبي_كور_ينفيرونمينت_مهلة` | `simpy.core.Environment.timeout` | دالة |
| `سيمبي_كور_ينفيرونمينت_يفينت` | `simpy.core.Environment.event` | دالة |
| `سيمبي_وتيل_بدء_ديليد` | `simpy.util.start_delayed` | دالة |
| `سيمبي_وتيل_سوبسكريب_عند` | `simpy.util.subscribe_at` | دالة |
| `سيمبي_يفينتس_أي_من` | `simpy.events.AnyOf` | دالة |
| `سيمبي_يفينتس_بروسيس` | `simpy.events.Process` | دالة |
| `سيمبي_يفينتس_بروسيس_ينتيروبت` | `simpy.events.Process.interrupt` | دالة |
| `سيمبي_يفينتس_شرط` | `simpy.events.Condition` | دالة |
| `سيمبي_يفينتس_شرط_أي_يفينتس` | `simpy.events.Condition.any_events` | دالة |
| `سيمبي_يفينتس_شرط_قيمة` | `simpy.events.ConditionValue` | دالة |
| `سيمبي_يفينتس_شرط_قيمة_توديكت` | `simpy.events.ConditionValue.todict` | دالة |
| `سيمبي_يفينتس_شرط_قيمة_عناصر` | `simpy.events.ConditionValue.items` | دالة |
| `سيمبي_يفينتس_شرط_قيمة_قيم` | `simpy.events.ConditionValue.values` | دالة |
| `سيمبي_يفينتس_شرط_قيمة_مفاتيح` | `simpy.events.ConditionValue.keys` | دالة |
| `سيمبي_يفينتس_شرط_كل_يفينتس` | `simpy.events.Condition.all_events` | دالة |
| `سيمبي_يفينتس_كل_من` | `simpy.events.AllOf` | دالة |
| `سيمبي_يفينتس_مهلة` | `simpy.events.Timeout` | دالة |
| `سيمبي_يفينتس_يفينت` | `simpy.events.Event` | دالة |
| `سيمبي_يفينتس_يفينت_تريجير` | `simpy.events.Event.trigger` | دالة |
| `سيمبي_يفينتس_يفينت_سوكسيد` | `simpy.events.Event.succeed` | دالة |
| `سيمبي_يفينتس_يفينت_فيل` | `simpy.events.Event.fail` | دالة |
| `سيمبي_يفينتس_ينتيروبتيون` | `simpy.events.Interruption` | دالة |
| `سيمبي_يفينتس_ينيتياليز` | `simpy.events.Initialize` | دالة |
| `سيمبي_يكسيبتيونس_سيم_بي_استثناء` | `simpy.exceptions.SimPyException` | دالة |
| `سيمبي_يكسيبتيونس_ينتيروبت` | `simpy.exceptions.Interrupt` | دالة |
| `سيمبي_ريساورسيس_أساس_TYPE_تشيكينج` | `simpy.resources.base.TYPE_CHECKING` | ثابت |
| `سيمبي_ريساورسيس_ريساورك_TYPE_تشيكينج` | `simpy.resources.resource.TYPE_CHECKING` | ثابت |
| `سيمبي_ريساورسيس_ستور_TYPE_تشيكينج` | `simpy.resources.store.TYPE_CHECKING` | ثابت |
| `سيمبي_ريساورسيس_كونتينير_TYPE_تشيكينج` | `simpy.resources.container.TYPE_CHECKING` | ثابت |
| `سيمبي_كور_TYPE_تشيكينج` | `simpy.core.TYPE_CHECKING` | ثابت |
| `سيمبي_كور_نورمال` | `simpy.core.NORMAL` | ثابت |
| `سيمبي_كور_ورجينت` | `simpy.core.URGENT` | ثابت |
| `سيمبي_يفينتس_TYPE_تشيكينج` | `simpy.events.TYPE_CHECKING` | ثابت |
| `سيمبي_يفينتس_نورمال` | `simpy.events.NORMAL` | ثابت |
| `سيمبي_يفينتس_ورجينت` | `simpy.events.URGENT` | ثابت |

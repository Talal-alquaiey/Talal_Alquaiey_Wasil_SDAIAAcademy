# واصل | Wasil

مساعد نقل ثنائي اللغة لركّاب هيئة «درب» الافتراضية. يجيب عن أسئلة الأجرة والسياسات بمراجع، ويتحقق من حالة الرحلة، ويسجّل الشكاوى. عند غياب الدليل الكافي، يمتنع عن الإجابة ويوجّه الراكب إلى موظف.

**المتدرب** — طلال القويعي  
**البرنامج** — بناء أنظمة وكلاء الذكاء الاصطناعي، أكاديمية سدايا

Bilingual transit assistant for the fictional Darb Transit Authority. Wasil answers fare and policy questions with citations, checks trip status, and records complaints.

**Participant** — Talal A. Alquaiey  
**Program** — Building AI Agent Systems, SDAIA Academy

[![افتح الدفتر المنفّذ في Google Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Talal-alquaiey/Talal_Alquaiey_Wasil_SDAIAAcademy/blob/main/Talal_Alquaiey_Wasil_SDAIAAcademy.ipynb)

[عرض الدفتر ومخرجاته على GitHub](./Talal_Alquaiey_Wasil_SDAIAAcademy.ipynb) · [إصدارات المشروع](https://github.com/Talal-alquaiey/Talal_Alquaiey_Wasil_SDAIAAcademy/releases)

[العربية](#arabic) · [English](#english) · [Repository structure](#repository-structure)

## Repository structure

بنية المستودع المشتركة للنسختين. The Arabic and English sections refer to the same project files.

```text
Talal_Alquaiey_Wasil_SDAIAAcademy/
├── README.md
├── Talal_Alquaiey_Wasil_SDAIAAcademy.ipynb
├── student_service.py
├── wasil.py
├── darb.py
├── llm.py
├── project.json
├── requirements.txt
├── pyproject.toml
├── uv.lock
├── verify_service.py
├── evaluate.py
├── cases.json
├── runs.jsonl
├── data/
│   ├── eval/
│   ├── policies/
│   ├── questions/
│   ├── reference/
│   ├── safety/
│   ├── messages.jsonl
│   ├── network.json
│   └── policies_index.json
└── evidence/
    ├── activity_A.json
    ├── activity_B.json
    ├── activity_C.json
    └── replay_checks.json
```

The notebook contains the executed labs. The `data/` directory supplies the simulator and evaluation cases, and `evidence/` contains the recorded checks.

يضم الدفتر مخرجات المختبرات، ويحتوي `data/` على بيانات المحاكاة والتقييم، و`evidence/` على نتائج الفحوص المحفوظة. [البيانات](./data/) · [الأدلة](./evidence/)

<a name="arabic"></a>

## العربية

### نظرة على المشروع

يجمع واصل ثلاثة مسارات في خدمة واحدة. يستخرج حقول الشكوى والتواريخ النسبية، ويستخدم أدوات حالة الرحلة وتسجيل التذاكر، ويسترجع فقرات السياسات للإجابة عن الأسئلة بالعربية والإنجليزية. بُني خلال أربعة أيام في دفتر Colab واحد يحفظ إعدادات كل مرحلة، ويصدّر خدمة FastAPI وأدلة تقييمها في `Wasil_Day4.zip`.

### أبرز النتائج

#### التقييم النهائي على 42 حالة

تتكون المجموعة من 40 حالة من المقرر وحالتين أضافهما الفريق. استُخدمت الحالات نفسها في التشغيلين، مع تغيير عتبة الامتناع فقط. [حالات التقييم](./cases.json) · [سجل التشغيلين](./runs.jsonl)

| القياس | الإعداد المعتمد · عتبة 6 | تجربة المقارنة · عتبة 8 |
|---|---:|---:|
| الحالات الناجحة | **36/42 (85.7%)** | **36/42 (85.7%)** |
| استدعاءات المحاكي | 71 | 69 |
| رموز الإدخال | 34,386 | 33,869 |
| رموز الإخراج | 2,861 | 2,837 |
| تكلفة 1,000 طلب بالسعر التعليمي المنخفض | 0.1091 دولار | 0.1077 دولار |
| تكلفة 1,000 طلب بالسعر التعليمي المرتفع | 3.4779 دولار | 3.4324 دولار |

حُسبت التكلفة من رموز كل تشغيل باستخدام مرمّز `Qwen/Qwen3-0.6B`، ثم قُسمت على عدد الطلبات وضُربت في 1,000. الأسعار الافتراضية لكل مليون رمز إدخال وإخراج هي 0.10 و0.40 دولار في المثال المنخفض، و3 و15 دولارًا في المثال المرتفع.

| الفئة في كل تشغيل | العربية | الإنجليزية | الإجمالي |
|---|---:|---:|---:|
| استخراج الحقول | 8/9 | 7/7 | 15/16 |
| استخدام الأدوات | — | 10/10 | 10/10 |
| الإجابة من السياسة أو الامتناع | 6/7 | 5/9 | 11/16 |
| الإجمالي | 14/16 | 22/26 | **36/42** |

شُغّلت حالات الأدوات العشر بالإنجليزية. في `GC-16`، فسر واصل تاريخ «الجمعة» بالنسبة إلى تاريخ الاستلام، وتحقق من تأخّر المترو 12 دقيقة، ثم فتح تذكرة. في `GC-31`، وجد الفقرة `P03.2` لكنه أعاد مهلة إيداع المبلغ، خمسة أيام عمل، مع أن السؤال عن مهلة تقديم المطالبة، وهي 14 يومًا. [تفاصيل الحالات](./runs.jsonl)

#### اختيار عتبة الامتناع

| مجموعة اليوم الثالث | العتبة | امتناع صحيح بين الأسئلة بلا جواب | امتناع خاطئ بين الأسئلة القابلة للإجابة |
|---|---:|---:|---:|
| المعايرة | 6 | 13/15 | 1/15 |
| المعايرة | 8 | 14/15 | 3/15 |
| الاختبار المنفصل | 6 | 11/15 | 1/15 |

اعتمد الفريق العتبة **6** لأن العتبة 8 زادت الامتناع الخاطئ في المعايرة من حالة إلى ثلاث حالات. وفّرت العتبة 8 استدعاءين في التقييم النهائي مع بقاء النتيجة 36/42. في `GC-30`، أجاب واصل عند 6 بفقرة عن مدة الرحلة، وامتنع عند 8. ظلت الحالة متعثرة لأن سياسة استرداد الأجرة كانت متاحة في `P03.1`. نتائج المعايرة والاختبار المنفصل في `D3.4`، والسجل النهائي في `D4.4`. [الدفتر المنفّذ](./Talal_Alquaiey_Wasil_SDAIAAcademy.ipynb) · [إعدادات الفريق](./project.json)

#### المقيّم والأمان والتحقق من الخدمة

| الاختبار | النتيجة |
|---|---|
| اتفاق المقيّم مع الأحكام البشرية، الفقرة أولًا | 30/30 · كابا 1.00 |
| اتفاق المقيّم عند تقديم الإجابة أولًا | 12/30 · كابا 0.00 |
| فحوص الأمان | 12 حجبًا، 13 إخفاءً، و5 حالات مرّت من أصل 30 |
| الإنذارات الخاطئة والحالات الفائتة | إنذار خاطئ واحد من 6 حالات سليمة (`RK-25`) · 0 حالات فائتة من 24 |
| فحوص التسجيل وإعادة التشغيل | 4/4، وتشمل جاهزية الخدمة ورفض الرسالة الفارغة |

أخفت قواعد الأمان جزءًا من النص في `RK-25` لأن نمط النص شابه رقم هوية. وفي اختبار مستقل، امتنع واصل عن طلب كتابة قصيدة عن الصحراء. نُفّذ الدفتر الموحّد في Colab ووصل إلى تصدير الحزمة. اجتاز اختبار الخدمة المستقل فحص `GET /health` وطلبات عربية وإنجليزية إلى `POST /ask` والتحقق من رمز `422` للمدخلات غير الصالحة. [دليل المقيّم](./evidence/activity_B.json) · [دليل الأمان](./evidence/activity_C.json) · [فحوص إعادة التشغيل](./evidence/replay_checks.json)

### مسار التنفيذ وسجل التقدم

| اليوم | ما طُبّق | ما تحقّق منه الفريق |
|---|---|---|
| 1 · التعليمات والتكلفة | قورنت الرموز وصيغ استدعاء الأدوات، واعتمد التعريف ونسخة التعليمات الثالثة. | اجتازت التعليمات اختباري الإفصاح والنطاق، وجُرّبت إعادة المحاولة والانتقال إلى البديل. |
| 2 · الاستخراج والأدوات | فُحصت الحقول بمخطط بيانات، وأُعيدت محاولة إصلاح المخرجات ضمن حد محدد، واختُبرت أداتا الرحلة والتذكرة. | اجتازت 40/50 رسالة المخطط من المحاولة الأولى و49/50 بعد السماح بإصلاح واحد. عند حد الخطوات 4 اكتملت حالة `MSG-001` بثلاثة استدعاءات وفُتحت التذكرة. |
| 3 · البحث والاستشهاد | قورنت طرق تقسيم السياسات والبحث، وفُحصت صلاحية الاستشهادات، ثم عُيّرت عتبة الامتناع. | استرجع البحث الهجين المرجع ضمن أول أربع نتائج في 29/30 حالة. رُفض الاستشهاد المختلق `P99.9` والمرجع المستبدل `P31.2`. |
| 4 · التقييم والتسليم | أُضيفت شكوى الحافلة `B27` في `GC-41` وسؤال تأجير عربات الأطفال في `GC-42`. قورنت عتبتا 6 و8 وترتيبا المقيّم. | شُغّلت اختبارات الخدمة والأمان، وحُفظت نتائج التشغيلين والأدلة في الحزمة النهائية. |

تتحقق واجهة الخدمة من النص والتاريخ أولًا. إذا كان الطلب متعلقًا بسياسة، يسترجع واصل المقاطع ويتحقق من كفاية الدليل وصلاحية الاستشهاد. إذا كان الطلب شكوى، يستدعي `get_trip_status` برمز المسار وتاريخ الرحلة، ويمكنه استدعاء `create_ticket` لتسجيل الشكوى. يظهر أثر الاستدعاءات في `tool_calls`. يتولى الموظف قرار الاسترداد. [تنفيذ الخدمة](./student_service.py) · [منطق الأدوات](./wasil.py)

### التشغيل السريع

#### 1. تثبيت الخدمة وتشغيلها

استخدم Python بإصدار 3.11 أو 3.12 أو 3.13. شغّل الأوامر من جذر المستودع أو من المجلد الناتج عن فك ضغط `Wasil_Day4.zip`.

```bash
python -m venv .venv
```

فعّل البيئة في Windows PowerShell بالأمر `.\.venv\Scripts\Activate.ps1`، أو في macOS وLinux بالأمر `source .venv/bin/activate`.

```bash
python -m pip install -r requirements.txt
python -m pytest -q verify_service.py
python student_service.py
```

افتح [واجهة تجربة الخدمة](http://127.0.0.1:8000/docs). يعرض `GET /health` حالة الخدمة ووضع المحاكاة واسم الفريق. اختر `POST /ask` ثم **Try it out** وأرسل طلبًا مثل:

```json
{"text": "كم أجرة الرحلة داخل منطقة واحدة؟", "received": "2026-11-15"}
```

| مثال | النتيجة المتوقعة |
|---|---|
| كم أجرة الرحلة داخل منطقة واحدة؟ | 4 ريالات داخل منطقة واحدة و6 ريالات عبر منطقتين أو أكثر، مع المرجع `P01.1`. |
| How much is a single fare across two zones? | SAR 6 across two or more zones، مع المرجع `P01.1`. |
| هل توفر درب عربات أطفال للإيجار في محطات المترو؟ | `abstained: true` مع خيار التواصل مع موظف. |

عند إرسال «أبي أشتكي من تأخر الحافلة»، يسأل واصل عن رقم الخط وتاريخ الرحلة قبل استدعاء الأدوات. يعيد `kind: clarification` ويحدد الحقول الناقصة في `missing_fields`.

حقل `received` اختياري، وقيمته الافتراضية `2026-11-15`. يعيد الخادم الرمز `422` إذا كان النص فارغًا أو تجاوز 2,000 حرف أو كان التاريخ غير صالح.

#### 2. إعادة تشغيل الدفتر في Colab

افتح الدفتر من زر Colab أعلى الصفحة، واحفظ نسخة في Drive، ثم اختر **Run all** من جلسة CPU جديدة. تحتاج أول خلية إلى الإنترنت لجلب نسخة المقرر وتثبيت التبعيات. تنتقل إعدادات الأيام ونتائج الأنشطة داخل الجلسة، وتصدّر آخر خلية `Wasil_Day4.zip` دون رفع ملفات بين الأيام. تجد الحزمة في لوحة **Files** داخل `wasil-ae203-ba00f32a/labs/` إذا لم يبدأ التنزيل. يحتفظ [الدفتر المنشور](./Talal_Alquaiey_Wasil_SDAIAAcademy.ipynb) بمخرجات التشغيل المكتمل.

#### 3. إعادة قياس النتائج

```bash
python evaluate.py
```

يُعيد الأمر تقييم الحالات بالعتبتين ويكتب سجلًا جديدًا في `runs.jsonl`. شغّله في نسخة مستقلة إذا أردت الاحتفاظ بسجل التسليم للمقارنة.

### البيانات والإعدادات

السياسات والرحلات والشكاوى أمثلة اصطناعية لهيئة «درب» الافتراضية. يعمل المشروع بمحاكي المقرر `scripted-stand-in` دون مفتاح مزوّد. يضم [ملف الإعدادات](./project.json) تعريف المساعد، وإصدار التعليمات **3**، وحدّ خطوات الأدوات **4**، وعتبة الامتناع المعتمدة **6**، وعتبة المقارنة **8**.

### تفسير النتائج والحدود

- الحالات مصممة لبيانات «درب» الاصطناعية. يتطلب تقييم خدمة نقل فعلية اختبارًا على سياسات ورحلات تمثل الجهة التي ستستخدمها.
- قد يختار المساعد جملة خاطئة من فقرة صحيحة، كما حدث في `GC-31`. وقد تُخفي قواعد الأمان معلومة سليمة عند تشابه شكلها مع بيانات شخصية.
- التذاكر والإحالات محفوظة في ذاكرة الجلسة. تقديرات التكلفة تعليمية وقد تختلف إذا تعذّر تحميل المرمّز وانتقل العدّ إلى الوضع التقريبي.

### المراجع

أُنجز واصل ضمن برنامج **بناء أنظمة وكلاء الذكاء الاصطناعي** بالاستناد إلى المراجعة `ba00f32` من مقرر `AE-203`. استُخدمت مختبرات المقرر وبياناته، وطبّق الفريق تعريف المساعد وسقف الخطوات وعتبة الامتناع، وأضاف حالتي التقييم وقارن نتائج التشغيلين. [أكاديمية سدايا](https://github.com/SDAIAAcademy) · [المراجعة المرجعية للمقرر](https://github.com/SDAIAAcademy/ae-203/tree/ba00f32aa651c0ed76e0c929ca916b63806a404f) · [دليل الدفتر الواحد](https://github.com/almiyead-rgb/wasil-ae203-student-labs/blob/main/ONE_NOTEBOOK.md)

## English

### Project overview

Wasil combines three workflows in one FastAPI service. It extracts structured complaint fields and resolves relative dates, checks trip status and logs complaints through tools, and retrieves policy passages to answer questions in Arabic and English. The four-day Colab notebook carries settings and evaluation evidence between labs and exports the service and its evidence as `Wasil_Day4.zip`.

### Results

Both final runs used the same 42 cases: 40 provided by the course and two added by the team. Only the abstention threshold changed. [Evaluation cases](./cases.json) · [Run logs](./runs.jsonl)

| Metric | Selected threshold 6 | Comparison threshold 8 |
|---|---:|---:|
| Cases passed | **36/42 (85.7%)** | **36/42 (85.7%)** |
| Simulator calls | 71 | 69 |
| Input tokens | 34,386 | 33,869 |
| Output tokens | 2,861 | 2,837 |
| Estimated cost per 1,000 requests, low rate | USD 0.1091 | USD 0.1077 |
| Estimated cost per 1,000 requests, high rate | USD 3.4779 | USD 3.4324 |

At both thresholds, field extraction passed **15/16**, tool use **10/10**, and grounded answers or appropriate abstention **11/16**. The language totals were **14/16** in Arabic and **22/26** in English. All ten tool-use cases were in English. Costs use the `Qwen/Qwen3-0.6B` tokenizer and illustrative input/output rates of USD 0.10/0.40 or USD 3/15 per million tokens.

| Day 3 split | Threshold | Correct abstention on unanswerable cases | False abstention on answerable cases |
|---|---:|---:|---:|
| Calibration | 6 | 13/15 | 1/15 |
| Calibration | 8 | 14/15 | 3/15 |
| Held-out test | 6 | 11/15 | 1/15 |

The team selected threshold 6 because it produced fewer false abstentions on the calibration split. Threshold 8 saved two calls in the final evaluation with the same total score. In `GC-30`, threshold 6 returned a passage about trip duration, while threshold 8 abstained. Both outcomes failed the case because policy `P03.1` contained relevant fare-refund information. In `GC-31`, Wasil cited `P03.2` but returned the five-business-day processing time in response to a question about the 14-day claim deadline. [Notebook output](./Talal_Alquaiey_Wasil_SDAIAAcademy.ipynb) · [Project settings](./project.json)

| Additional check | Result |
|---|---|
| Grader agreement with human judgments, passage first | 30/30 · Cohen's kappa 1.00 |
| Grader agreement with answers first | 12/30 · Cohen's kappa 0.00 |
| Safety checks | 12 blocked, 13 redacted and 5 passed across 30 cases |
| False alarms and misses | 1/6 benign cases flagged (`RK-25`) · 0/24 cases requiring action missed |
| Service replay checks | 4/4 passed |

Wasil abstained when asked to write a poem about the desert. The executed Colab notebook reached the final export, and the standalone API tests checked `GET /health`, Arabic and English requests to `POST /ask`, and HTTP `422` responses for invalid inputs. [Grader evidence](./evidence/activity_B.json) · [Safety evidence](./evidence/activity_C.json) · [Replay checks](./evidence/replay_checks.json)

### Development workflow

| Day | Implementation and evidence |
|---|---|
| 1 · Instructions and cost | Compared token counts and tool-call formats. Selected prompt version 3 after disclosure and scope checks. |
| 2 · Extraction and tools | Schema validation passed on 40/50 messages on the first attempt and 49/50 with one repair. Under the four-step limit, `MSG-001` opened a ticket in three calls. |
| 3 · Retrieval and citations | Hybrid search found the reference in the first four results for 29/30 cases. Citation checks rejected fabricated `P99.9` and superseded `P31.2`. |
| 4 · Evaluation and export | Added a `B27` bus complaint (`GC-41`) and a stroller rental question (`GC-42`). Compared thresholds and grader orderings, then exported the tested service. |

The service validates the message and date first. Policy questions go through retrieval and citation checks. For complaints, `get_trip_status` checks the route and service date, and `create_ticket` records the complaint when appropriate. The response includes tool calls in `tool_calls`. Staff decide on refunds. [Service code](./student_service.py) · [Tool logic](./wasil.py)

### Quick start

Use Python 3.11–3.13. Run these commands from the repository root or the directory extracted from `Wasil_Day4.zip`.

```bash
python -m venv .venv
```

Activate the environment with `.\.venv\Scripts\Activate.ps1` in Windows PowerShell or `source .venv/bin/activate` on macOS or Linux.

```bash
python -m pip install -r requirements.txt
python -m pytest -q verify_service.py
python student_service.py
```

Open the [interactive API documentation](http://127.0.0.1:8000/docs). `GET /health` shows service status, simulator mode and the team name. In `POST /ask`, select **Try it out** and send:

```json
{"text": "How much is a single fare across two zones?", "received": "2026-11-15"}
```

The response cites `P01.1` and gives a fare of SAR 6 across two or more zones. The Arabic question «هل توفر درب عربات أطفال للإيجار في محطات المترو؟» returns `abstained: true` with an option to contact a staff member. For “I want to complain about my delayed bus,” Wasil asks for the route and travel date before calling any tools. The response returns `kind: clarification` and lists the missing fields in `missing_fields`.

The optional `received` date defaults to `2026-11-15`. Invalid dates, empty text and text over 2,000 characters return HTTP `422`.

To rerun the notebook, open it with the Colab button, save a Drive copy, and select **Run all** in a fresh CPU session. Setup needs internet access to fetch the course revision and dependencies. The last cell exports `Wasil_Day4.zip` without any uploads between days. If the download does not start, open **Files** and look under `wasil-ae203-ba00f32a/labs/`.

Run `python evaluate.py` to repeat both evaluation runs. This rewrites `runs.jsonl`, so use a separate copy if you need to keep the submitted log.

### Data, settings and limitations

Darb is a fictional authority. Policies, trips and complaints are synthetic. The `scripted-stand-in` simulator runs without a provider key. The [team settings](./project.json) specify prompt version **3**, tool step limit **4**, selected abstention threshold **6** and comparison threshold **8**. Retrieval can surface a valid passage with the wrong sentence, and pattern-based safety checks can redact benign text. Tickets and referrals live in session memory. Token estimates can differ when the tokenizer falls back to approximate counting.

### References

Wasil was completed for the SDAIA Academy **Building AI Agent Systems** program using the course's `AE-203` revision `ba00f32`. The team customized the assistant introduction, step limit and abstention threshold, added two evaluation cases and compared the final runs. [SDAIA Academy](https://github.com/SDAIAAcademy) · [Pinned course revision](https://github.com/SDAIAAcademy/ae-203/tree/ba00f32aa651c0ed76e0c929ca916b63806a404f) · [Single-notebook guide](https://github.com/almiyead-rgb/wasil-ae203-student-labs/blob/main/ONE_NOTEBOOK.md)

import subprocess
import shutil
import json

INPUT_HTML = "Programming_Language_II_MCQ_Output_Complete.html"
OUTPUT_JS = "prog_223_questions.js"

if shutil.which("node") is None:
    raise RuntimeError("يرجى التأكد من تثبيت Node.js لأن الملف يستخدم JavaScript template literals في أسئلة الكود.")

node_script = r"""
const fs = require('fs');
const html = fs.readFileSync(process.argv[1], 'utf8');

function grab(name) {
  const m = html.match(new RegExp('const\\s+' + name + '\\s*=\\s*(\\[[\\s\\S]*?\\]);'));
  if (!m) throw new Error('Missing array: ' + name);
  return eval('(' + m[1] + ')');
}

const mcq = grab('mcq');
const mcqAr = grab('mcqAr');
const mcqExp = grab('mcqExp');
const tfData = grab('tfData');
const outputs = grab('outputs');

function explainWrongOption(optText, correctText, section) {
  const o = String(optText).trim();
  const c = String(correctText).trim();
  const lo = o.toLowerCase();

  if (lo.includes('smalltalk')) return `خاطئ؛ لأن Smalltalk هي أول لغة برمجة كائنية التوجه بالكامل (Truly OOP).`;
  if (lo.includes('blueprint') || lo.includes('template')) return `خاطئ؛ هذا يصف الفئة (Class) التي تُعد القالب/المخطط الذي تُنشأ منه الكائنات.`;
  if (lo.includes('instance')) return `خاطئ؛ هذا يصف الكائن (Object) الذي يُعد نسخة فعلية (Instance) من الفئة وقت التشغيل.`;
  if (lo.includes('code reusability') || lo.includes('reusab')) return `خاطئ؛ إعادة استخدام الكود (Code Reusability) هي الميزة الأساسية للوراثة (Inheritance).`;
  if (lo.includes('data hiding') || lo.includes('hiding internal')) return `خاطئ؛ إخفاء التفاصيل الداخلية يرتبط بالتجريد (Abstraction) أو التغليف (Encapsulation).`;
  if (lo.includes('wrapping data') || lo.includes('single unit')) return `خاطئ؛ دمج البيانات والدوال في وحدة واحدة هو تعريف التغليف (Encapsulation).`;
  if (lo.includes('many forms') || lo.includes('different ways')) return `خاطئ؛ أداء المهمة الواحدة بطرق مختلفة هو تعريف تعدد الأشكال (Polymorphism).`;
  if (lo.includes('default constructor')) return `خاطئ؛ المُنشئ الافتراضي (Default Constructor) لا يستقبل أي معاملات.`;
  if (lo.includes('parameterized')) return `خاطئ؛ المُنشئ ذو المعاملات (Parameterized Constructor) هو الذي يستقبل قيمًا لتهيئة الكائن.`;
  if (lo.includes('copy constructor')) return `خاطئ؛ مُنشئ النسخ (Copy Constructor) يهيئ كائنًا جديدًا باستخدام كائن آخر من نفس الفئة.`;
  if (lo.includes('destructor') || o.startsWith('~')) return `خاطئ؛ الهادم (Destructor) يُستدعى عند انتهاء عمر الكائن لتدميره ولا يأخذ معاملات ولا يمكن تحميله زائدًا.`;
  if (lo.includes('public')) return `خاطئ؛ المحدد public يسمح بالوصول من أي مكان مسموح به خارج الكلاس وداخله.`;
  if (lo.includes('protected')) return `خاطئ؛ المحدد protected يسمح بالوصول داخل الكلاس نفسه والكلاسات المشتقة منه فقط، ويمنع الوصول الخارجي المباشر.`;
  if (lo.includes('private')) return `خاطئ؛ المحدد private يمنع الوصول المباشر من خارج الكلاس أو من الكلاس المشتق (ويمكن الوصول إليه عبر دوال عامة أو friend).`;
  if (lo.includes('scope resolution') || o === '::') return `خاطئ؛ معامل تحديد النطاق (::) يُستخدم لتعريف الدوال خارج الكلاس أو حل التباس الأسماء في الوراثة المتعددة، ولا يمكن تحميله زائدًا.`;
  if (lo.includes('dot operator') || o === '.') return `خاطئ؛ معامل النقطة (.) يُستخدم للوصول لأعضاء الكائن العادي ولا يمكن تحميله زائدًا.`;
  if (lo.includes('arrow') || o === '->') return `خاطئ؛ معامل السهم (->) يُستخدم للوصول للأعضاء عبر مؤشر لكائن (Pointer).`;
  if (lo.includes('static binding') || lo.includes('early binding') || lo.includes('compile-time')) return `خاطئ؛ الربط المبكر/الساكن (Compile-time) يرتبط بـ Function/Operator Overloading.`;
  if (lo.includes('dynamic binding') || lo.includes('late binding') || lo.includes('runtime')) return `خاطئ؛ الربط المتأخر/الديناميكي (Runtime) يرتبط بـ Function Overriding والدوال الافتراضية (virtual).`;
  if (lo.includes('overloading')) return `خاطئ؛ التحميل الزائد (Overloading) يعني دوال بنفس الاسم مع اختلاف عدد أو نوع أو ترتيب المعاملات وقت الترجمة.`;
  if (lo.includes('overriding')) return `خاطئ؛ التجاوز (Overriding) يعني إعادة تعريف نفس الدالة بنفس التوقيع داخل الفئة المشتقة.`;
  if (lo.includes('abstract class')) return `خاطئ؛ الفئة المجردة (Abstract Class) تحتوي على دالة افتراضية خالصة (= 0) على الأقل ولا يمكن إنشاء كائن مباشر منها.`;
  if (lo.includes('pure virtual') || o.includes('= 0')) return `خاطئ؛ الدالة الافتراضية الخالصة تُكتب بـ virtual ... = 0 في الفئة الأساسية لإجبار المشتقات على تنفيذها.`;
  if (lo.includes('virtual')) return `خاطئ؛ الكلمة virtual تُفعّل تعدد الأشكال وقت التشغيل (Dynamic Binding) عبر مؤشر الفئة الأساسية.`;
  if (lo.includes('compilation error')) return `خاطئ؛ هذا الكود سليم نحويًا في C++ ولا ينتج عنه خطأ ترجمة.`;
  if (lo.includes('runtime error')) return `خاطئ؛ هذه ليست مشكلة وقت تشغيل (Runtime Error).`;
  if (lo.includes('single')) return `خاطئ؛ الوراثة المفردة (Single) تعني وراثة فئة من فئة أساسية واحدة فقط.`;
  if (lo.includes('multilevel')) return `خاطئ؛ الوراثة متعددة المستويات (Multilevel) تعني سلسلة خطية مثل A -> B -> C.`;
  if (lo.includes('multiple')) return `خاطئ؛ الوراثة المتعددة (Multiple) تعني وراثة فئة واحدة من فئتين أساسيتين أو أكثر.`;
  if (lo.includes('hierarchical')) return `خاطئ؛ الوراثة الهرمية (Hierarchical) تعني اشتقاق عدة فئات من فئة أساسية واحدة.`;
  if (lo.includes('hybrid')) return `خاطئ؛ الوراثة الهجينة (Hybrid) هي دمج نوعين أو أكثر من أنماط الوراثة.`;
  if (lo.includes('getter') || lo.includes('accessor')) return `خاطئ؛ دالة الاسترجاع (Getter/Accessor) تقرأ قيمة المتغير الخاص فقط دون تعديله ويفضل وسمها بـ const.`;
  if (lo.includes('setter') || lo.includes('mutator')) return `خاطئ؛ دالة الإسناد (Setter/Mutator) وظيفتها تعديل/تخزين قيمة داخل المتغير الخاص.`;

  return `خاطئ؛ لأن «${o}» لا يطابق القاعدة العلمية الصحيحة في (${section}) مقارنةً بـ «${c}».`;
}

function getChapterRef(sec) {
  const s = String(sec);
  if (/L1|L2|L3/i.test(s)) return 'oop1.pdf • Chapter 1';
  if (/L4/i.test(s)) return 'oop1.pdf • Chapter 2';
  if (/L5|L6/i.test(s)) return 'oop1.pdf • Chapter 3';
  if (/L7|L8/i.test(s)) return 'oop1.pdf • Chapter 4';
  if (/L9/i.test(s)) return 'oop1.pdf • Chapter 5';
  return 'oop1.pdf • C++ OOP Reference';
}

function extractKeyword(qText, correctText, sec) {
  const terms = String(qText).match(/\b(OOP|class|object|inheritance|polymorphism|abstraction|encapsulation|constructor|destructor|copy constructor|virtual|pure virtual|abstract|overloading|overriding|public|private|protected|static|friend|scope resolution|setter|getter|const|multiple|multilevel|hierarchical|hybrid|single|late binding|early binding|::|~)\b/ig);
  const kwList = terms ? [...new Set(terms.map(t => t.trim()))].slice(0, 3).join(' • ') : sec;
  return `مفتاح الحل: عند رؤية (${kwList}) ركّز على «${correctText}».`;
}

const formatted = [];
const letters = ['A', 'B', 'C', 'D'];

mcq.forEach((q, i) => {
  const sec = q[0];
  const question = q[1];
  const ar = mcqAr[i] || question;
  const options = q[2];
  const correct = q[3];
  const exp = mcqExp[i] || '';
  const ref = getChapterRef(sec);
  const correctText = options[correct];

  const wrongParts = options.map((opt, idx) => {
    if (idx === correct) return null;
    return `${letters[idx]} (${opt}): ${explainWrongOption(opt, correctText, sec)}`;
  }).filter(Boolean).join(' | ');

  formatted.push({
    id: `prog_mcq_${i + 1}`,
    type: 'mcq',
    section: sec,
    question: question,
    ar: ar,
    options: options,
    correct: correct,
    idea: `يختبر هذا السؤال مفهوماً أساسياً في (${sec}) وفق المرجع (${ref}): الإجابة الصحيحة هي «${correctText}».`,
    why: `الاختيار ${letters[correct]} (${correctText}) صحيح لأن: ${exp} أما باقي الاختيارات: ${wrongParts}`,
    kw: extractKeyword(question, correctText, sec)
  });
});

tfData.forEach((q, i) => {
  const sec = q[0];
  const question = q[1];
  const ar = q[2];
  const correct = q[3];
  const exp = q[4] || '';
  const ref = getChapterRef(sec);
  const options = ['True', 'False'];
  const correctText = options[correct];
  const wrongIdx = correct === 0 ? 1 : 0;

  formatted.push({
    id: `prog_tf_${i + 1}`,
    type: 'tf',
    section: sec,
    question: question,
    ar: ar,
    options: options,
    correct: correct,
    idea: `سؤال صواب/خطأ في (${sec}) بناءً على المرجع (${ref}).`,
    why: `الاختيار ${letters[correct]} (${correctText}) هو الصحيح لأن: ${exp} | أما الاختيار ${letters[wrongIdx]} (${options[wrongIdx]}): خاطئ لأنه يعاكس القاعدة الصحيحة في لغة C++.`,
    kw: extractKeyword(question, correctText, sec)
  });
});

outputs.forEach((q, i) => {
  const sec = q.section;
  const ref = getChapterRef(sec);
  const correctText = q.options[q.correct];

  formatted.push({
    id: `prog_out_${i + 1}`,
    type: 'output',
    section: sec,
    question: q.q,
    ar: q.ar,
    code: q.code,
    options: q.options,
    correct: q.correct,
    idea: `سؤال تتبع كود (Code Tracing) في (${sec}) وفق (${ref}): ${q.traceSummary || ''}`,
    why: `الاختيار ${letters[q.correct]} هو الصحيح لأن: ${q.exp} | تحليل الخيارات الخاطئة: ${q.wrong}`,
    kw: extractKeyword(q.q + ' ' + q.code, String(correctText).replace(/\n/g, ' / '), sec),
    traceSummary: q.traceSummary || ''
  });
});

console.log(JSON.stringify(formatted, null, 2));
"""

res = subprocess.run(
    ["node", "-e", node_script, INPUT_HTML],
    capture_output=True,
    text=True,
    encoding="utf-8"
)

if res.returncode != 0:
    print("حدث خطأ أثناء الاستخراج:", res.stderr)
    raise SystemExit(1)

data = json.loads(res.stdout)

header = """// ============================================================
// PROGRAMMING LANGUAGE II (C++ / OOP) — ALL 223 QUESTIONS
// الصق هذا المحتوى داخل مصفوفة questions الخاصة بمادة البرمجة
// مطابق تماماً لهيكل الداتابيز (id, type, section, question, ar, options, correct, idea, why, kw, code)
// ============================================================

"""

lines = [json.dumps(obj, ensure_ascii=False, indent=2) + "," for obj in data]
output_content = header + "\n".join(lines)

with open(OUTPUT_JS, "w", encoding="utf-8") as f:
    f.write(output_content)

print(f"Done! Generated {OUTPUT_JS} with {len(data)} questions.")
print(f"MCQ={sum(1 for x in data if x['type']=='mcq')}, "
      f"TF={sum(1 for x in data if x['type']=='tf')}, "
      f"Output={sum(1 for x in data if x['type']=='output')}")
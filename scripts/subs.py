"""Subspecialties. One per line: key|English|Arabic|search words (comma separated)|minimum papers (optional).
A paper can match several. Edit freely."""
import re

MIN = 5  # a subspecialty with fewer papers than this gets its own PubMed search
T = {
"anesthesiology": """pain|Pain medicine|طب الألم|chronic pain,neuropathic pain,cancer pain,pain management,pain medicine,complex regional pain,neuralgia,fibromyalgia,spinal cord stimulation,epidural steroid,low back pain,radicular pain,postsurgical pain|25
regional|Regional anaesthesia|التخدير الناحي|regional anesthesia,regional anaesthesia,nerve block,plane block,spinal anesthesia,epidural analgesia
obs|Obstetric anaesthesia|تخدير الولادة|obstetric anesthesia,labor analgesia,labour analgesia,cesarean,caesarean
cardiac|Cardiac anaesthesia|تخدير القلب|cardiac anesthesia,cardiac surgery,cardiopulmonary bypass
periop|Perioperative medicine|طب ما حول الجراحة|perioperative,postoperative delirium,postoperative nausea,difficult airway""",
"cardiology": """hf|Heart failure|فشل القلب|heart failure,cardiomyopathy
ep|Arrhythmia|اضطراب النظم|atrial fibrillation,arrhythmia,pacemaker,ventricular tachycardia
cad|Coronary disease|الشرايين التاجية|coronary,myocardial infarction,angina,percutaneous coronary
valve|Structural and valves|الصمامات|aortic stenosis,mitral,valve replacement,TAVI
prev|Prevention and hypertension|الوقاية والضغط|hypertension,cardiovascular prevention,statin,lipid
imaging|Cardiac imaging|تصوير القلب|echocardiography,echocardiogram,echocardiographic,cardiac MRI,coronary CT,ECG,electrocardiogram|in
vascular|Vascular disease|الأوعية الدموية|aortic,peripheral artery,venous,stroke|in""",
"oncology": """breast|Breast|الثدي|breast cancer
lung|Lung|الرئة|lung cancer
gi|Gastrointestinal|الجهاز الهضمي|colorectal cancer,gastric cancer,pancreatic cancer,hepatocellular,esophageal cancer
gu|Genitourinary|المسالك|prostate cancer,bladder cancer,renal cell
gyn|Gynaecological|أورام النساء|ovarian cancer,cervical cancer,endometrial cancer
hn|Head and neck|الرأس والعنق|oral cancer,head and neck,nasopharyngeal,thyroid cancer,laryngeal cancer
care|Supportive care|الرعاية الداعمة|palliative,quality of life,survivor,fatigue,chemotherapy-induced,cardioprotective|in
bio|Cancer biology|بيولوجيا السرطان|ferroptosis,tumor microenvironment,cell line,molecular mechanism,biomarker,xenograft,animal models|in""",
"neurology": """stroke|Stroke|السكتة|stroke,intracerebral
epilepsy|Epilepsy|الصرع|epilepsy,seizure
move|Movement disorders|اضطرابات الحركة|Parkinson,tremor,dystonia
demen|Dementia|الخرف|dementia,Alzheimer,cognitive impairment
headache|Headache|الصداع|migraine,headache
ms|Neuroimmunology|المناعة العصبية|multiple sclerosis,myasthenia,neuromyelitis
onc|Neuro-oncology|أورام الأعصاب|glioma,glioblastoma,brain tumor,brain metastases,meningioma
injury|Brain and cord injury, rehab|الإصابات والتأهيل|brain injury,spinal cord injury,rehabilitation,neurorehabilitation|in
nm|Neuromuscular|الأعصاب والعضلات|neuropathy,amyotrophic lateral sclerosis,muscular dystrophy,Guillain""",
"infectious": """hiv|HIV|الإيدز|HIV,antiretroviral
tb|Tuberculosis|السل|tuberculosis
amr|Antimicrobial resistance|مقاومة المضادات|antimicrobial resistance,antibiotic,antimicrobial stewardship
viral|Viral infections|العدوى الفيروسية|influenza,COVID-19,hepatitis,dengue
vax|Vaccines|اللقاحات|vaccine,vaccination
bact|Bacterial infections|العدوى البكتيرية|Helicobacter,pylori,pneumonia,bacteremia,urinary tract infection,bacterial,sepsis|in
trop|Tropical and parasitic|طب المناطق الحارة|malaria,helminth,parasite,parasitic,leishmania,schistosom,Lassa,neglected tropical
control|Infection control and outbreaks|مكافحة العدوى|infection control,infection prevention,surgical site infection,sterilization,sterility,outbreak,surveillance|in""",
"endocrinology": """dm|Diabetes|السكري|diabetes,insulin,glycemic
thyroid|Thyroid|الغدة الدرقية|thyroid
obesity|Obesity|السمنة|obesity,weight loss,semaglutide,tirzepatide
bone|Bone metabolism|العظام|osteoporosis,parathyroid,vitamin D
pit|Pituitary and adrenal|النخامية والكظرية|pituitary,adrenal,acromegaly,Cushing""",
"pediatrics": """neo|Neonatology|حديثو الولادة|neonatal,newborn,preterm
resp|Paediatric respiratory|صدر الأطفال|bronchiolitis,childhood asthma,croup
inf|Paediatric infections|عدوى الأطفال|children infection,childhood vaccination,pediatric sepsis
dev|Development|النمو والتطور|autism,neurodevelopment,developmental delay
nutr|Nutrition and growth|التغذية والنمو|nutrition,breastfeeding,food,obesity,growth,bone health,exercise,training|in
crit|Emergency, airway and critical care|طوارئ الأطفال|airway,intensive care,emergency,anesthesia,intubation|in
public|Mental and public health|الصحة النفسية والعامة|mental health,parents,school,screen time,injury prevention,well-being,programme,program|in""",
"internal": """hosp|Hospital medicine|طب المستشفيات|hospitalized adults,inpatient,sepsis
primary|Primary care|الرعاية الأولية|primary care,general practice
multi|Lifestyle and risk|نمط الحياة|physical activity,smoking cessation,diet""",
"surgery": """colo|Colorectal|القولون والمستقيم|colorectal surgery,colectomy,anastomotic,hemorrhoid
hpb|Hepatobiliary|الكبد والمرارة|cholecystectomy,liver resection,pancreatectomy,biliary
bari|Bariatric|جراحة السمنة|bariatric,sleeve gastrectomy,gastric bypass
trauma|Trauma and acute|الإصابات|trauma,appendicitis,emergency laparotomy
hernia|Hernia|الفتق|hernia
onc|Surgical oncology|جراحة الأورام|cancer,tumor,oncology,carcinoma,glioma|in
tech|Robotic and minimally invasive|الروبوت والمناظير|robotic,laparoscopic,minimally invasive,intraoperative imaging|in""",
"obgyn": """mfm|Maternal-fetal|طب الأم والجنين|pregnancy,preeclampsia,preterm birth,fetal
repro|Fertility|الخصوبة|infertility,in vitro fertilization,embryo
gyn|Gynaecology|أمراض النساء|endometriosis,fibroid,menopause,polycystic ovary""",
"psychiatry": """mood|Mood disorders|اضطرابات المزاج|depression,bipolar
anx|Anxiety and OCD|القلق والوسواس|anxiety,obsessive,post-traumatic stress
psych|Psychosis|الذهان|schizophrenia,psychosis
addict|Addiction|الإدمان|substance use,alcohol use,opioid use disorder
child|Child psychiatry|نفسية الأطفال|ADHD,attention deficit,autism
therapy|Psychotherapy and wellbeing|العلاج النفسي والرفاه|psychotherapy,cognitive behavio,mindfulness,yoga,well-being,digital intervention|in
neuro|Neuropsychiatry and biomarkers|الطب النفسي العصبي|biomarker,cognitive,dementia,mutation,anticholinergic|in""",
"gastro": """ibd|Inflammatory bowel|التهاب الأمعاء|Crohn,ulcerative colitis,inflammatory bowel
liver|Hepatology|الكبد|cirrhosis,liver disease,MASLD,hepatitis
endo|Endoscopy|المناظير|endoscopy,colonoscopy,polyp
func|Motility and functional|الوظيفية|irritable bowel,reflux,dyspepsia
upper|Oesophagus and stomach|المريء والمعدة|Helicobacter,pylori,gastritis,gastric,esophageal,oesophageal|in
pb|Pancreas and biliary|البنكرياس والمرارة|pancreatitis,pancreatic,gallstone,biliary,cholangitis|in""",
"nephrology": """ckd|Chronic kidney disease|المرض المزمن|chronic kidney disease
dial|Dialysis|الغسيل الكلوي|dialysis,hemodialysis
tx|Transplant|الزرع|kidney transplant
aki|Acute injury and GN|الإصابة الحادة|acute kidney injury,glomerulonephritis,nephropathy""",
"pulmonology": """copd|COPD|الانسداد الرئوي|COPD,chronic obstructive
asthma|Asthma|الربو|asthma
ild|Interstitial disease|أمراض النسيج الرئوي|interstitial lung,pulmonary fibrosis
crit|Critical care|العناية المركزة|mechanical ventilation,ARDS,intensive care
sleep|Sleep|النوم|sleep apnea""",
"dermatology": """inflam|Eczema and psoriasis|الإكزيما والصدفية|psoriasis,atopic dermatitis,eczema
acne|Acne and hair|حب الشباب والشعر|acne,alopecia,rosacea
onc|Skin cancer|سرطان الجلد|melanoma,basal cell""",
"ophthalmology": """retina|Retina|الشبكية|retina,macular,diabetic retinopathy
glauc|Glaucoma|المياه الزرقاء|glaucoma,intraocular pressure
cornea|Cornea and cataract|القرنية والمياه البيضاء|cataract,cornea,keratitis,dry eye""",
"radiology": """ai|AI in imaging|الذكاء الاصطناعي|artificial intelligence,deep learning,radiomics
ir|Interventional|الأشعة التداخلية|embolization,interventional radiology,image-guided
neuro|Neuroimaging|أشعة الأعصاب|brain MRI,neuroimaging
msk|Musculoskeletal|العضلات والعظام|tendon,fasciitis,joint,muscle,musculoskeletal,shoulder,knee,trigger point,dry needling|in
chest|Chest and heart|الصدر والقلب|lung,chest,pulmonary,cardiac,coronary|in
abdo|Abdomen and pelvis|البطن والحوض|liver,kidney,pancreas,bowel,prostate,abdominal,pelvic|in
onc|Cancer imaging|تصوير الأورام|cancer,tumor,carcinoma,metastasis,radiotherapy|in
us|Ultrasound|الموجات فوق الصوتية|ultrasound,ultrasonography,sonography|in""",
"emergency": """resus|Resuscitation|الإنعاش|cardiac arrest,resuscitation
trauma|Trauma|الإصابات|trauma,hemorrhage
tox|Toxicology|السموم|poisoning,overdose,toxicity""",
"orthopedics": """joint|Joint replacement|تغيير المفاصل|arthroplasty
spine|Spine|العمود الفقري|spine,spinal fusion,scoliosis,disc herniation
sport|Sports|إصابات الملاعب|cruciate ligament,rotator cuff,meniscus
fx|Fractures|الكسور|fracture""",
"urology": """onc|Uro-oncology|أورام المسالك|prostate cancer,bladder cancer,renal cell
stone|Stones|الحصوات|urolithiasis,kidney stone,ureteral
func|LUTS and continence|المثانة|overactive bladder,incontinence,prostatic hyperplasia
andro|Andrology|الذكورة|erectile,infertility,testosterone""",
"ent": """oto|Ear|الأذن|hearing,otitis,tinnitus,cochlear
rhino|Nose and sinus|الأنف والجيوب|rhinitis,sinusitis,nasal
throat|Throat and head-neck|الحنجرة والرأس والعنق|tonsil,laryngeal,voice,head and neck""",
"geriatrics": """frail|Frailty and falls|الهشاشة والسقوط|frailty,falls,sarcopenia
cog|Cognition|الإدراك|dementia,delirium
meds|Medicines|الأدوية|polypharmacy,deprescribing
care|Care planning and services|التخطيط للرعاية|advance care,nursing home,long-term care,caregiver,palliative,abuse,home care|in
func|Function and rehabilitation|الوظيفة والتأهيل|exercise,rehabilitation,physical function,mobility,balance,participation,quality of life|in""",
"hematology": """malig|Blood cancers|أورام الدم|leukemia,lymphoma,myeloma
coag|Thrombosis and bleeding|التجلط والنزف|thrombosis,anticoagulant,hemophilia
anaemia|Red cells|كرات الدم الحمراء|anemia,sickle cell,thalassemia""",
"rheumatology": """ra|Inflammatory arthritis|التهاب المفاصل|rheumatoid arthritis,spondyloarthritis,psoriatic arthritis
ctd|Lupus and connective tissue|الذئبة|lupus,systemic sclerosis,Sjogren,vasculitis
crystal|Gout and osteoarthritis|النقرس والخشونة|gout,osteoarthritis""",
"allimm": """food|Food allergy and anaphylaxis|حساسية الطعام|food allergy,anaphylaxis
skin|Urticaria|الأرتيكاريا|urticaria,angioedema
immdef|Immunodeficiency|نقص المناعة|immunodeficiency""",
}

SUBS = []
for spec, block in T.items():
    for line in block.split("\n"):
        key, en, ar, words, *extra = line.split("|")
        mn = [x for x in extra if x.isdigit()]
        words = words.split(",")
        rx = re.compile("|".join(r"\b%s%s" % (re.escape(w), r"\b" if len(w) <= 4 else "") for w in words), re.I)
        SUBS.append((spec + "." + key, spec, en, ar, words, rx, int(mn[0]) if mn else MIN, "in" in extra))


def tag(p):
    """A title match counts for any specialty; the abstract needs two matches and the parent specialty."""
    return [i for i, spec, _, _, _, rx, _, local in SUBS
            if (not local and rx.search(p["t"])) or (spec in p["ss"] and (rx.search(p["t"]) or len(rx.findall(p.get("a", ""))) >= 2))]


def meta():
    out = {}
    for i, spec, en, ar, *_ in SUBS:
        out.setdefault(spec, []).append([i, en, ar])
    return out


def short(papers):
    """(id, specialty, how many more are wanted, PubMed query) for every thin subspecialty."""
    have = {}
    for p in papers:
        for i in p["sub"]:
            have[i] = have.get(i, 0) + 1
    return [(i, spec, mn - have.get(i, 0), " OR ".join('"%s"[ti]' % w for w in words))
            for i, spec, _, _, words, _, mn, _ in SUBS if have.get(i, 0) < mn]

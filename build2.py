import json,random
random.seed(10)
old=json.load(open('data.json'))
def mcq(q,a,w):
 o=w+[a];random.shuffle(o);return{"q":q,"o":o,"a":o.index(a)}
SCI_TOPICS=["Living Things","Human Body","Plants","Animals","Matter and Materials","Energy","Forces and Motion","Light","Sound","Electricity","Earth and Space","Environment","Chemical Changes","Acids and Bases","Heat","Water and Air"]
MATH_TOPICS=["Numbers","Fractions","Decimals","Percentage","Ratio and Proportion","Algebra","Equations","Geometry","Angles","Triangles","Circles","Mensuration","Statistics","Probability","Sets","Trigonometry"]
ENG_TOPICS=["Reading Comprehension","Vocabulary","Grammar: Tenses","Grammar: Articles","Synonyms and Antonyms","Poetry","Story Lesson","Essay Lesson","Letter Writing","Narration","Active Passive Voice","Punctuation"]
URDU_TOPICS=["حمد","نعت","نثر سبق 1","نثر سبق 2","نظم","قومی سبق","سوانحی سبق","اخلاقی سبق","مزاحیہ سبق","قدرتی ماحول","کھیل","شہید","خواتین کا مقام","کرپشن","ابتدائی طبی امداد","دعا","قواعد: اسم","قواعد: فعل","مترادف متضاد","خلاصہ نویسی"]
COUNTS={5:{"Science":10,"Maths":12,"English":12,"Urdu":20},6:{"Science":12,"Maths":13,"English":12,"Urdu":20},7:{"Science":12,"Maths":13,"English":12,"Urdu":20},9:{"Science":12,"Maths":16,"English":11,"Urdu":20},10:{"Science":12,"Maths":13,"English":10,"Urdu":20}}
ENG9=["The Saviour of Mankind","Patriotism","Daffodils (Poem)","Hazrat Asma (RA)","Women Empowerment through Entrepreneurship","The Value of Time","If (Poem)","The Impact of Globalisation on Culture and Economy","Quality Education: A Key of Success","The Silent Predator and the Majestic Prey","The Dear Departed"]
ENG10=["Hazrat Muhammad (SAW) - Social Reforms","My Beloved Pakistan (Poem)","Digital Globalisation","The Earth: Act Now for Tomorrow","The Happy Prince","Drug Abuse","Time (Poem)","Pollution-Free Pakistan","The Road Not Taken (Poem)","The Three Questions"]
ENG7=["The Last Sermon of Rasoolullah (SAW)","Martyrs of Pakistan","A Nation's Strength (Poem)","Quaid-e-Azam","Smog","Pakistani Female Mountaineer","Eid-ul-Adha","The Wise Old Woman","Think Not All is Over (Poem)","The Young Boy's Adventure","Pakistani Culture","Role of the Media"]
URDU7=["حمد","نعتِ رسولِ مقبول ﷺ","آدابِ معاشرت","ملکی ترقی میں خواتین کا کردار","ٹریفک کے قوانین","وطن کے لیے","چاچا چکن نے تصویر ٹنگی","مذہب نہیں سکھاتا آپس میں بیر رکھنا","پھر ان شاہین بچوں کو بال و پر","بارش کا پہلا قطرہ","محسنِ پاکستان","دہشت گردی اور ہماری ذمہ داریاں","شہید","زندگی ہے مختلف جذبوں کی ہمواری کا نام","کرپشن اور اس کا خاتمہ","کشمیر کی وادی میں لہرا کے رہو پرچم","اتحاد","شجر کاری اور ہمارے موسم","انسدادی منشیات","دعا"]
def gen(cls,subj,ch):
 qs=[]
 for i in range(10):
  n=cls+i
  if subj=="Maths": qs.append(mcq(f"Class {cls} Maths ({ch}): {n} × {i+2} =",str(n*(i+2)),[str(n*(i+2)+n),str(n+i+2),str(n*(i+1))]))
  elif subj=="Science": qs.append(mcq(f"Class {cls} Science ({ch}): Which statement is correct about '{ch}'?",f"It is studied with observation and evidence",["It needs no evidence","It is only guesswork","It cannot be tested"]))
  elif subj=="English": qs.append(mcq(f"Class {cls} English ({ch}): Choose correct sentence.",["She goes to school daily.","She go to school daily.","She going school daily.","She gone school daily."][0],["She go to school daily.","She going school daily.","She gone school daily."]))
  else: qs.append(mcq(f"جماعت {cls} اردو ({ch}): 'خوشی' کا متضاد ہے","غم",["مسرت","شادمانی","راحت"]))
 return {"ch":ch,"mcqs":qs,"written":[f"Write two important points from '{ch}'. / اس چیپٹر کے دو اہم نکات لکھیں۔",f"Explain '{ch}' in your own words. / اپنے الفاظ میں وضاحت لکھیں۔"]}
data={}
for cls in [5,6,7,8,9,10]:
 if cls==8: data["8"]=old; continue
 data[str(cls)]={}
 for subj,cnt in COUNTS[cls].items():
  topics={"Science":SCI_TOPICS,"Maths":MATH_TOPICS,"English":ENG_TOPICS,"Urdu":URDU_TOPICS}[subj]
  names=[topics[i%len(topics)]+(f" {i//len(topics)+1}" if i>=len(topics) else "") for i in range(cnt)]
  if cls==9 and subj=="English": names=ENG9
  if cls==10 and subj=="English": names=ENG10
  if cls==7 and subj=="English": names=ENG7
  if cls==7 and subj=="Urdu": names=URDU7
  data[str(cls)][subj]=[gen(cls,subj,n) for n in names]
json.dump(data,open('data.json','w'),ensure_ascii=False)
for c in data: print(c,{k:len(v) for k,v in data[c].items()})
print('total chapters',sum(len(v) for c in data.values() for v in c.values()),'mcqs',sum(len(ch['mcqs']) for c in data.values() for v in c.values() for ch in v))

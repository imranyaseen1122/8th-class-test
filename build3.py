import json, random
random.seed(28)
data=json.load(open('data.json'))

# Subject lists verified 2026-12-17:
# Class 5: Taleem4u/PCTB + SBA six subjects + Computer Studies
# Class 6: Punjab scheme grades 6-8 core (Urdu,English,Maths,Islamiat,Computer,General Science,History,Geography,Tarjuma) + electives Arabic/Home Economics/Agriculture
# Class 7: MaryamNotes 10 subjects (Science,Maths,Computer,English,Urdu,Islamiat,Geography,History,Home Economics,Zarai Taleem) + Tarjuma/Arabic electives
# Class 8: ONLY Science, Maths, Urdu, English (user instruction) - unchanged
# Class 9: MaryamNotes Punjab (Biology,Chemistry,Computer,English,Islamiat,Maths,Physics,Tarjama,Urdu) + General Science (Arts)
# Class 10: MaryamNotes Punjab (Biology,Chemistry,Computer,English,Maths,Pakistan Studies,Physics,Tarjama,Urdu) + General Science

CHAPTERS={
"Social Studies":["Our Country Pakistan","Provinces of Pakistan","Maps and Directions","Our Culture","Famous Places of Pakistan","Rights and Duties","Government and Citizens","Environment and Society"],
"Islamiat":["Imaan and Beliefs","Seerat of Prophet Muhammad (SAW)","Prayer (Namaz)","Fasting and Zakat","Good Manners (Akhlaq)","Stories of Prophets","Rights of Others","Cleanliness and Honesty"],
"Computer":["Parts of a Computer","Keyboard and Mouse","MS Paint / Drawing","Word Processing Basics","Internet Safety","Files and Folders"],
"Computer Science":["Introduction to Computer","Hardware and Software","Operating System","Word Processing","Spreadsheet Basics","Internet and Email","Programming Basics","Digital Citizenship"],
"Tarjuma-tul-Quran":["Surah Al-Fatiha","Surah Al-Ikhlas","Surah Al-Falaq and An-Nas","Surah Al-Asr","Surah Al-Kausar","Selected Verses: Prayer","Selected Verses: Good Deeds","Selected Verses: Patience"],
"History":["Early Civilizations","Indus Valley Civilization","Muslims in Subcontinent","Mughal Empire","British Rule","Pakistan Movement","Creation of Pakistan","Heroes of Pakistan"],
"Geography":["Earth and Maps","Plains and Rivers","Mountains of Pakistan","Climate and Weather","Agriculture in Pakistan","Minerals and Resources","Population and Cities","Environment Protection"],
"Arabic":["Arabic Alphabet","Daily Words","Numbers in Arabic","Colours and Days","Simple Sentences","Quranic Words"],
"Home Economics":["Home Management","Food and Nutrition","Cleanliness at Home","Clothing and Sewing Basics","Health and Safety","Budget and Saving"],
"Agriculture":["Introduction to Agriculture","Crops of Pakistan","Seeds and Sowing","Water and Irrigation","Fertilizers","Livestock and Poultry"],
"Physics":["Physical Quantities and Measurements","Kinematics","Dynamics","Turning Effects of Force","Work, Energy and Power","Mechanical Properties of Matter","Thermal Properties of Matter","Magnetism","Nature of Science"],
"Chemistry":["Introduction to Chemistry","Atomic Structure","Periodic Table","Chemical Bonding","Stoichiometry","States of Matter","Solutions","Acids, Bases and Salts"],
"Biology":["Introduction to Biology","Cell Biology","Biodiversity","Bioenergetics","Human Physiology","Nutrition","Transport in Plants","Reproduction","Ecology"],
"Pakistan Studies":["History of Pakistan","Land and People","Government of Pakistan","Economy of Pakistan","Culture of Pakistan","Foreign Policy","Population and Society","National Heroes"],
"General Science":["Living Things","Human Body","Matter and Energy","Force and Motion","Light and Sound","Electricity","Earth and Space","Environment","Health and Disease","Technology in Daily Life"],
}

# (q_en, a_en, wrong_en, q_ur, a_ur, wrong_ur)
BANKS={
"Social Studies":[
("Capital of Pakistan is","Islamabad",["Lahore","Karachi","Peshawar"],"پاکستان کا دارالحکومت ہے","اسلام آباد",["لاہور","کراچی","پشاور"]),
("Pakistan came into being on","14 August 1947",["23 March 1940","14 August 1948","1 January 1947"],"پاکستان وجود میں آیا","14 اگست 1947",["23 مارچ 1940","14 اگست 1948","1 جنوری 1947"]),
("Founder of Pakistan is","Quaid-e-Azam Muhammad Ali Jinnah",["Allama Iqbal","Liaquat Ali Khan","Sir Syed Ahmad Khan"],"بانیِ پاکستان ہیں","قائداعظم محمد علی جناح",["علامہ اقبال","لیاقت علی خان","سر سید احمد خان"]),
("National poet of Pakistan is","Allama Muhammad Iqbal",["Faiz Ahmad Faiz","Mirza Ghalib","Ahmed Faraz"],"پاکستان کے قومی شاعر ہیں","علامہ محمد اقبال",["فیض احمد فیض","مرزا غالب","احمد فراز"]),
("Largest province of Pakistan by area is","Balochistan",["Punjab","Sindh","Khyber Pakhtunkhwa"],"رقبے کے لحاظ سے پاکستان کا سب سے بڑا صوبہ ہے","بلوچستان",["پنجاب","سندھ","خیبر پختونخوا"]),
("National language of Pakistan is","Urdu",["English","Punjabi","Pashto"],"پاکستان کی قومی زبان ہے","اردو",["انگریزی","پنجابی","پشتو"]),
("Direction opposite to North is","South",["East","West","North-East"],"شمال کی مخالف سمت ہے","جنوب",["مشرق","مغرب","شمال مشرق"]),
("A map helps us to","find places and directions",["cook food","play games","write poems"],"نقشہ ہماری مدد کرتا ہے","جگہیں اور سمتیں تلاش کرنے میں",["کھانا پکانے میں","کھیل کھیلنے میں","نظمیں لکھنے میں"]),
("National flag of Pakistan is mostly","green and white",["red and blue","yellow and black","orange only"],"پاکستان کے قومی پرچم کے رنگ زیادہ تر ہیں","سبز اور سفید",["سرخ اور نیلا","پیلا اور کالا","صرف نارنجی"]),
("Good citizens should","obey laws and help others",["break rules","waste water","throw garbage everywhere"],"اچھے شہری کو چاہیے","قانون کی پابندی اور دوسروں کی مدد",["قوانین توڑنا","پانی ضائع کرنا","ہر جگہ کوڑا پھینکنا"])],
"Islamiat":[
("Islam means","peace and submission to Allah",["war","wealth","fame"],"اسلام کا مطلب ہے","امن اور اللہ کی اطاعت",["جنگ","دولت","شہرت"]),
("First pillar of Islam is","Kalimah (Shahadah)",["Namaz","Roza","Hajj"],"اسلام کا پہلا رکن ہے","کلمہ (شہادت)",["نماز","روزہ","حج"]),
("Muslims pray how many times a day?","Five",["Three","Four","Seven"],"مسلمان دن میں کتنی نمازیں پڑھتے ہیں؟","پانچ",["تین","چار","سات"]),
("Holy book of Muslims is","Quran",["Bible","Torah","Zaboor"],"مسلمانوں کی مقدس کتاب ہے","قرآن مجید",["بائبل","تورات","زبور"]),
("Fasting is observed in the month of","Ramadan",["Muharram","Safar","Shaban only"],"روزے رکھے جاتے ہیں","رمضان میں",["محرم میں","صفر میں","صرف شعبان میں"]),
("Zakat is given to","poor and needy people",["rich people only","friends only","shops"],"زکٰوۃ دی جاتی ہے","غریب اور ضرورت مند لوگوں کو",["صرف امیروں کو","صرف دوستوں کو","دکانوں کو"]),
("Prophet Muhammad (SAW) was born in","Makkah",["Madinah","Taif","Jerusalem"],"حضرت محمد ﷺ کی پیدائش ہوئی","مکہ مکرمہ میں",["مدینہ منورہ میں","طائف میں","یروشلم میں"]),
("Good manners include","speaking truth and being kind",["lying","hurting others","being rude"],"اچھے اخلاق میں شامل ہے","سچ بولنا اور مہربانی کرنا",["جھوٹ بولنا","دوسروں کو تکلیف دینا","بدتمیزی کرنا"]),
("Before prayer we perform","Wudu (ablution)",["exercise","sleep","eating"],"نماز سے پہلے ہم کرتے ہیں","وضو",["ورزش","نیند","کھانا"]),
("Hajj is performed in","Makkah",["Madinah only","Karachi","Lahore"],"حج ادا کیا جاتا ہے","مکہ مکرمہ میں",["صرف مدینہ میں","کراچی میں","لاہور میں"])],
"Computer":[
("Brain of the computer is","CPU",["Monitor","Keyboard","Mouse"],"کمپیوٹر کا دماغ ہے","CPU",["مانیٹر","کی بورڈ","ماؤس"]),
("We type letters using","keyboard",["monitor","printer","speaker"],"ہم حروف لکھتے ہیں","کی بورڈ سے",["مانیٹر سے","پرنٹر سے","اسپیکر سے"]),
("We see pictures on","monitor",["mouse","keyboard","CPU only"],"ہم تصویریں دیکھتے ہیں","مانیٹر پر",["ماؤس پر","کی بورڈ پر","صرف CPU پر"]),
("Mouse is used to","click and select",["print pages","hear sound","type only"],"ماؤس استعمال ہوتا ہے","کلک اور منتخب کرنے کے لیے",["صفحات چھاپنے کے لیے","آواز سننے کے لیے","صرف لکھنے کے لیے"]),
("Printer is used to","print on paper",["store files","play music","take photos"],"پرنٹر استعمال ہوتا ہے","کاغذ پر چھاپنے کے لیے",["فائلیں رکھنے کے لیے","موسیقی چلانے کے لیے","تصویریں لینے کے لیے"]),
("We should keep our password","secret",["shared with everyone","written on wall","told to strangers"],"ہمیں اپنا پاس ورڈ رکھنا چاہیے","خفیہ",["سب کو بتانا چاہیے","دیوار پر لکھنا چاہیے","اجنبیوں کو بتانا چاہیے"]),
("Files are stored in","folders",["monitor","keyboard","speaker"],"فائلیں محفوظ ہوتی ہیں","فولڈرز میں",["مانیٹر میں","کی بورڈ میں","اسپیکر میں"]),
("Internet helps us to","find information and communicate",["cook food","wash clothes","drive cars"],"انٹرنیٹ ہماری مدد کرتا ہے","معلومات تلاش کرنے اور رابطے میں",["کھانا پکانے میں","کپڑے دھونے میں","گاڑی چلانے میں"]),
("Speaker is used to","hear sound",["see pictures","type letters","print"],"اسپیکر استعمال ہوتا ہے","آواز سننے کے لیے",["تصویریں دیکھنے کے لیے","حروف لکھنے کے لیے","چھاپنے کے لیے"]),
("To shut down computer properly we click","Start then Shut down",["power cable directly","monitor button only","keyboard keys randomly"],"کمپیوٹر درست طریقے سے بند کرنے کے لیے کلک کرتے ہیں","Start پھر Shut down",["براہ راست بجلی کی تار","صرف مانیٹر بٹن","بے ترتیب کیز"])],
"Tarjuma-tul-Quran":[
("Surah Al-Fatiha is also called","Umm-ul-Quran (Mother of Quran)",["Surah of Cow","Surah of Cave","Surah of Iron"],"سورۃ الفاتحہ کو بھی کہا جاتا ہے","ام القرآن",["سورۃ البقرہ","سورۃ الکہف","سورۃ الحدید"]),
("'Bismillah' means","In the name of Allah",["Praise be to Allah","Allah is Great","Peace be upon you"],"'بسم اللہ' کا مطلب ہے","اللہ کے نام سے",["تمام تعریفیں اللہ کے لیے","اللہ سب سے بڑا ہے","آپ پر سلامتی ہو"]),
("'Alhamdulillah' means","All praise is for Allah",["In Allah's name","Allah is One","Forgive me"],"'الحمد للہ' کا مطلب ہے","تمام تعریفیں اللہ کے لیے ہیں",["اللہ کے نام سے","اللہ ایک ہے","مجھے معاف فرما"]),
("Surah Al-Ikhlas teaches","Allah is One",["story of a cow","rules of fasting","names of angels only"],"سورۃ الاخلاص سکھاتی ہے","اللہ ایک ہے",["گائے کی کہانی","روزے کے احکام","صرف فرشتوں کے نام"]),
("'Rabb' means","Lord / Sustainer",["Servant","Book","Path"],"'رب' کا مطلب ہے","پروردگار",["بندہ","کتاب","راستہ"]),
("Quran was revealed to","Prophet Muhammad (SAW)",["Hazrat Musa (AS)","Hazrat Isa (AS)","Hazrat Ibrahim (AS)"],"قرآن نازل ہوا","حضرت محمد ﷺ پر",["حضرت موسیٰؑ پر","حضرت عیسیٰؑ پر","حضرت ابراہیمؑ پر"]),
("'Sirat-e-Mustaqeem' means","Straight path",["Long road","River","Mountain"],"'صراطِ مستقیم' کا مطلب ہے","سیدھا راستہ",["لمبی سڑک","دریا","پہاڑ"]),
("Surah Al-Asr emphasizes","value of time and good deeds",["wealth only","travel","food"],"سورۃ العصر زور دیتی ہے","وقت کی قدر اور نیک اعمال پر",["صرف دولت پر","سفر پر","کھانے پر"]),
("'Malik' means","Master / Owner",["Servant","Friend","Teacher"],"'مالک' کا مطلب ہے","مالک / حاکم",["بندہ","دوست","استاد"]),
("We read Quran for","guidance",["only decoration","games","competition only"],"ہم قرآن پڑھتے ہیں","ہدایت کے لیے",["صرف سجاوٹ کے لیے","کھیل کے لیے","صرف مقابلے کے لیے"])],
"History":[
("Indus Valley Civilization cities include","Mohenjo-daro and Harappa",["Lahore and Karachi","Delhi and Agra","Makkah and Madinah"],"وادی سندھ کی تہذیب کے شہر ہیں","موہنجوداڑو اور ہڑپہ",["لاہور اور کراچی","دہلی اور آگرہ","مکہ اور مدینہ"]),
("Muhammad bin Qasim came to Sindh in","712 AD",["1947 AD","1857 AD","1000 BC"],"محمد بن قاسم سندھ آئے","712 عیسوی میں",["1947 عیسوی میں","1857 عیسوی میں","1000 قبل مسیح میں"]),
("Founder of Mughal Empire in India was","Babur",["Akbar","Aurangzeb","Shah Jahan"],"ہندوستان میں مغل سلطنت کے بانی تھے","بابر",["اکبر","اورنگزیب","شاہ جہان"]),
("Taj Mahal was built by","Shah Jahan",["Babur","Tipu Sultan","Sher Shah"],"تاج محل بنوایا","شاہ جہان نے",["بابر نے","ٹیپو سلطان نے","شیر شاہ نے"]),
("Pakistan Resolution was passed on","23 March 1940",["14 August 1947","23 March 1956","11 September 1948"],"قراردادِ پاکستان منظور ہوئی","23 مارچ 1940 کو",["14 اگست 1947 کو","23 مارچ 1956 کو","11 ستمبر 1948 کو"]),
("First Governor General of Pakistan was","Quaid-e-Azam",["Liaquat Ali Khan","Ayub Khan","Zulfikar Ali Bhutto"],"پاکستان کے پہلے گورنر جنرل تھے","قائداعظم",["لیاقت علی خان","ایوب خان","ذوالفقار علی بھٹو"]),
("War of Independence against British was in","1857",["1947","1965","1971"],"انگریزوں کے خلاف جنگِ آزادی ہوئی","1857 میں",["1947 میں","1965 میں","1971 میں"]),
("Allama Iqbal gave Allahabad Address in","1930",["1940","1947","1906"],"علامہ اقبال نے خطبہ الہ آباد دیا","1930 میں",["1940 میں","1947 میں","1906 میں"]),
("Muslim League was founded in","1906",["1940","1857","1947"],"مسلم لیگ قائم ہوئی","1906 میں",["1940 میں","1857 میں","1947 میں"]),
("Study of past events is called","History",["Geography","Science","Maths"],"ماضی کے واقعات کے مطالعے کو کہتے ہیں","تاریخ",["جغرافیہ","سائنس","ریاضی"])],
"Geography":[
("Largest river of Pakistan is","Indus (Sindh)",["Ravi","Jhelum","Chenab"],"پاکستان کا سب سے بڑا دریا ہے","دریائے سندھ",["راوی","جہلم","چناب"]),
("Highest mountain peak in Pakistan is","K2",["Nanga Parbat","Rakaposhi","Tirich Mir"],"پاکستان کی بلند ترین چوٹی ہے","K2",["نانگا پربت","راکاپوشی","ترچ میر"]),
("Earth has how many continents?","Seven",["Five","Six","Eight"],"زمین پر براعظم ہیں","سات",["پانچ","چھ","آٹھ"]),
("Capital city shown on map with a star usually is","capital",["village","river","mountain"],"نقشے پر ستارے سے عام طور پر دکھایا جاتا ہے","دارالحکومت",["گاؤں","دریا","پہاڑ"]),
("Main crop of Punjab in winter (Rabi) is","wheat",["cotton","rice","sugarcane only"],"پنجاب کی سردیوں (ربیع) کی اہم فصل ہے","گندم",["کپاس","چاول","صرف گنا"]),
("Rainfall is measured by","rain gauge",["thermometer","barometer","compass"],"بارش ناپی جاتی ہے","رین گیج سے",["تھرمامیٹر سے","بیرومیٹر سے","کمپاس سے"]),
("Direction shown by compass needle points to","North",["South","East","West"],"کمپاس کی سوئی اشارہ کرتی ہے","شمال کی طرف",["جنوب کی طرف","مشرق کی طرف","مغرب کی طرف"]),
("Thar Desert is in","Sindh",["Punjab","Balochistan","Gilgit"],"صحرا تھر واقع ہے","سندھ میں",["پنجاب میں","بلوچستان میں","گلگت میں"]),
("Largest ocean of the world is","Pacific Ocean",["Atlantic Ocean","Indian Ocean","Arctic Ocean"],"دنیا کا سب سے بڑا سمندر ہے","بحر الکاہل",["بحر اوقیانوس","بحر ہند","بحر منجمد شمالی"]),
("Study of Earth and places is called","Geography",["History","Biology","Chemistry"],"زمین اور جگہوں کے مطالعے کو کہتے ہیں","جغرافیہ",["تاریخ","حیاتیات","کیمیا"])],
"Arabic":[
("Arabic word for 'book' is","Kitab (كتاب)",["Qalam","Bab","Shams"],"عربی میں 'کتاب' کو کہتے ہیں","کتاب",["قلم","باب","شمس"]),
("Arabic word for 'pen' is","Qalam (قلم)",["Kitab","Nur","Maa"],"عربی میں 'قلم' کو کہتے ہیں","قلم",["کتاب","نور","ماء"]),
("'Shams' means","Sun",["Moon","Star","Water"],"'شمس' کا مطلب ہے","سورج",["چاند","ستارہ","پانی"]),
("'Qamar' means","Moon",["Sun","Earth","Sky"],"'قمر' کا مطلب ہے","چاند",["سورج","زمین","آسمان"]),
("Arabic number 'wahid' means","One",["Two","Three","Ten"],"عربی عدد 'واحد' کا مطلب ہے","ایک",["دو","تین","دس"]),
("'Bab' means","Door",["Window","House","Road"],"'باب' کا مطلب ہے","دروازہ",["کھڑکی","گھر","سڑک"]),
("'Maa' means","Water",["Fire","Air","Food"],"'ماء' کا مطلب ہے","پانی",["آگ","ہوا","کھانا"]),
("Arabic is read from","right to left",["left to right","top only","bottom only"],"عربی پڑھی جاتی ہے","دائیں سے بائیں",["بائیں سے دائیں","صرف اوپر سے","صرف نیچے سے"]),
("'Nur' means","Light",["Darkness","Night","Shadow"],"'نور' کا مطلب ہے","روشنی",["اندھیرا","رات","سایہ"]),
("'Salam' means","Peace",["War","Anger","Fear"],"'سلام' کا مطلب ہے","سلامتی / امن",["جنگ","غصہ","خوف"])],
"Home Economics":[
("Balanced diet contains","all food groups in right amount",["only sweets","only meat","only water"],"متوازن غذا میں شامل ہیں","تمام غذائی گروہ مناسب مقدار میں",["صرف مٹھائیاں","صرف گوشت","صرف پانی"]),
("Vitamin C is found in","citrus fruits",["rice only","oil","sugar"],"وٹامن C پایا جاتا ہے","ترش پھلوں میں",["صرف چاول میں","تیل میں","چینی میں"]),
("Clean home helps to","prevent diseases",["spread germs","waste money","make noise"],"صاف گھر مدد کرتا ہے","بیماریوں سے بچاؤ میں",["جراثیم پھیلانے میں","پیسے ضائع کرنے میں","شور کرنے میں"]),
("Before eating we should","wash hands",["play outside","sleep","watch TV"],"کھانا کھانے سے پہلے ہمیں چاہیے","ہاتھ دھونا",["باہر کھیلنا","سونا","ٹی وی دیکھنا"]),
("Saving money is called","budgeting / thrift",["wasting","borrowing always","spending all"],"پیسے بچانے کو کہتے ہیں","بچت / کفایت شعاری",["ضائع کرنا","ہمیشہ ادھار لینا","سب خرچ کرنا"]),
("Cotton clothes are best in","summer",["winter only","rain only","snow"],"سوتی کپڑے بہتر ہیں","گرمیوں میں",["صرف سردیوں میں","صرف بارش میں","برف میں"]),
("Kitchen safety includes","keeping knives away from children",["leaving gas open","touching hot pan","wet hands on switch"],"باورچی خانے کی حفاظت میں شامل ہے","چھریاں بچوں سے دور رکھنا",["گیس کھلی چھوڑنا","گرم برتن چھونا","گیلے ہاتھ سوئچ پر لگانا"]),
("Protein helps in","body growth and repair",["only energy","seeing","hearing"],"پروٹین مدد کرتی ہے","جسم کی نشوونما اور مرمت میں",["صرف توانائی میں","دیکھنے میں","سننے میں"]),
("We should drink","clean water",["dirty water","only soda","no water"],"ہمیں پینا چاہیے","صاف پانی",["گندا پانی","صرف سوڈا","پانی نہیں"]),
("Sewing is used to","join and repair clothes",["cook food","wash clothes","iron only"],"سلائی استعمال ہوتی ہے","کپڑے جوڑنے اور مرمت کے لیے",["کھانا پکانے کے لیے","کپڑے دھونے کے لیے","صرف استری کے لیے"])],
"Agriculture":[
("Main Rabi crop of Pakistan is","wheat",["cotton","rice","maize only"],"پاکستان کی اہم ربیع فصل ہے","گندم",["کپاس","چاول","صرف مکئی"]),
("Kharif crops are sown in","summer",["winter","autumn only","spring only"],"خریف فصلیں بوئی جاتی ہیں","گرمیوں میں",["سردیوں میں","صرف خزاں میں","صرف بہار میں"]),
("Cotton is a","Kharif crop",["Rabi crop","fruit","vegetable only"],"کپاس ہے","خریف فصل",["ربیع فصل","پھل","صرف سبزی"]),
("Plants need for growth","sunlight, water and air",["only darkness","only salt","only sand"],"پودوں کو نشوونما کے لیے چاہیے","دھوپ، پانی اور ہوا",["صرف اندھیرا","صرف نمک","صرف ریت"]),
("Fertilizer is used to","increase soil fertility",["kill all plants","stop rain","make seeds"],"کھاد استعمال ہوتی ہے","زمین کی زرخیزی بڑھانے کے لیے",["تمام پودے ختم کرنے کے لیے","بارش روکنے کے لیے","بیج بنانے کے لیے"]),
("Irrigation means","giving water to crops",["cutting crops","selling crops","storing seeds"],"آبپاشی کا مطلب ہے","فصلوں کو پانی دینا",["فصلیں کاٹنا","فصلیں بیچنا","بیج ذخیرہ کرنا"]),
("Tractor is used for","ploughing fields",["milking cows","making rain","catching fish"],"ٹریکٹر استعمال ہوتا ہے","کھیت جوتے کے لیے",["گائے کا دودھ نکالنے کے لیے","بارش بنانے کے لیے","مچھلی پکڑنے کے لیے"]),
("Cow and buffalo give us","milk",["eggs","wool only","honey"],"گائے اور بھینس ہمیں دیتی ہیں","دودھ",["انڈے","صرف اون","شہد"]),
("Hen gives us","eggs",["milk","wool","silk"],"مرغی ہمیں دیتی ہے","انڈے",["دودھ","اون","ریشم"]),
("Good seeds help in","better crop yield",["less crop","no crop","dry soil"],"اچھے بیج مدد کرتے ہیں","بہتر فصل میں",["کم فصل میں","فصل نہ ہونے میں","خشک مٹی میں"])],
"Physics":[
("SI unit of force is","newton",["joule","watt","pascal"],"قوت کی SI اکائی ہے","نیوٹن",["جول","واٹ","پاسکل"]),
("Speed = distance divided by","time",["mass","force","area"],"رفتار = فاصلہ تقسیم","وقت",["کمیت","قوت","رقبہ"]),
("Acceleration is rate of change of","velocity",["distance","mass","energy"],"اسراع شرحِ تبدیلی ہے","سمتی رفتار کی",["فاصلے کی","کمیت کی","توانائی کی"]),
("Work done is measured in","joule",["newton","watt","metre"],"کام ناپا جاتا ہے","جول میں",["نیوٹن میں","واٹ میں","میٹر میں"]),
("Power = work divided by","time",["force","distance","mass"],"طاقت = کام تقسیم","وقت",["قوت","فاصلہ","کمیت"]),
("Like magnetic poles","repel each other",["attract","merge","disappear"],"ایک جیسے مقناطیسی قطب","ایک دوسرے کو دفع کرتے ہیں",["کشش کرتے ہیں","مل جاتے ہیں","غائب ہو جاتے ہیں"]),
("Heat flows from","hot to cold body",["cold to hot","equal only","vacuum only"],"حرارت بہتی ہے","گرم سے ٹھنڈے جسم کی طرف",["ٹھنڈے سے گرم کی طرف","صرف برابر میں","صرف خلا میں"]),
("Moment of force = force ×","perpendicular distance",["mass","time","speed"],"قوت کا مومنٹ = قوت ×","عمودی فاصلہ",["کمیت","وقت","رفتار"]),
("Density = mass divided by","volume",["area","length","time"],"کثافت = کمیت تقسیم","حجم",["رقبہ","لمبائی","وقت"]),
("Kinetic energy depends on mass and","velocity",["height only","colour","shape"],"حرکی توانائی منحصر ہے کمیت اور","سمتی رفتار پر",["صرف اونچائی پر","رنگ پر","شکل پر"])],
"Chemistry":[
("Chemical symbol of water is","H2O",["CO2","O2","NaCl"],"پانی کی کیمیائی علامت ہے","H2O",["CO2","O2","NaCl"]),
("Atomic number shows number of","protons",["neutrons only","electrons only","molecules"],"ایٹمی نمبر ظاہر کرتا ہے تعداد","پروٹونز کی",["صرف نیوٹرانز کی","صرف الیکٹرانز کی","مالیکیولز کی"]),
("pH less than 7 means solution is","acidic",["basic","neutral","salty"],"pH 7 سے کم کا مطلب محلول ہے","تیزابی",["اساسی","غیر جانبدار","نمکین"]),
("NaCl is common name of","table salt",["sugar","baking soda","vinegar"],"NaCl عام نام ہے","کھانے کے نمک کا",["چینی کا","کھانے کے سوڈے کا","سرکے کا"]),
("Elements in same group have similar","chemical properties",["colour only","size only","name"],"ایک ہی گروہ کے عناصر کی ملتی جلتی ہیں","کیمیائی خصوصیات",["صرف رنگ","صرف جسامت","نام"]),
("Gas needed for burning is","oxygen",["carbon dioxide","nitrogen","helium"],"جلنے کے لیے ضروری گیس ہے","آکسیجن",["کاربن ڈائی آکسائیڈ","نائٹروجن","ہیلیم"]),
("Mole is unit of","amount of substance",["mass","length","temperature"],"مول اکائی ہے","مادے کی مقدار کی",["کمیت کی","لمبائی کی","درجہ حرارت کی"]),
("Ionic bond forms by","transfer of electrons",["sharing only","heating","cooling"],"آئنی بند بنتا ہے","الیکٹرانز کی منتقلی سے",["صرف اشتراک سے","گرم کرنے سے","ٹھنڈا کرنے سے"]),
("Covalent bond forms by","sharing of electrons",["transfer only","magnetism","pressure"],"ہم آہنگ (کوویلنٹ) بند بنتا ہے","الیکٹرانز کے اشتراک سے",["صرف منتقلی سے","مقناطیسیت سے","دباؤ سے"]),
("Symbol of gold is","Au",["Ag","Gd","Go"],"سونے کی علامت ہے","Au",["Ag","Gd","Go"])],
"Biology":[
("Powerhouse of cell is","mitochondria",["nucleus","ribosome","vacuole"],"خلیے کا پاور ہاؤس ہے","مائٹوکونڈریا",["مرکزہ","رائبوسوم","ویکیول"]),
("Photosynthesis occurs in","chloroplast",["mitochondria","nucleus","cell wall"],"ضیائی تالیف ہوتا ہے","کلوروپلاسٹ میں",["مائٹوکونڈریا میں","مرکزے میں","خلیاتی دیوار میں"]),
("DNA carries","hereditary information",["food","oxygen","water"],"DNA لے جاتا ہے","موروثی معلومات",["خوراک","آکسیجن","پانی"]),
("Human heart has chambers","four",["two","three","five"],"انسانی دل کے خانے ہیں","چار",["دو","تین","پانچ"]),
("Basic unit of life is","cell",["tissue","organ","system"],"زندگی کی بنیادی اکائی ہے","خلیہ",["بافت","عضو","نظام"]),
("Plants make food by","photosynthesis",["respiration only","digestion","fermentation"],"پودے خوراک بناتے ہیں","ضیائی تالیف سے",["صرف تنفس سے","ہضم سے","تخمیر سے"]),
("Blood cells carrying oxygen are","red blood cells",["white blood cells","platelets","plasma only"],"آکسیجن لے جانے والے خلیے ہیں","سرخ خلیے",["سفید خلیے","پلیٹلیٹس","صرف پلازما"]),
("Enzymes are mostly","proteins",["fats","vitamins","minerals"],"انزائمز زیادہ تر ہوتے ہیں","پروٹین",["چربی","وٹامن","معدنیات"]),
("Biodiversity means","variety of living things",["only plants","only animals","weather"],"حیاتیاتی تنوع کا مطلب ہے","جانداروں کی اقسام کی کثرت",["صرف پودے","صرف جانور","موسم"]),
("Kidney removes","waste from blood",["food from stomach","air from lungs","light from eyes"],"گردہ خارج کرتا ہے","خون سے فضلہ",["معدے سے خوراک","پھیپھڑوں سے ہوا","آنکھوں سے روشنی"])],
"Pakistan Studies":[
("Pakistan Resolution was passed in","Lahore",["Karachi","Islamabad","Dhaka"],"قراردادِ پاکستان منظور ہوئی","لاہور میں",["کراچی میں","اسلام آباد میں","ڈھاکہ میں"]),
("First Prime Minister of Pakistan was","Liaquat Ali Khan",["Quaid-e-Azam","Ayub Khan","Bhutto"],"پاکستان کے پہلے وزیراعظم تھے","لیاقت علی خان",["قائداعظم","ایوب خان","بھٹو"]),
("National anthem of Pakistan was written by","Hafeez Jalandhari",["Allama Iqbal","Faiz Ahmad Faiz","Ahmad Nadeem Qasmi"],"پاکستان کا قومی ترانہ لکھا","حفیظ جالندھری نے",["علامہ اقبال نے","فیض احمد فیض نے","احمد ندیم قاسمی نے"]),
("Pakistan became a republic on","23 March 1956",["14 August 1947","23 March 1940","16 December 1971"],"پاکستان جمہوریہ بنا","23 مارچ 1956 کو",["14 اگست 1947 کو","23 مارچ 1940 کو","16 دسمبر 1971 کو"]),
("Largest city of Pakistan is","Karachi",["Lahore","Faisalabad","Rawalpindi"],"پاکستان کا سب سے بڑا شہر ہے","کراچی",["لاہور","فیصل آباد","راولپنڈی"]),
("National game of Pakistan is","field hockey",["cricket","football","squash"],"پاکستان کا قومی کھیل ہے","فیلڈ ہاکی",["کرکٹ","فٹ بال","اسکواش"]),
("Constitution of Pakistan (current) was made in","1973",["1956","1962","1947"],"پاکستان کا موجودہ آئین بنا","1973 میں",["1956 میں","1962 میں","1947 میں"]),
("Indus Water Treaty was signed in","1960",["1947","1971","1980"],"سندھ طاس معاہدہ ہوا","1960 میں",["1947 میں","1971 میں","1980 میں"]),
("National flower of Pakistan is","jasmine",["rose","tulip","sunflower"],"پاکستان کا قومی پھول ہے","چنبیلی",["گلاب","ٹیولپ","سورج مکھی"]),
("Capital of Punjab is","Lahore",["Multan","Faisalabad","Rawalpindi"],"پنجاب کا دارالحکومت ہے","لاہور",["ملتان","فیصل آباد","راولپنڈی"])],
"General Science":[
("Water boils at","100°C",["0°C","50°C","200°C"],"پانی ابلتا ہے","100°C پر",["0°C پر","50°C پر","200°C پر"]),
("Plants need sunlight for","photosynthesis",["sleep","movement only","colour only"],"پودوں کو دھوپ چاہیے","ضیائی تالیف کے لیے",["نیند کے لیے","صرف حرکت کے لیے","صرف رنگ کے لیے"]),
("Force that pulls objects to Earth is","gravity",["friction","magnetism","pressure"],"اشیاء کو زمین کی طرف کھینچنے والی قوت ہے","کشش ثقل",["رگڑ","مقناطیسیت","دباؤ"]),
("Unit of electric current is","ampere",["volt","ohm","watt"],"برقی کرنٹ کی اکائی ہے","ایمپیئر",["وولٹ","اوہم","واٹ"]),
("Human body temperature is about","37°C",["25°C","50°C","100°C"],"انسانی جسم کا درجہ حرارت تقریباً ہے","37°C",["25°C","50°C","100°C"]),
("Sound travels fastest in","solids",["vacuum","air","water"],"آواز سب سے تیز سفر کرتی ہے","ٹھوس میں",["خلا میں","ہوا میں","پانی میں"]),
("Clean water prevents","many diseases",["hunger only","cold only","sleep"],"صاف پانی بچاتا ہے","بہت سی بیماریوں سے",["صرف بھوک سے","صرف سردی سے","نیند سے"]),
("Earth revolves around","Sun",["Moon","Mars","Jupiter"],"زمین گردش کرتی ہے","سورج کے گرد",["چاند کے گرد","مریخ کے گرد","مشتری کے گرد"]),
("Ice melts into","water",["steam directly always","salt","oil"],"برف پگھل کر بنتی ہے","پانی",["ہمیشہ براہ راست بھاپ","نمک","تیل"]),
("Balanced diet keeps us","healthy",["weak","sick","tired always"],"متوازن غذا ہمیں رکھتی ہے","صحت مند",["کمزور","بیمار","ہمیشہ تھکا ہوا"])],
}
BANKS["Computer Science"]=BANKS["Computer"]+[
("Software means","programs",["hardware parts","monitor","cables"],"سافٹ ویئر کا مطلب ہے","پروگرام",["ہارڈویئر حصے","مانیٹر","تاریں"]),
("Operating system example is","Windows",["MS Paint only","keyboard","printer"],"آپریٹنگ سسٹم کی مثال ہے","ونڈوز",["صرف ایم ایس پینٹ","کی بورڈ","پرنٹر"])]

def make_chapter(cls,subj,ch,ci):
    bank=BANKS[subj]; mcqs=[]
    for i in range(10):
        q,a,w,qu,au,wu=bank[(ci*3+i)%len(bank)]
        opts=w+[a]; random.shuffle(opts)
        # urdu options in same order as english options
        mapping=dict(zip([a]+w,[au]+wu))
        ou=[mapping[o] for o in opts]
        mcqs.append({"q":f"Class {cls} {subj} ({ch}): {q}","o":opts,"a":opts.index(a),
                     "qu":f"جماعت {cls} {subj} ({ch}): {qu}","ou":ou})
    return {"ch":ch,"mcqs":mcqs,"written":[f"Write two important points from '{ch}'. / '{ch}' کے دو اہم نکات لکھیں۔",
                                            f"Explain '{ch}' in your own words. / '{ch}' کی وضاحت اپنے الفاظ میں لکھیں۔"]}

PLAN={
 "5":["Science","Maths","English","Urdu","Social Studies","Islamiat","Computer"],
 "6":["Science","Maths","English","Urdu","Computer Science","Islamiat","Tarjuma-tul-Quran","History","Geography","Arabic","Home Economics","Agriculture"],
 "7":["Science","Maths","English","Urdu","Computer Science","Islamiat","Tarjuma-tul-Quran","History","Geography","Arabic","Home Economics","Agriculture"],
 "8":["Science","Maths","English","Urdu"],
 "9":["English","Urdu","Maths","Physics","Chemistry","Biology","Computer Science","Islamiat","Tarjuma-tul-Quran","General Science"],
 "10":["English","Urdu","Maths","Physics","Chemistry","Biology","Computer Science","Pakistan Studies","Tarjuma-tul-Quran","General Science"],
}
for cls,subjects in PLAN.items():
    old=data.get(cls,{})
    new={}
    for subj in subjects:
        if subj in old:
            new[subj]=old[subj]
        else:
            new[subj]=[make_chapter(cls,subj,ch,i) for i,ch in enumerate(CHAPTERS[subj])]
    data[cls]=new

json.dump(data,open('data.json','w'),ensure_ascii=False)
for c in sorted(data,key=int):
    print(c, {k:len(v) for k,v in data[c].items()})
print('chapters',sum(len(v) for c in data.values() for v in c.values()),
      'mcqs',sum(len(ch['mcqs']) for c in data.values() for v in c.values() for ch in v))
assert list(data['8'].keys())==["Science","Maths","English","Urdu"], data['8'].keys()

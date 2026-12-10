# Expandable tap-to-open topic cards: teacher-to-student style.
def _c(title, body):
    return f'<details class="card"><summary>👆 {title}</summary><div>{body}</div></details>'
def _b(explain, qs, remember, trap):
    return (f'<p><b>Samjho / Understand:</b> {explain}</p>'
            f'<p><b>Likely exam questions:</b> {qs}</p>'
            f'<p><b>Remember:</b> {remember}</p><p><b>Trap:</b> {trap}</p>')
CARDS_EN={
"history":"<h3>Tap a topic to open — teacher style</h3>"+''.join([
_c("Indus Valley cities",_b("First planned cities, about 2500 BCE. Drains, streets in grid, Great Bath at Mohenjo-daro, granary at Harappa, dockyard at Lothal, water tanks at Dholavira. Script not yet deciphered.","Great Bath where? Dockyard where? Which site for water management?","Bath-Mohenjo, Grain-Harappa, Ship-Lothal, Water-Dholavira.","Lothal is in Gujarat, not on Indus river itself.")),
_c("Buddha life places",_b("Four places in order: Lumbini birth, Bodh Gaya enlightenment, Sarnath first sermon, Kushinagar death. Mahavira taught Jain ahimsa in same century.","First sermon where? Enlightenment where?","Born-Lumbini, Light-Bodh Gaya, Teach-Sarnath, End-Kushinagar.","Sarnath is sermon, Bodh Gaya is enlightenment — do not swap.")),
_c("Ashoka and dhamma",_b("Maurya emperor Ashoka fought Kalinga war 261 BCE, saw suffering, gave up conquest, spread dhamma: tolerance, welfare, respect for all religions.","Kalinga war year? Dhamma means? Arthashastra author?","261 BCE war, then peace. Kautilya-Arthashastra.","Dhamma is not a new religion, it is a code of conduct.")),
_c("Gupta golden age",_b("Gold coins, trade, art, science grew. Kalidasa poet, Aryabhata mathematician, Samudragupta and Chandragupta II kings.","Gold coins show what? Kalidasa in whose age?","Gold = Gupta golden.","Banabhatta is Harsha age, not Gupta.")),
_c("Delhi Sultanate rulers",_b("Aibak first Sultan, Iltutmish iqta system, Alauddin market price control, Muhammad Tughlaq experiments, Firoz Shah welfare.","Market control by whom? Iqta by whom?","Alauddin-market, Tughlaq-experiments.","Sher Shah is not Sultanate, he is Sur empire before Akbar.")),
_c("Mughals date line",_b("1526 Panipat Babur beats Ibrahim Lodi. Akbar tolerance and mansabdari. Shah Jahan Taj Mahal. Aurangzeb largest empire.","Panipat 1526 between whom? Sulh-i-kul whose policy?","1526 Babur, Akbar tolerance, Shah Jahan Taj.","First Panipat 1526, second 1556, third 1761 — year decides.")),
_c("Bhakti and Sufi",_b("Devotion and love, equality, formless God. Kabir, Mirabai, Guru Nanak. Sufi khanqah is hospice/teaching centre, dargah tomb, sama music.","Kabir stressed what? Khanqah was what?","Kabir-equality-formless.","Khanqah is not market or fort.")),
_c("Freedom struggle dates",_b("1857 Meerut revolt, 1885 Congress, 1905 Bengal partition, 1919 Jallianwala, 1920 Non-cooperation, 1930 Dandi, 1942 Quit India, 1947 Independence.","Dandi year? Quit India year? 1857 began where?","1857-1885-1905-1919-1920-1930-1942-1947 read aloud.","Salt March 1930, Quit India 1942 — common swap trap.")),
]),
"constitution":"<h3>Tap a topic to open</h3>"+''.join([
_c("Rights vs Directive Principles",_b("Rights Articles 12-35, court can protect. Directive Principles 36-51, advice to government, court cannot force.","DPSP justiciable or not? Rights articles?","Rights-court yes, Directive-court no.","51A is duties, not rights.")),
_c("Amendments",_b("42nd 1976 duties, 61st 1988 voting age 18, 73rd Panchayat, 74th Municipality, 86th 2002 education 21A, 101st GST.","Voting age amendment? Panchayat amendment?","73 village, 74 city.","73rd Panchayat, 74th Municipality — do not swap.")),
_c("Emergency articles",_b("National 352, State 356, Financial 360. Amendment process 368.","National emergency article?","352-356-360 increasing.","368 is amendment, not emergency.")),
]),
"geography":"<h3>Tap a topic to open</h3>"+''.join([
_c("Monsoon",_b("Southwest monsoon June-September brings most rain. Northeast Oct-Nov rains Tamil Nadu.","SW monsoon months? Tamil Nadu rain season?","June-September main rain.","Oct-Nov is retreating/NE, not main SW.")),
_c("Soil and crops",_b("Alluvial river deposits, black soil cotton, red soil iron. Kharif monsoon, Rabi winter, Zaid summer, Jhum Northeast shifting.","Black soil best for? Rabi sown when?","Black-cotton, Rabi-winter.","Jhum is Northeast, Podu is Andhra region name.")),
_c("Earth and atmosphere",_b("Core iron-nickel. Troposphere weather, stratosphere ozone, mesosphere meteors.","Ozone layer? Core made of?","Stratosphere-ozone.","Weather is troposphere, not stratosphere.")),
]),
"cdp":"<h3>Tap a topic to open</h3>"+''.join([
_c("Piaget stages",_b("0-2 sensorimotor, 2-7 pre-operational, 7-11 concrete, 11+ formal abstract thinking.","12-year-old abstract reasoning stage?","11+ formal.","Concrete needs real objects, formal does not.")),
_c("Vygotsky ZPD and scaffolding",_b("ZPD: do with guidance of more knowledgeable other. Scaffolding: temporary support withdrawn gradually.","ZPD means? Scaffolding example?","Help today, independent tomorrow.","Scaffolding is not giving ready answers.")),
_c("Inclusive classroom",_b("All learn together in regular class with support. Diversity is resource. Formative assessment feedback during teaching.","Inclusive means? Diversity treated as?","Together with support.","Separate school is segregation, not inclusion.")),
]),
}
CARDS_HI={
"history":"<h3>विषय पर टैप करें — शिक्षक की तरह समझें</h3>"+''.join([
_c("सिंधु घाटी नगर",_b("पहले योजनाबद्ध नगर, लगभग 2500 ईसा पूर्व। मोहनजोदड़ो विशाल स्नानागार, हड़प्पा अन्नागार, लोथल गोदीबाड़ा, धोलावीरा जल भंडारण। लिपि अभी पढ़ी नहीं गई।","विशाल स्नानागार कहाँ? गोदीबाड़ा कहाँ?","स्नान-मोहनजोदड़ो, अन्न-हड़प्पा, जहाज़-लोथल।","लोथल गुजरात में है।")),
_c("बुद्ध के जीवन स्थान",_b("क्रम: लुंबिनी जन्म, बोधगया ज्ञान, सारनाथ पहला उपदेश, कुशीनगर मृत्यु। महावीर ने जैन अहिंसा सिखाई।","पहला उपदेश कहाँ? ज्ञान कहाँ?","जन्म-लुंबिनी, ज्ञान-बोधगया, उपदेश-सारनाथ, अंत-कुशीनगर।","सारनाथ उपदेश, बोधगया ज्ञान — बदलें नहीं।")),
_c("अशोक और धम्म",_b("अशोक ने 261 ईसा पूर्व कलिंग युद्ध जीता, दुख देखा, विजय छोड़ी, धम्म फैलाया: सहिष्णुता और कल्याण।","कलिंग युद्ध वर्ष? धम्म का अर्थ? अर्थशास्त्र लेखक?","261 युद्ध, फिर शांति। कौटिल्य-अर्थशास्त्र।","धम्म नया धर्म नहीं, आचरण संहिता है।")),
_c("गुप्त स्वर्ण युग",_b("सोने के सिक्के, व्यापार, कला, विज्ञान बढ़े। कालिदास कवि, आर्यभट्ट गणितज्ञ।","सोने के सिक्के क्या दिखाते हैं?","सोना = गुप्त स्वर्ण।","बाणभट्ट हर्ष काल के हैं, गुप्त नहीं।")),
_c("दिल्ली सल्तनत शासक",_b("ऐबक पहला सुल्तान, इल्तुतमिश इक्ता, अलाउद्दीन बाज़ार नियंत्रण, मुहम्मद तुगलक प्रयोग, फिरोज़ शाह कल्याण।","बाज़ार नियंत्रण किसने? इक्ता किसने?","अलाउद्दीन-बाज़ार, तुगलक-प्रयोग।","शेर शाह सल्तनत नहीं, सूर साम्राज्य है।")),
_c("मुगल तिथि रेखा",_b("1526 पानीपत बाबर ने इब्राहिम लोदी को हराया। अकबर सहिष्णुता, शाहजहाँ ताजमहल, औरंगज़ेब सबसे बड़ा साम्राज्य।","पानीपत 1526 किनके बीच? सुलह-ए-कुल किसकी?","1526 बाबर, अकबर सहिष्णुता, शाहजहाँ ताज।","पहला पानीपत 1526, दूसरा 1556, तीसरा 1761।")),
_c("भक्ति और सूफ़ी",_b("भक्ति, समानता, निराकार ईश्वर। कबीर, मीराबाई, गुरु नानक। खानकाह आश्रम/शिक्षा केंद्र, दरगाह मकबरा, समा संगीत।","कबीर ने क्या कहा? खानकाह क्या था?","कबीर-समानता-निराकार।","खानकाह बाज़ार या किला नहीं।")),
_c("स्वतंत्रता तिथियाँ",_b("1857 मेरठ, 1885 कांग्रेस, 1905 बंगाल विभाजन, 1919 जलियाँवाला, 1920 असहयोग, 1930 दांडी, 1942 भारत छोड़ो, 1947 स्वतंत्रता।","दांडी वर्ष? भारत छोड़ो वर्ष? 1857 कहाँ शुरू?","1857-1885-1905-1919-1920-1930-1942-1947 बोलकर पढ़ें।","नमक मार्च 1930, भारत छोड़ो 1942।")),
]),
"constitution":"<h3>विषय पर टैप करें</h3>"+''.join([
_c("अधिकार बनाम निर्देशक तत्व",_b("अधिकार अनुच्छेद 12-35, न्यायालय रक्षा कर सकता है। निर्देशक 36-51, सरकार को सलाह, न्यायालय बाध्य नहीं कर सकता।","DPSP न्यायोचित है या नहीं?","अधिकार-न्यायालय हाँ, निर्देशक-न्यायालय नहीं।","51A कर्तव्य है, अधिकार नहीं।")),
_c("संशोधन",_b("42वाँ 1976 कर्तव्य, 61वाँ 1988 मतदान आयु 18, 73वाँ पंचायत, 74वाँ नगरपालिका, 86वाँ शिक्षा, 101वाँ GST।","मतदान आयु संशोधन? पंचायत संशोधन?","73 गाँव, 74 शहर।","73 पंचायत, 74 नगरपालिका बदलें नहीं।")),
_c("आपातकाल अनुच्छेद",_b("राष्ट्रीय 352, राज्य 356, वित्तीय 360। संशोधन प्रक्रिया 368।","राष्ट्रीय आपातकाल अनुच्छेद?","352-356-360।","368 संशोधन है, आपातकाल नहीं।")),
]),
"geography":"<h3>विषय पर टैप करें</h3>"+''.join([
_c("मानसून",_b("दक्षिण-पश्चिम मानसून जून-सितंबर सबसे अधिक वर्षा। उत्तर-पूर्व अक्टूबर-नवंबर तमिलनाडु वर्षा।","दक्षिण-पश्चिम मानसून महीने?","जून-सितंबर मुख्य वर्षा।","अक्टूबर-नवंबर मुख्य मानसून नहीं।")),
_c("मिट्टी और फसल",_b("जलोढ़ नदी निक्षेप, काली मिट्टी कपास, लाल मिट्टी लोहा। खरीफ मानसून, रबी सर्दी, ज़ायद गर्मी, झूम पूर्वोत्तर।","काली मिट्टी किसके लिए? रबी कब बोई जाती?","काली-कपास, रबी-सर्दी।","झूम पूर्वोत्तर में है।")),
_c("पृथ्वी और वायुमंडल",_b("क्रोड लोहा-निकेल। क्षोभमंडल मौसम, समतापमंडल ओज़ोन, मध्यमंडल उल्काएँ।","ओज़ोन परत? क्रोड किससे बना?","समतापमंडल-ओज़ोन।","मौसम क्षोभमंडल में होता है।")),
]),
"cdp":"<h3>विषय पर टैप करें</h3>"+''.join([
_c("पियाजे चरण",_b("0-2 संवेदी-पेशीय, 2-7 पूर्व-संक्रियात्मक, 7-11 मूर्त, 11+ औपचारिक अमूर्त सोच।","12 वर्ष अमूर्त तर्क चरण?","11+ औपचारिक।","मूर्त को वास्तविक वस्तु चाहिए।")),
_c("वायगोत्सकी ZPD और स्कैफोल्डिंग",_b("ZPD: अधिक जानकार व्यक्ति के मार्गदर्शन से कार्य। स्कैफोल्डिंग: अस्थायी सहारा धीरे-धीरे हटाया जाए।","ZPD अर्थ? स्कैफोल्डिंग उदाहरण?","आज सहायता, कल स्वतंत्र।","तैयार उत्तर देना स्कैफोल्डिंग नहीं।")),
_c("समावेशी कक्षा",_b("सब नियमित कक्षा में सहायता के साथ सीखें। विविधता संसाधन है। रचनात्मक मूल्यांकन पढ़ाई के दौरान प्रतिपुष्टि।","समावेशी अर्थ? विविधता कैसी?","सहायता के साथ साथ।","अलग विद्यालय समावेश नहीं।")),
]),
}

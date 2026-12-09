# -*- coding: utf-8 -*-
# Bilingual (English default + Hindi) static site generator for Navodaya Swasthya Vidya Foundation
import html
NAME_EN="Navodaya Swasthya Vidya Foundation"; NAME_HI="नवोदय स्वास्थ्य विद्या फाउंडेशन"
PH="9294849030"; WA="9424983461"; MAIL="dpngo2026@gmail.com"
FB="https://www.facebook.com/share/18sXF3WXG4/"
YT="https://youtube.com/@navodayswasthyavidyafoundation"
IG="https://www.instagram.com/dppandey516"
WG="https://chat.whatsapp.com/EQArVfRKVxmIJ1JtDTjvsv?s=sh&p=a&iam=2"
ADDR_EN="Office address will be updated here"; ADDR_HI="कार्यालय का पता यहाँ जोड़ा जाएगा"

def T(en,hi): return '<span class="en">'+en+'</span><span class="hi">'+hi+'</span>'
def ic(n,b=False): return '<i class="fa-'+('brands' if b else 'solid')+' fa-'+n+'"></i>'
def PHd(en,hi): return 'placeholder="'+en+'" data-ph-en="'+en+'" data-ph-hi="'+hi+'"'
def OPT(en,hi): return '<option data-en="'+en+'" data-hi="'+hi+'">'+en+'</option>'

# ---------- navigation ----------
NAV=[("index.html","Home","होम","house"),
("about.html","About Us","हमारे बारे में","circle-info"),
("objectives.html","Objectives","उद्देश्य","bullseye"),
("activities.html","Activities","गतिविधियाँ","hand-holding-heart"),
("team.html","Our Team","हमारी टीम","users"),
("gallery.html","Gallery","गैलरी","images",[("gallery.html","Photo Gallery","फोटो गैलरी","camera"),("videos.html","Videos","वीडियो","circle-play")]),
("donate.html","Donate","दान करें","hand-holding-dollar"),
("member-apply.html","Become a Member","सदस्य बनें","user-plus"),
("idcard.html","ID Card","ID Card","id-card"),
("documents.html","Documents","दस्तावेज़","file-lines"),
("contact.html","Contact","संपर्क","phone-volume")]
def nav(cur):
    o=""
    for n in NAV:
        sub=""
        if len(n)>4: sub="<ul>"+"".join('<li><a href="%s">%s %s</a></li>'%(h,ic(c),T(e,hi)) for h,e,hi,c in n[4])+"</ul>"
        o+='<li><a href="%s" class="%s">%s %s</a>%s</li>'%(n[0],"on" if n[0]==cur else "",ic(n[3]),T(n[1],n[2]),sub)
    return o

def page(f,t_en,t_hi,body):
    return '''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<script>try{document.documentElement.lang=localStorage.getItem('lang')||'en'}catch(e){}</script>
<title data-en="%(te)s | %(ne)s" data-hi="%(th)s | %(nh)s">%(te)s | %(ne)s</title>
<meta name="description" content="%(ne)s - Health, Education, Better Tomorrow. Together for a Healthy &amp; Educated Society.">
<link rel="icon" href="img/favicon.png"><link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600;700&family=Noto+Sans+Devanagari:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="fa/css/all.min.css">
<link rel="stylesheet" href="style.css"></head><body>
<div class="top"><div class="wrap"><div class="soc"><a class="fb" href="%(FB)s" target="_blank" title="Facebook">%(i_fb)s</a><a class="ig" href="%(IG)s" target="_blank" title="Instagram">%(i_ig)s</a><a class="yt" href="%(YT)s" target="_blank" title="YouTube">%(i_yt)s</a><a class="wg" href="%(WG)s" target="_blank" title="WhatsApp Group">%(i_wa)s</a></div>
<a class="nbtn" href="index.html#news">%(i_bolt)s%(t_news)s</a>
<div class="tick"><div class="tk">%(t_tick)s</div></div>
<a class="ph" href="tel:+91%(PH)s">%(i_ph)s<span>+91 %(PH)s</span></a>
<div class="lang" title="Language / भाषा">%(i_globe)s<select id="lang" aria-label="Select language"><option value="en">English</option><option value="hi">हिन्दी</option></select></div></div></div>
<header class="head"><div class="wrap"><a class="brand" href="index.html"><img src="img/logo.png" alt="%(ne)s logo"><span><b>%(t_name)s</b><small>%(t_tag)s</small></span></a><a class="btn" href="donate.html">%(i_heart)s%(t_don)s</a></div></header>
<nav><div class="wrap"><button class="burger" aria-label="menu">%(i_bars)s</button><ul>%(nav)s</ul></div></nav>
%(body)s
<footer><div class="wrap"><div class="fg"><div><div class="fb"><img src="img/logo.png" alt="logo"><h4 style="margin:0;padding:0">%(t_name)s</h4></div><p>%(t_fdesc)s</p><div class="soc" style="margin-top:12px"><a class="fb" href="%(FB)s" target="_blank">%(i_fb)s</a><a class="ig" href="%(IG)s" target="_blank">%(i_ig)s</a><a class="yt" href="%(YT)s" target="_blank">%(i_yt)s</a><a class="wg" href="%(WG)s" target="_blank">%(i_wa)s</a></div></div>
<div><h4>%(t_useful)s</h4><ul>%(l1)s</ul></div>
<div><h4>%(t_quick)s</h4><ul>%(l2)s</ul></div>
<div><h4>%(t_cont)s</h4><p>%(i_pin)s%(t_addr)s</p><p>%(i_ph)s<a href="tel:+91%(PH)s">%(PH)s</a></p><p>%(i_wa)s<a href="https://wa.me/91%(WA)s">%(WA)s (WhatsApp)</a></p><p>%(i_mail)s<a href="mailto:%(MAIL)s">%(MAIL)s</a></p><a class="btn" style="margin-top:8px" href="donate.html">%(i_heart)s%(t_don)s</a></div></div>
<div class="cp">Copyright © 2026, All Rights Reserved &nbsp;|&nbsp; %(ne)s</div></div></footer>
<div class="fl"><button class="up" aria-label="Top">%(i_up)s</button><a class="w" href="https://wa.me/91%(WA)s?text=Hello,%%20I%%20would%%20like%%20to%%20know%%20more%%20about%%20Navodaya%%20Swasthya%%20Vidya%%20Foundation" target="_blank" title="WhatsApp">%(i_wa)s</a><a class="c" href="tel:+91%(PH)s" title="Call">%(i_ph)s</a></div>
<div class="lb"><button class="x" aria-label="Close">%(i_x)s</button><button class="lp" aria-label="Prev">%(i_l)s</button><img alt=""><button class="ln" aria-label="Next">%(i_r)s</button><div class="ct"></div></div>
<script src="main.js"></script></body></html>''' % dict(
    te=t_en,th=t_hi,ne=NAME_EN,nh=NAME_HI,FB=FB,IG=IG,YT=YT,WG=WG,PH=PH,WA=WA,MAIL=MAIL,
    i_fb=ic("facebook-f",1),i_ig=ic("instagram",1),i_yt=ic("youtube",1),i_wa=ic("whatsapp",1),i_bolt=ic("bolt"),i_ph=ic("phone"),i_globe=ic("globe"),i_heart=ic("heart"),i_bars=ic("bars"),i_pin=ic("location-dot"),i_mail=ic("envelope"),i_up=ic("arrow-up"),i_x=ic("xmark"),i_l=ic("chevron-left"),i_r=ic("chevron-right"),
    t_news=T("News &amp; Updates","समाचार व अपडेट"),
    t_tick=T("Health • Education • Better Tomorrow — Join "+NAME_EN+" and become an angel of Navodaya! • Contact: "+WA+" (WhatsApp) • Serving humanity is the greatest religion!","स्वास्थ्य • शिक्षा • बेहतर कल — "+NAME_HI+" से जुड़ें और नवोदय के देवदूत बनें! • संपर्क: "+WA+" (WhatsApp) • मानव सेवा ही सबसे बड़ा धर्म है!"),
    t_name=T(NAME_EN,NAME_HI),t_tag=T("Health • Education • Better Tomorrow","स्वास्थ्य • शिक्षा • बेहतर कल"),
    t_don=T("Donate <span>Us</span>","दान करें"),
    t_fdesc=T("Together for a healthy and educated society. Let us build a healthy, educated and empowered community, hand in hand.","स्वस्थ और शिक्षित समाज के लिए, साथ मिलकर। आइए, मिलकर बनाएं एक स्वस्थ, शिक्षित और सशक्त समाज।"),
    t_useful=T("Useful Links","उपयोगी लिंक"),t_quick=T("Quick Links","क्विक लिंक"),t_cont=T("Contact Us","संपर्क करें"),
    t_addr=T(ADDR_EN,ADDR_HI),
    l1="".join('<li><a href="%s">%s%s</a></li>'%(h,ic("chevron-right"),T(e,hi)) for h,e,hi in [("index.html","Home","होम"),("about.html","About Us","हमारे बारे में"),("objectives.html","Objectives","उद्देश्य"),("activities.html","Activities","गतिविधियाँ"),("team.html","Our Team","हमारी टीम")]),
    l2="".join('<li><a href="%s">%s%s</a></li>'%(h,ic("chevron-right"),T(e,hi)) for h,e,hi in [("gallery.html","Photo Gallery","फोटो गैलरी"),("videos.html","Videos","वीडियो"),("member-apply.html","Become a Member","सदस्य बनें"),("idcard.html","ID Card","ID Card"),("documents.html","Documents","दस्तावेज़")]),
    nav=nav(f),body=body)

# ---------- building blocks ----------
def ttl(en,hi,se=None,sh=None):
    s='<p>'+T(se,sh)+'</p>' if se else ''
    return '<div class="ttl rv"><h2>'+T(en,hi)+'</h2>'+s+'</div>'
def hdr(en,hi,icon,se=None,sh=None):
    return '<div class="pg"><div class="wrap">'+ic(icon).replace('<i ','<i class="big ',1).replace('class="big class="','class="big ')+'<h1>'+T(en,hi)+'</h1><div class="bc"><a href="index.html">'+T("Home","होम")+'</a> &nbsp;›&nbsp; '+T(en,hi)+'</div></div></div>'
def sect(inner,cls=""): return '<section class="%s"><div class="wrap">%s</div></section>'%(cls,inner)
def card(icon,en,hi,de,dh,col="",link=None):
    lk='<span class="lk">'+T("Learn more","और जानें")+' '+ic("arrow-right")+'</span>' if link else ''
    inner='<div class="ico %s">%s</div><h3>%s</h3><p>%s</p>%s'%(col,ic(icon),T(en,hi),T(de,dh),lk)
    if link: return '<a class="card pcard rv" href="%s">%s</a>'%(link,inner)
    return '<div class="card pcard rv">%s</div>'%inner
def fit(src,alt=""): return '<div class="fit" style="--bg:url(%s)"><img loading="lazy" src="%s" alt="%s"></div>'%(src,src,alt)

IMGS=["img/b%d.jpg"%i for i in range(1,11)]
ALT=["Navodaya Vidya Foundation banner","Blanket distribution programme","Seva, Shiksha, Sanskar banner","Our key objectives","President and Treasurer","Foundation message banner","Navodaya Veer Vahini","Together for a better tomorrow","NGO banner with children","Navodaya Veer Vahini seva dal"]

# ---------- reusable sections ----------
def s_focus():
    c=[("heart-pulse","Health Services","स्वास्थ्य सेवा","Free health camps and medical awareness programmes for families in need.","जरूरतमंद परिवारों के लिए निःशुल्क स्वास्थ्य शिविर एवं चिकित्सा जागरूकता कार्यक्रम।","g"),
       ("graduation-cap","Education Support","शिक्षा सहयोग","Scholarships, study help and guidance for deserving students.","होनहार विद्यार्थियों के लिए छात्रवृत्ति, पढ़ाई में सहयोग और मार्गदर्शन।",""),
       ("sun","Better Tomorrow","बेहतर कल","Skill training, jobs guidance and social awareness for a brighter future.","उज्ज्वल भविष्य के लिए कौशल प्रशिक्षण, रोजगार मार्गदर्शन और सामाजिक जागरूकता।","o"),
       ("utensils","Food &amp; Warmth","भोजन एवं कंबल","Food and blanket distribution for the poor and helpless.","गरीब एवं असहाय लोगों के लिए भोजन एवं कंबल वितरण।","o"),
       ("child-reaching","Child Welfare","बाल कल्याण","Care and support for orphaned and underprivileged children.","अनाथ एवं बेसहारा बच्चों की देखभाल और सहयोग।",""),
       ("seedling","Environment &amp; Cow Seva","पर्यावरण एवं गौ सेवा","Protecting cows, animals, trees and nature.","गाय, पशु, पेड़ और प्रकृति का संरक्षण।","g")]
    return sect(ttl("What We Do","हम क्या करते हैं","Three pillars guide all our work — Health, Education and a Better Tomorrow.","हमारे सभी कार्य तीन स्तंभों पर आधारित हैं — स्वास्थ्य, शिक्षा और बेहतर कल।")+'<div class="grid g3">'+"".join(card(i,e,h,d,dh,col,"objectives.html") for i,e,h,d,dh,col in c)+'</div>',"alt")
def s_impact():
    # NOTE: edit these numbers to your real figures
    st=[("hand-holding-heart",500,"Beneficiaries","लाभार्थी"),("users",100,"Members","सदस्य"),("calendar-check",25,"Programmes","कार्यक्रम"),("bullseye",10,"Objectives","उद्देश्य")]
    return sect(ttl("Our Impact","हमारा प्रभाव","Small steps, big difference — every life we touch matters.","छोटे कदम, बड़ा बदलाव — हर जीवन जो हम छूते हैं, मायने रखता है.")+'<div class="stats">'+"".join('<div class="rv">%s<b data-n="%d">0</b>%s</div>'%(ic(i),n,T(e,h)) for i,n,e,h in st)+'</div>',"navy")
def s_help():
    c=[("hand-holding-dollar","Donate","दान करें","Your contribution feeds, teaches and heals.","आपका योगदान भोजन, शिक्षा और उपचार बनता है।","donate.html","o"),
       ("user-plus","Become a Member","सदस्य बनें","Join our family and be part of the change.","हमारे परिवार से जुड़ें और बदलाव का हिस्सा बनें।","member-apply.html",""),
       ("people-carry-box","Volunteer","स्वयंसेवक बनें","Join Navodaya Veer Vahini seva dal.","नवोदय वीर वाहिनी सेवा दल से जुड़ें।",WG,"g"),
       ("share-nodes","Spread the Word","संदेश फैलाएँ","Share our mission with friends and family.","हमारा संदेश दोस्तों और परिवार तक पहुँचाएँ।","https://wa.me/?text=Join%20Navodaya%20Swasthya%20Vidya%20Foundation%20-%20Health%2C%20Education%2C%20Better%20Tomorrow","r")]
    out=""
    for i,e,h,d,dh,l,col in c:
        tg=' target="_blank"' if l.startswith("http") else ''
        out+='<a class="card pcard rv" href="%s"%s><div class="ico %s">%s</div><h3>%s</h3><p>%s</p><span class="lk">%s %s</span></a>'%(l,tg,col,ic(i),T(e,h),T(d,dh),T("Get started","शुरू करें"),ic("arrow-right"))
    return sect(ttl("How You Can Help","आप कैसे मदद कर सकते हैं","Everyone can contribute — choose the way that suits you.","हर कोई योगदान दे सकता है — अपने अनुसार तरीका चुनें।")+'<div class="grid g4">'+out+'</div>')
def s_steps():
    c=[("magnifying-glass-location","Identify Need","जरूरत की पहचान","We find families and individuals who need help the most.","हम उन परिवारों और लोगों की पहचान करते हैं जिन्हें सबसे अधिक मदद चाहिए।",""),
       ("clipboard-list","Plan &amp; Mobilise","योजना एवं तैयारी","Volunteers and resources are organised for the programme.","कार्यक्रम के लिए स्वयंसेवक और संसाधन जुटाए जाते हैं।","g"),
       ("hand-holding-heart","Deliver Help","सहायता पहुँचाना","Food, blankets, health camps and education support reach people.","भोजन, कंबल, स्वास्थ्य शिविर और शिक्षा सहयोग लोगों तक पहुँचता है।","o"),
       ("chart-line","Follow Up","निरंतर सहयोग","We stay connected and keep supporting the community.","हम जुड़े रहते हैं और समाज को निरंतर सहयोग देते हैं।","")]
    return sect(ttl("How We Work","हम कैसे काम करते हैं")+'<div class="steps">'+"".join('<div class="step rv"><div class="ico %s">%s</div><h3>%s</h3><p>%s</p></div>'%(col,ic(i),T(e,h),T(d,dh)) for i,e,h,d,dh,col in c)+'</div>',"alt")
FAQS=[("What is "+NAME_EN+"?","नवोदय स्वास्थ्य विद्या फाउंडेशन क्या है?","We are a social organisation working for health, education and a better tomorrow — helping poor, helpless and needy people through service, education and values.","हम एक सामाजिक संस्था हैं जो स्वास्थ्य, शिक्षा और बेहतर कल के लिए कार्य करती है — सेवा, शिक्षा और संस्कार के माध्यम से गरीब, असहाय और जरूरतमंद लोगों की मदद करती है।"),
("How can I donate?","मैं दान कैसे कर सकता/सकती हूँ?","Open the Donate page, choose an amount and send the details on WhatsApp, or use the bank / UPI details given there. Please share the payment screenshot on WhatsApp "+WA+".","दान पृष्ठ खोलें, राशि चुनें और WhatsApp पर जानकारी भेजें, या वहाँ दिए बैंक/UPI विवरण का उपयोग करें। भुगतान का स्क्रीनशॉट WhatsApp "+WA+" पर भेजें।"),
("How do I become a member?","मैं सदस्य कैसे बन सकता/सकती हूँ?","Fill the Member Apply form. Your application is sent to our team on WhatsApp and we will contact you.","सदस्य आवेदन फ़ॉर्म भरें। आपका आवेदन WhatsApp पर हमारी टीम को भेजा जाएगा और हम आपसे संपर्क करेंगे।"),
("How can I volunteer?","मैं स्वयंसेवक कैसे बन सकता/सकती हूँ?","Join our WhatsApp group or Navodaya Veer Vahini seva dal. Our team will guide you about upcoming programmes.","हमारे WhatsApp ग्रुप या नवोदय वीर वाहिनी सेवा दल से जुड़ें। हमारी टीम आपको आगामी कार्यक्रमों की जानकारी देगी।"),
("How do I get my ID card?","मुझे अपना ID Card कैसे मिलेगा?","After your membership is approved, request your ID card from the ID Card page using your Member ID and registered mobile number.","सदस्यता स्वीकृत होने के बाद ID Card पृष्ठ पर अपना Member ID और रजिस्टर्ड मोबाइल नंबर देकर ID Card मँगवाएँ।")]
def s_faq(idx=None):
    L=FAQS if idx is None else [FAQS[i] for i in idx]
    return sect(ttl("Frequently Asked Questions","अक्सर पूछे जाने वाले प्रश्न")+'<div class="faq rv">'+"".join('<details><summary>%s</summary><p>%s</p></details>'%(T(a,b),T(c,d)) for a,b,c,d in L)+'</div>')
def s_cta(alt=False):
    return sect('<div class="cta rv"><img src="img/logo.png" alt="logo"><div><h2>%s</h2><p>%s</p></div><div class="bt"><a class="btn" href="donate.html">%s%s</a><a class="btn wa" href="https://wa.me/91%s" target="_blank">%s%s</a></div></div>'%(T("Together for a Healthy &amp; Educated Society","स्वस्थ और शिक्षित समाज के लिए, साथ मिलकर"),T("Join hands with us today — your small help can change someone's life.","आज ही हमारे साथ जुड़ें — आपकी छोटी सी मदद किसी का जीवन बदल सकती है।"),ic("heart"),T("Donate Now","अभी दान करें"),WA,ic("whatsapp",1),T("Chat on WhatsApp","WhatsApp पर बात करें")),"alt" if alt else "")
def s_mvv():
    c=[("eye","Our Vision","हमारी दृष्टि","A healthy, educated, self-reliant and service-minded society where everyone lives with dignity.","एक स्वस्थ, शिक्षित, आत्मनिर्भर और सेवाभावी समाज, जहाँ हर व्यक्ति सम्मान से जी सके।",""),
       ("bullseye","Our Mission","हमारा मिशन","To reach the last person in society with health, education, food and support.","समाज के अंतिम व्यक्ति तक स्वास्थ्य, शिक्षा, भोजन और सहायता पहुँचाना।","g"),
       ("quote-left","Our Motto","हमारा नारा","Serving humanity is the greatest religion! — Seva, Shiksha, Sanskar.","मानव सेवा ही सबसे बड़ा धर्म है! — सेवा, शिक्षा, संस्कार।","o")]
    return sect(ttl("Vision, Mission &amp; Motto","दृष्टि, मिशन एवं नारा")+'<div class="grid g3">'+"".join(card(i,e,h,d,dh,col) for i,e,h,d,dh,col in c)+'</div>',"alt")
def s_values():
    c=[("hand-holding-heart","Compassion","करुणा","We serve with an open heart.","हम खुले हृदय से सेवा करते हैं।","r"),
       ("scale-balanced","Integrity","ईमानदारी","Honesty in every step we take.","हर कदम पर ईमानदारी।",""),
       ("people-group","Inclusivity","समावेशिता","Everyone is welcome, everyone matters.","हर कोई स्वागत योग्य है, हर कोई महत्वपूर्ण है।","g"),
       ("handshake-angle","Service","सेवा भाव","Selfless service is our identity.","निःस्वार्थ सेवा हमारी पहचान है।","o")]
    return sect(ttl("Our Values","हमारे मूल्य")+'<div class="grid g4">'+"".join(card(i,e,h,d,dh,col) for i,e,h,d,dh,col in c)+'</div>')
def s_why():
    c=[("shield-heart","Selfless Service","निःस्वार्थ सेवा","Every effort is for people in need.","हर प्रयास जरूरतमंदों के लिए है।","g"),
       ("location-crosshairs","Direct Reach","सीधी पहुँच","Help goes straight to the people.","मदद सीधे लोगों तक पहुँचती है।",""),
       ("people-roof","Community Driven","समाज की भागीदारी","Run by volunteers and well-wishers.","स्वयंसेवकों और शुभचिंतकों द्वारा संचालित।","o"),
       ("door-open","Open to All","सभी के लिए खुला","Anyone can join and contribute.","कोई भी जुड़ सकता है और योगदान दे सकता है।","r")]
    return sect(ttl("Why Join Us","हमसे क्यों जुड़ें")+'<div class="grid g4">'+"".join(card(i,e,h,d,dh,col) for i,e,h,d,dh,col in c)+'</div>',"alt")
def s_social():
    c=[("facebook-f","Facebook","Follow our latest updates",FB,"fb","फ़ेसबुक पर हमारे अपडेट देखें"),("instagram","Instagram","See photos and stories",IG,"ig","तस्वीरें और कहानियाँ देखें"),("youtube","YouTube","Watch our programmes",YT,"yt","हमारे कार्यक्रम देखें"),("whatsapp","WhatsApp Group","Join our community",WG,"wg","हमारे समुदाय से जुड़ें")]
    cols={"fb":"#1877f2","ig":"#e1306c","yt":"#ff0000","wg":"#25d366"}
    return sect(ttl("Connect With Us","हमसे जुड़ें")+'<div class="grid g4">'+"".join('<a class="card pcard rv" href="%s" target="_blank"><div class="ico" style="background:%s">%s</div><h3>%s</h3><p>%s</p></a>'%(l,cols[k],ic(i,1),n,T(d,dh)) for i,n,d,l,k,dh in c)+'</div>')

# ---------- shared data ----------
OBJ=[("Provide financial help to the poor and helpless people of society.","समाज के गरीब एवं असहाय लोगों को आर्थिक सहायता प्रदान करना।","hand-holding-dollar"),
("Support needy students with scholarships and education.","जरूरतमंद विद्यार्थियों को छात्रवृत्ति एवं शिक्षा में सहयोग देना।","graduation-cap"),
("Organise free health camps and medical awareness programmes.","निःशुल्क स्वास्थ्य शिविर एवं चिकित्सा जागरूकता कार्यक्रम आयोजित करना।","stethoscope"),
("Work for the welfare of orphaned and helpless children.","अनाथ एवं बेसहारा बच्चों के कल्याण के लिए कार्य करना।","child-reaching"),
("Help and respect the elderly and the differently-abled.","बुजुर्गों एवं दिव्यांगजनों की सहायता और सम्मान करना।","wheelchair"),
("Provide youth with job-oriented training and skill development.","युवाओं को रोजगारपरक प्रशिक्षण एवं कौशल विकास के अवसर देना।","briefcase"),
("Spread awareness about clean drinking water and sanitation in villages.","गांवों में स्वच्छ पेयजल एवं स्वच्छता के लिए जागरूकता फैलाना।","droplet"),
("Support needy families during emergencies.","जरूरतमंद परिवारों को आपातकालीन परिस्थितियों में सहयोग देना।","truck-medical"),
("Encourage talent through sports and cultural activities.","खेलकूद एवं सांस्कृतिक गतिविधियों के माध्यम से प्रतिभाओं को प्रोत्साहित करना।","futbol"),
("Promote de-addiction, moral values and social awareness.","समाज में नशामुक्ति, नैतिक मूल्यों एवं सामाजिक जागरूकता को बढ़ावा देना।","ban-smoking")]
objcards=[("Social Welfare","सामाजिक कल्याण","b1"),("Health Services","स्वास्थ्य सेवा","b4"),("Education &amp; Training","शिक्षा एवं प्रशिक्षण","b9"),("Child Welfare","बाल कल्याण","b8"),("Environment &amp; Cow Seva","पर्यावरण एवं गौ सेवा","b3")]
def objhtml(): return "".join('<a class="ob rv" href="objectives.html">%s<b>%s %s</b></a>'%(fit("img/%s.jpg"%i,e),T(e,h),ic("arrow-right")) for e,h,i in objcards)
def mem(en,hi,ren,rhi,img): return '<div class="mem rv"><div class="ph"><img src="img/%s.jpg" alt="%s"><p>%s<br><small>(%s)</small></p></div></div>'%(img,en,T(en,hi),T(ren,rhi))
PRES=("Shri D. P. Pandey","श्री डी. पी. पांडेय","President","अध्यक्ष","president")
TREA=("Shri Balkrishna Yadav","श्री बालकृष्ण यादव","Treasurer","कोषाध्यक्ष","treasurer")
P={}

# ================= INDEX =================
hero="".join('<div class="sl"><div class="bg" style="background-image:url(%s)"></div><img src="%s" alt="banner"></div>'%(s,s) for s in [IMGS[2],IMGS[4],IMGS[6],IMGS[9],IMGS[1],IMGS[0]])
HERO='<div class="hero">'+hero+'<button class="arr p" aria-label="prev">'+ic("chevron-left")+'</button><button class="arr n" aria-label="next">'+ic("chevron-right")+'</button><div class="dots"></div></div>'
STRIP='<div class="strip"><div class="wrap"><div class="pills"><span>'+ic("heart-pulse")+T("Health","स्वास्थ्य")+'</span><span>'+ic("graduation-cap")+T("Education","शिक्षा")+'</span><span>'+ic("sun")+T("Better Tomorrow","बेहतर कल")+'</span></div><div class="bt"><a class="btn" href="donate.html">'+ic("heart")+T("Donate Now","अभी दान करें")+'</a><a class="btn o" href="member-apply.html">'+ic("user-plus")+T("Join Us","हमसे जुड़ें")+'</a></div></div></div>'
feed="".join('<div class="it"><h4>%s</h4><img loading="lazy" src="img/%s.jpg" alt=""><p>%s</p></div>'%(T(a,b),i,T(c,d)) for a,b,i,c,d in [("Blanket Distribution Programme","कंबल वितरण कार्यक्रम","b2","Blanket distribution was completed successfully on 05-12-2026.","05-12-2026 को कंबल वितरण का कार्य सफलतापूर्वक संपन्न हुआ।"),("Navodaya Veer Vahini Campaign","नवोदय वीर वाहिनी अभियान","b7","Service is dharma, humanity is karma — become an angel of Navodaya.","सेवा ही धर्म, मानवता ही कर्म — नवोदय के देवदूत बनें।"),("Health Camps &amp; Awareness","स्वास्थ्य शिविर एवं जागरूकता","b4","Free health camps and medical awareness programmes.","निःशुल्क स्वास्थ्य शिविर एवं चिकित्सा जागरूकता कार्यक्रम।")])
tst="".join('<div class="t"><span class="q">%s</span><p>%s</p><b>%s</b><small>%s</small></div>'%(ic("quote-left"),T(a,b),T(c,d),T(e,f)) for a,b,c,d,e,f in [
("The service of Navodaya Foundation is praiseworthy. Their effort for poor children's education and health is an inspiration to society.","नवोदय फाउंडेशन का सेवा कार्य सराहनीय है। गरीब बच्चों की शिक्षा और स्वास्थ्य के लिए इनका प्रयास समाज के लिए प्रेरणा है।","Member","सदस्य","Member","सदस्य"),
("I was very happy to see the team's selfless service at the blanket distribution programme. May God give them more strength.","कंबल वितरण कार्यक्रम में टीम की निःस्वार्थ सेवा देखकर बहुत खुशी हुई। ईश्वर इन्हें और शक्ति दे।","Beneficiary","लाभार्थी","Beneficiary","लाभार्थी"),
("Their resolve to reach every needy person is truly commendable.","हर जरूरतमंद तक पहुँचने का इनका संकल्प वाकई काबिल-ए-तारीफ है।","Volunteer","स्वयंसेवक","Volunteer","स्वयंसेवक")])
gal6="".join('<div class="mi rv"><img loading="lazy" src="%s" alt="%s"></div>'%(s,ALT[i]) for i,s in enumerate(IMGS[:6]))
newsul="".join("<li>%s</li>"%T(a,b) for a,b in [("Blanket distribution programme completed (05-12-2026)","कंबल वितरण कार्यक्रम संपन्न (05-12-2026)"),("Join Navodaya Veer Vahini","नवोदय वीर वाहिनी से जुड़ें"),("Free health camp details coming soon","निःशुल्क स्वास्थ्य शिविर की जानकारी जल्द"),("Membership drive started","सदस्यता अभियान शुरू")])
index=HERO+STRIP+'''<section id="news"><div class="wrap"><div class="trio"><div class="rv"><div class="sub">%s%s</div><div class="news"><div><ul>%s</ul></div></div>
<div class="qb"><a href="member-apply.html"><b>%s</b>%s</a><a href="donate.html"><b>%s</b>%s</a><a href="idcard.html"><b>%s</b>%s</a><a href="%s" target="_blank"><b>%s</b>%s</a></div></div>
<div class="rv"><div class="sub">%s%s</div><div class="card feed">%s</div></div>
<div class="rv"><div class="sub">%s%s</div>%s<div style="text-align:center;margin-top:12px"><a class="btn n" href="team.html">%s %s</a></div></div></div></div></section>'''%(
 ic("newspaper"),T("Latest News","ताज़ा समाचार"),newsul,
 ic("user-plus"),T("Member Apply","सदस्य आवेदन"),ic("heart"),T("Donate Us","दान करें"),ic("id-card"),T("ID Card Download","ID Card डाउनलोड"),WG,ic("whatsapp",1),T("WhatsApp Group Join","WhatsApp ग्रुप जॉइन करें"),
 ic("bell"),T("Latest Activity","ताज़ा गतिविधि"),feed,
 ic("users"),T("Our Members","हमारे सदस्य"),mem(*PRES),T("View All","सभी देखें"),ic("arrow-right"))
index+=s_focus()
index+=sect(ttl("About Us","हमारे बारे में")+'<div class="about card rv"><div class="lg"><img src="img/logo.png" alt="logo"><span>%s</span></div><div><p>%s</p><h4>%s</h4><p>%s</p><h4>%s</h4><p>%s</p><a class="more" href="about.html">%s%s</a></div></div>'%(
 T(NAME_EN,NAME_HI),
 T(NAME_EN+" is a social organisation dedicated to bringing positive change into the lives of poor, helpless and needy people through health, education and values.",NAME_HI+" एक सामाजिक संस्था है जो सेवा, शिक्षा और संस्कार के माध्यम से गरीब, असहाय और जरूरतमंद लोगों के जीवन में सकारात्मक बदलाव लाने के लिए समर्पित है।"),
 T("Our Values","हमारे मूल्य"),T("Compassion, integrity and inclusivity — serving humanity is the greatest religion, this is our motto.","करुणा, ईमानदारी और समावेशिता — मानव सेवा ही सबसे बड़ा धर्म है, यही हमारा नारा है।"),
 T("Our Impact","हमारा प्रभाव"),T("Through blanket and food distribution, education support, health camps and cow seva we try to reach the last person in society.","कंबल वितरण, भोजन वितरण, शिक्षा सहयोग, स्वास्थ्य शिविर और गौ सेवा जैसे कार्यक्रमों से हम समाज के अंतिम व्यक्ति तक पहुँचने का प्रयास कर रहे हैं।"),T("Read more","और पढ़ें"),' '+ic("arrow-right")),"alt")
index+=s_impact()
index+=sect(ttl("President's Message","अध्यक्ष का संदेश")+'<div class="about card rv"><div class="lg"><img src="img/president.jpg" style="border-radius:14px;width:220px;height:290px;object-fit:cover;object-position:top;animation:none" alt="President"><span>%s<br><small style="color:var(--g)">%s</small></span></div><div><p>%s</p><p>%s</p><p>%s</p><a class="more" href="about.html">%s%s</a></div></div>'%(
 T(PRES[0],PRES[1]),T(PRES[2],PRES[3]),T("Dear friends,","प्रिय मित्रों,"),
 T("It is with pride and humility that I address you. Our organisation believes that every person deserves to live, learn and stay healthy with dignity.","मुझे गर्व और विनम्रता के साथ आपको संबोधित करते हुए खुशी है। हमारी संस्था इस विश्वास पर चलती है कि हर व्यक्ति को सम्मान के साथ जीने, पढ़ने और स्वस्थ रहने का अवसर मिलना चाहिए।"),
 T("We do not just dream, we act — in education, health, food and values. But this is impossible without your support. Come, let us all become angels of Navodaya.","हम केवल सपने नहीं देखते, हम काम करते हैं — शिक्षा, स्वास्थ्य, भोजन और संस्कार के क्षेत्र में। लेकिन यह सब आपके सहयोग के बिना संभव नहीं। आइए, हम सब मिलकर नवोदय के देवदूत बनें।"),T("Read more","और पढ़ें"),' '+ic("arrow-right")))
index+=sect(ttl("Our Objectives","हमारे उद्देश्य")+'<div class="obj">'+objhtml()+'</div>',"alt")
index+=s_steps().replace('<section class="alt">','<section class="">',1)
index+=s_help()
index+=sect(ttl("YouTube Videos","यूट्यूब वीडियो")+'<div class="card rv" style="text-align:center"><div class="ico r" style="margin:0 auto 12px">'+ic("youtube",1)+'</div><p style="margin-bottom:14px">'+T("Visit our YouTube channel to watch videos of our service programmes.","हमारे सेवा कार्यक्रमों के वीडियो देखने के लिए YouTube चैनल पर जाएँ।")+'</p><a class="btn" style="background:#f00" href="'+YT+'" target="_blank">'+ic("play")+T("Visit YouTube Channel","YouTube चैनल देखें")+'</a></div>',"alt")
index+=sect(ttl("Photo Gallery","फोटो गैलरी")+'<div class="msonry">'+gal6+'</div><div style="text-align:center;margin-top:18px"><a class="btn" href="gallery.html">'+ic("images")+T("View All","सभी देखें")+'</a></div>')
index+=sect(ttl("What People Say","लोग क्या कहते हैं")+'<div class="card tm rv">'+tst+'<div style="margin-top:14px"><button class="btn g tarr" data-d="-1" aria-label="prev">'+ic("chevron-left")+'</button> <button class="btn g tarr" data-d="1" aria-label="next">'+ic("chevron-right")+'</button></div></div>',"alt")
index+=s_faq([0,1,2])
index+=s_cta()
index+=sect(ttl("Locate Us","हमें खोजें")+'<div class="map rv"><iframe loading="lazy" src="https://www.google.com/maps?q=Prayagraj&output=embed"></iframe></div>',"alt")
P["index.html"]=page("index.html","Home","होम",index)

# ================= ABOUT =================
about=hdr("About Us","हमारे बारे में","circle-info")
about+=sect('<div class="about card rv"><div class="lg"><img src="img/logo.png" alt="logo"><span>%s</span></div><div><p>%s</p><h4>%s</h4><p>%s</p><h4>%s</h4><p><b>%s</b></p></div></div>'%(T(NAME_EN,NAME_HI),
 T(NAME_EN+" is a social service organisation. Our aim is to extend help to the last person in society through education, health, food and values.",NAME_HI+" ("+NAME_EN+") एक समाज सेवी संस्था है। हमारा उद्देश्य शिक्षा, स्वास्थ्य, भोजन और संस्कार के माध्यम से समाज के अंतिम व्यक्ति तक सहायता पहुँचाना है।"),
 T("Our Resolve","हमारा संकल्प"),T("To bring health, education, food and help to the last person in society and build a healthy, educated, self-reliant and service-minded society.","समाज के अंतिम व्यक्ति तक स्वास्थ्य, शिक्षा, भोजन और सहायता पहुँचाना तथा एक स्वस्थ, शिक्षित, आत्मनिर्भर और सेवाभावी समाज का निर्माण करना।"),
 T("Our Motto","हमारा नारा"),T("Serving humanity is the greatest religion!","मानव सेवा ही सबसे बड़ा धर्म है!")))
about+=s_mvv()+s_impact()+s_values()
about+=sect(ttl("President &amp; Treasurer","अध्यक्ष एवं कोषाध्यक्ष")+'<div class="grid g2" style="max-width:720px;margin:auto">'+mem(*PRES)+mem(*TREA)+'</div><div class="pic rv" style="margin-top:24px">'+'<img loading="lazy" src="img/b5.jpg" alt="President and Treasurer"></div>',"alt")
about+=s_why().replace('<section class="alt">','<section class="">',1)+s_cta(True)
P["about.html"]=page("about.html","About Us","हमारे बारे में",about)

# ================= OBJECTIVES =================
ob=hdr("Our 10 Key Objectives","हमारे 10 प्रमुख उद्देश्य","bullseye")
ob+=sect('<div class="cols" style="grid-template-columns:1.3fr 1fr;align-items:start"><ul class="ol">'+"".join('<li class="rv"><span class="oi">%s</span><span><b style="color:var(--o)">%d.</b> %s</span></li>'%(ic(c),n+1,T(e,h)) for n,(e,h,c) in enumerate(OBJ))+'</ul><div class="pic rv"><img loading="lazy" src="img/obj.jpg" alt="Objectives"></div></div>')
ob+=sect(ttl("Our Focus Areas","हमारे कार्यक्षेत्र")+'<div class="obj">'+objhtml()+'</div>',"alt")
ob+=s_focus().replace('class="alt"','class=""',1)+s_steps()+s_help()+s_cta(True)
P["objectives.html"]=page("objectives.html","Objectives","उद्देश्य",ob)

# ================= ACTIVITIES =================
acts=[("Blanket Distribution","कंबल वितरण","b2","blanket-heart" ,"On 05-12-2026 blankets were distributed to children and needy people to protect them from the cold.","05-12-2026 को ठंड से बचाव हेतु बच्चों और जरूरतमंदों को कंबल वितरित किए गए।"),
("Navodaya Veer Vahini","नवोदय वीर वाहिनी","b7","shield-heart","A seva dal devoted to food, education, health, cow seva, blood donation and environment.","सेवा दल — भोजन, शिक्षा, स्वास्थ्य, गौ सेवा, रक्तदान और पर्यावरण के लिए समर्पित।"),
("Food Distribution","भोजन वितरण","b3","bowl-food","Food distribution to the poor along with education support.","गरीबों को भोजन वितरण एवं शिक्षा सहयोग।"),
("Cow Seva","गौ सेवा","b1","cow","Protection of cows, animals and nature is our mission.","गाय, पशु एवं प्रकृति संरक्षण हमारा मिशन।"),
("Education Support","शिक्षा सहयोग","b9","book-open-reader","Helping needy students with their studies.","जरूरतमंद विद्यार्थियों को पढ़ाई में मदद।"),
("Health Awareness","स्वास्थ्य जागरूकता","b8","kit-medical","Health services and medical awareness campaigns.","स्वास्थ्य सेवा एवं चिकित्सा जागरूकता अभियान।")]
acts=[(a,b,c,("heart" if d=="blanket-heart" else d),e,f) for a,b,c,d,e,f in acts]
ac=hdr("Our Activities","हमारी गतिविधियाँ","hand-holding-heart")
ac+=sect('<div class="grid g3">'+"".join('<div class="card rv" style="padding:14px">%s<div style="display:flex;gap:12px;align-items:center;margin-top:14px"><div class="ico %s" style="width:52px;height:52px;font-size:22px;margin:0;flex:none">%s</div><h3 style="margin:0">%s</h3></div><p style="margin-top:8px">%s</p></div>'%(fit("img/%s.jpg"%i,e),["","g","o","g","","r"][n],ic(c),T(e,h),T(d,dh)) for n,(e,h,i,c,d,dh) in enumerate(acts))+'</div>')
ac+=s_steps()+s_impact()+s_focus().replace('class="alt"','class=""',1)+s_help()+s_cta(True)
P["activities.html"]=page("activities.html","Activities","गतिविधियाँ",ac)

# ================= TEAM =================
tm=hdr("Our Team","हमारी टीम","users")
tm+=sect(ttl("Management Team","प्रबंधन टीम")+'<div class="grid g2" style="max-width:760px;margin:auto">'+mem(*PRES)+mem(*TREA)+'</div><p style="text-align:center;margin-top:18px;color:var(--mu)">'+T("Details of other members will be added soon.","अन्य सदस्यों की जानकारी जल्द जोड़ी जाएगी।")+'</p>')
wings=[("shield-heart","Navodaya Veer Vahini","नवोदय वीर वाहिनी","Our volunteer seva dal for community service.","सामुदायिक सेवा के लिए हमारा स्वयंसेवक सेवा दल।","g"),("stethoscope","Health Wing","स्वास्थ्य विंग","Volunteers for health camps and awareness.","स्वास्थ्य शिविर एवं जागरूकता के लिए स्वयंसेवक।",""),("book-open-reader","Education Wing","शिक्षा विंग","Volunteers helping students learn and grow.","विद्यार्थियों की मदद करने वाले स्वयंसेवक।","o"),("tree","Environment Wing","पर्यावरण विंग","Care for cows, trees and nature.","गौ, वृक्ष एवं प्रकृति की देखभाल।","g")]
tm+=sect(ttl("Our Wings","हमारी इकाइयाँ")+'<div class="grid g4">'+"".join(card(*w) for w in wings)+'</div>',"alt")
tm+=s_values()+s_impact()+s_help()+s_cta(True)
P["team.html"]=page("team.html","Our Team","हमारी टीम",tm)

# ================= GALLERY =================
gl=hdr("Photo Gallery","फोटो गैलरी","images")
gl+=sect('<div class="msonry">'+"".join('<div class="mi rv"><img loading="lazy" src="%s" alt="%s"></div>'%(s,ALT[i]) for i,s in enumerate(IMGS))+'</div><p style="text-align:center;color:var(--mu);margin-top:6px">'+ic("hand-pointer")+' '+T("Click any photo to view it full size.","पूरा फोटो देखने के लिए किसी भी फोटो पर क्लिक करें।")+'</p>')
gl+=s_impact()+s_social()
gl+=sect(ttl("Watch Our Videos","हमारे वीडियो देखें")+'<div class="card rv" style="text-align:center"><div class="ico r" style="margin:0 auto 12px">'+ic("youtube",1)+'</div><a class="btn" style="background:#f00" href="'+YT+'" target="_blank">'+ic("play")+T("Open YouTube Channel","YouTube चैनल खोलें")+'</a></div>',"alt")
gl+=s_help()+s_cta(True)
P["gallery.html"]=page("gallery.html","Photo Gallery","फोटो गैलरी",gl)

# ================= VIDEOS =================
vd=hdr("Videos","वीडियो","circle-play")
vd+=sect('<div class="card rv" style="text-align:center;max-width:720px;margin:auto"><div class="ico r" style="margin:0 auto 14px;width:84px;height:84px;font-size:38px">'+ic("youtube",1)+'</div><h3>'+T("Our YouTube Channel","हमारा YouTube चैनल")+'</h3><p style="margin:8px 0 16px">'+T("All videos of our programmes are available on our YouTube channel. Subscribe to stay updated.","हमारे सभी कार्यक्रमों के वीडियो हमारे YouTube चैनल पर उपलब्ध हैं। अपडेट पाने के लिए सब्सक्राइब करें।")+'</p><a class="btn" style="background:#f00" href="'+YT+'" target="_blank">'+ic("play")+T("Open YouTube Channel","YouTube चैनल खोलें")+'</a></div>')
vd+=s_social().replace('<section class="">','<section class="alt">',1)+s_impact()+s_help()+s_cta(True)
P["videos.html"]=page("videos.html","Videos","वीडियो",vd)

# ================= DONATE =================
dn=hdr("Donate Us","दान करें","hand-holding-dollar")
dn+=sect('<div class="cols"><div class="card rv"><h3>'+ic("heart")+' '+T("Give Your Support","अपना सहयोग दें")+'</h3><br><div class="chips"><button data-a="101">₹101</button><button data-a="501">₹501</button><button data-a="1100">₹1100</button><button data-a="2100">₹2100</button></div><br><form data-wa="Donation"><div class="fi">'+ic("indian-rupee-sign")+'<input id="amt" name="Amount (Rs)" type="number" min="1" '+PHd("Amount (₹)","राशि (₹)")+' required></div><div class="fi">'+ic("user")+'<input name="Name" '+PHd("Your name","आपका नाम")+' required></div><div class="fi">'+ic("mobile-screen")+'<input name="Mobile" '+PHd("Mobile number","मोबाइल नंबर")+' required></div><button class="btn wa" type="submit">'+ic("whatsapp",1)+T("Send donation details on WhatsApp","WhatsApp पर दान की जानकारी भेजें")+'</button></form></div>'
 '<div class="card rv"><h3>'+ic("building-columns")+' '+T("Bank / UPI Details","बैंक / UPI विवरण")+'</h3><br><table><tr><th>'+T("Account Name","खाता नाम")+'</th><td>'+NAME_EN+'</td></tr><tr><th>'+T("Bank","बैंक")+'</th><td>'+T("To be added","यहाँ जोड़ें")+'</td></tr><tr><th>A/C No.</th><td>'+T("To be added","यहाँ जोड़ें")+'</td></tr><tr><th>IFSC</th><td>'+T("To be added","यहाँ जोड़ें")+'</td></tr><tr><th>UPI ID</th><td>'+T("To be added","यहाँ जोड़ें")+'</td></tr></table><p style="margin-top:12px">'+ic("qrcode")+' '+T("After donating, please send the screenshot on WhatsApp","दान के बाद स्क्रीनशॉट WhatsApp पर भेजें")+' <b>'+WA+'</b>.</p></div></div>')
use=[("utensils","Food","भोजन","Meals for the hungry.","भूखों के लिए भोजन।","o"),("graduation-cap","Education","शिक्षा","Books and fees for students.","विद्यार्थियों के लिए किताबें और फीस।",""),("heart-pulse","Health","स्वास्थ्य","Health camps and medicine.","स्वास्थ्य शिविर एवं दवाइयाँ।","r"),("shirt","Blankets &amp; Clothes","कंबल एवं वस्त्र","Warmth in winter.","सर्दी में गर्माहट।","g")]
dn+=sect(ttl("Where Your Donation Goes","आपका दान कहाँ जाता है")+'<div class="grid g4">'+"".join(card(*u) for u in use)+'</div>',"alt")
dn+=s_impact()+s_faq([1,0])+s_help()+s_cta(True)
P["donate.html"]=page("donate.html","Donate","दान करें",dn)

# ================= MEMBER APPLY =================
ma=hdr("Become a Member","सदस्य बनें","user-plus")
ma+=sect('<div class="card rv" style="max-width:680px;margin:auto"><form data-wa="Member Apply"><div class="fi">'+ic("user")+'<input name="Name" '+PHd("Full name","पूरा नाम")+' required></div><div class="fi">'+ic("user-group")+'<input name="Father/Husband" '+PHd("Father / Husband name","पिता/पति का नाम")+'></div><div class="fi">'+ic("mobile-screen")+'<input name="Mobile" type="tel" pattern="[0-9]{10}" '+PHd("Mobile number (10 digits)","मोबाइल नंबर (10 अंक)")+' required></div><div class="fi">'+ic("envelope")+'<input name="Email" type="email" '+PHd("Email","ईमेल")+'></div><div class="fi">'+ic("cake-candles")+'<input name="DOB" type="date"></div><div class="fi">'+ic("id-badge")+'<select name="Post">'+OPT("Member","सदस्य")+OPT("Volunteer (Veer Vahini)","स्वयंसेवक (वीर वाहिनी)")+OPT("Supporter","सहयोगी")+'</select></div><div class="fi">'+ic("location-dot")+'<textarea name="Address" rows="3" '+PHd("Full address","पूरा पता")+' required></textarea></div><button class="btn" type="submit">'+ic("paper-plane")+T("Send Application (WhatsApp)","आवेदन भेजें (WhatsApp)")+'</button></form></div>')
ben=[("id-card","Member ID Card","सदस्य ID Card","Official identity as a member.","सदस्य के रूप में आधिकारिक पहचान।",""),("people-group","Be Part of a Family","परिवार का हिस्सा","Meet like-minded people.","समान विचार वाले लोगों से मिलें।","g"),("hand-holding-heart","Serve Society","समाज की सेवा","Take part in service programmes.","सेवा कार्यक्रमों में भाग लें।","o"),("certificate","Recognition","सम्मान","Be recognised for your service.","आपकी सेवा का सम्मान।","r")]
ma+=sect(ttl("Member Benefits","सदस्यता के लाभ")+'<div class="grid g4">'+"".join(card(*b) for b in ben)+'</div>',"alt")
ma+=s_steps()+s_faq([2,4,3])+s_cta(True)
P["member-apply.html"]=page("member-apply.html","Become a Member","सदस्य बनें",ma)

# ================= ID CARD =================
idp=hdr("ID Card Download","ID Card डाउनलोड","id-card")
idp+=sect('<div class="card rv" style="max-width:560px;margin:auto"><form data-wa="ID Card Request"><div class="fi">'+ic("hashtag")+'<input name="Member ID" '+PHd("Member ID","मेंबर ID")+' required></div><div class="fi">'+ic("mobile-screen")+'<input name="Mobile" '+PHd("Registered mobile number","रजिस्टर्ड मोबाइल नंबर")+' required></div><button class="btn g" type="submit">'+ic("id-card")+T("Request ID Card","ID Card मँगवाएँ")+'</button></form><p style="margin-top:12px;font-size:14px;color:var(--mu)">'+T("Your ID card will be sent to you after your membership is approved.","सदस्यता स्वीकृत होने के बाद आपका ID Card आपको भेजा जाएगा।")+'</p></div>')
st=[("user-plus","Apply","आवेदन","Fill the member application.","सदस्य आवेदन भरें।",""),("user-check","Approval","स्वीकृति","Our team verifies your details.","हमारी टीम आपकी जानकारी जाँचती है।","g"),("hashtag","Get Member ID","Member ID पाएँ","You receive your Member ID.","आपको Member ID मिलता है।","o"),("id-card","Receive ID Card","ID Card पाएँ","Request and receive your ID card.","अपना ID Card मँगवाएँ और प्राप्त करें।","")]
idp+=sect(ttl("How to Get Your ID Card","ID Card कैसे पाएँ")+'<div class="steps">'+"".join('<div class="step rv"><div class="ico %s">%s</div><h3>%s</h3><p>%s</p></div>'%(c,ic(i),T(e,h),T(d,dh)) for i,e,h,d,dh,c in st)+'</div>',"alt")
idp+=sect(ttl("Benefits of ID Card","ID Card के लाभ")+'<div class="grid g3">'+"".join(card(*b) for b in [("shield-halved","Verified Identity","सत्यापित पहचान","Proves you are an official member.","आप आधिकारिक सदस्य हैं, यह प्रमाणित करता है।",""),("handshake","Programme Entry","कार्यक्रमों में प्रवेश","Easy participation in events.","कार्यक्रमों में आसान भागीदारी।","g"),("star","Pride of Service","सेवा का गौरव","Carry the Navodaya identity.","नवोदय की पहचान साथ रखें।","o")])+'</div>')
idp+=s_faq([4,2])+s_cta(True)
P["idcard.html"]=page("idcard.html","ID Card","ID Card",idp)

# ================= DOCUMENTS =================
dc=hdr("Documents","दस्तावेज़","file-lines")
dc+=sect('<div class="card rv"><table><tr><th>'+T("Document","दस्तावेज़")+'</th><th>'+T("Status","स्थिति")+'</th></tr><tr><td>'+ic("file-certificate" if False else "certificate")+' '+T("Registration Certificate","रजिस्ट्रेशन सर्टिफिकेट")+'</td><td><span class="badge">'+ic("clock")+T("Will be uploaded soon","जल्द अपलोड होगा")+'</span></td></tr><tr><td>'+ic("file-signature")+' '+T("Appointment Letter","नियुक्ति पत्र")+'</td><td><span class="badge">'+ic("user-check")+T("For members","सदस्यों के लिए")+'</span></td></tr><tr><td>'+ic("file-invoice")+' '+T("Audit Report","ऑडिट रिपोर्ट")+'</td><td><span class="badge">'+ic("clock")+T("Will be uploaded soon","जल्द अपलोड होगा")+'</span></td></tr></table></div>')
dc+=sect(ttl("Our Commitment","हमारी प्रतिबद्धता")+'<div class="grid g3">'+"".join(card(*b) for b in [("eye","Transparency","पारदर्शिता","We believe in open and honest work.","हम खुले और ईमानदार कार्य में विश्वास रखते हैं।",""),("lock","Trust","विश्वास","Your trust is our strength.","आपका विश्वास हमारी शक्ति है।","g"),("scale-balanced","Accountability","जवाबदेही","We are answerable to society.","हम समाज के प्रति जवाबदेह हैं।","o")])+'</div>',"alt")
dc+=s_impact()+s_faq()+s_cta(True)
P["documents.html"]=page("documents.html","Documents","दस्तावेज़",dc)

# ================= CONTACT =================
ct=hdr("Contact Us","संपर्क करें","phone-volume")
ways=[("phone","Call Us","हमें कॉल करें",PH,"tel:+91"+PH,""),("whatsapp","WhatsApp","WhatsApp",WA,"https://wa.me/91"+WA,"g"),("envelope","Email","ईमेल",MAIL,"mailto:"+MAIL,"o"),("location-dot","Visit Us","कार्यालय",None,"","r")]
ct+=sect('<div class="grid g4">'+"".join('<%s class="card pcard rv" %s><div class="ico %s">%s</div><h3>%s</h3><p>%s</p></%s>'%("a" if l else "div",('href="%s"'%l if l else ''),c,ic(i,i=="whatsapp"),T(e,h),(v if v else T(ADDR_EN,ADDR_HI)),"a" if l else "div") for i,e,h,v,l,c in ways)+'</div>')
ct+=sect('<div class="cols"><div class="card rv"><h3>'+ic("share-nodes")+' '+T("Connect on Social Media","सोशल मीडिया पर जुड़ें")+'</h3><br><div class="chips"><a class="btn" style="background:#1877f2" href="'+FB+'" target="_blank">'+ic("facebook-f",1)+'Facebook</a><a class="btn" style="background:#e1306c" href="'+IG+'" target="_blank">'+ic("instagram",1)+'Instagram</a><a class="btn" style="background:#f00" href="'+YT+'" target="_blank">'+ic("youtube",1)+'YouTube</a><a class="btn wa" href="'+WG+'" target="_blank">'+ic("whatsapp",1)+T("WhatsApp Group","WhatsApp ग्रुप")+'</a></div></div>'
 '<div class="card rv"><h3>'+ic("message")+' '+T("Send Us a Message","हमें संदेश भेजें")+'</h3><br><form data-wa="Contact Message"><div class="fi">'+ic("user")+'<input name="Name" '+PHd("Name","नाम")+' required></div><div class="fi">'+ic("mobile-screen")+'<input name="Mobile" '+PHd("Mobile","मोबाइल")+' required></div><div class="fi">'+ic("pen")+'<textarea name="Message" rows="4" '+PHd("Message","संदेश")+' required></textarea></div><button class="btn g" type="submit">'+ic("paper-plane")+T("Send Message","संदेश भेजें")+'</button></form></div></div>',"alt")
ct+=sect(ttl("Locate Us","हमें खोजें")+'<div class="map rv"><iframe loading="lazy" src="https://www.google.com/maps?q=Prayagraj&output=embed"></iframe></div>')
ct+=s_faq([1,2,3])+s_help().replace('<section class="">','<section class="alt">',1)+s_cta()
P["contact.html"]=page("contact.html","Contact","संपर्क",ct)

for k,v in P.items(): open(k,"w",encoding="utf-8").write(v)
print(len(P),"pages")

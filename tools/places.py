import json
P = "https://brollopsguiden.com/se/leverantor/{}/"
S = {
 'stromma': 'https://www.stromma.com/sv-se/stockholm/grupper-foretag/ditt-arrangemang/brollop',
 'badholmen': 'https://www.stromma.com/sv-se/stockholm/grupper-foretag/ditt-arrangemang/brollop/fest-pa-badholmen/',
 'strommablogg': 'https://www.stromma.com/sv-se/stockholm/blogg/hitta-unika-annorlunda-festlokaler-i-stockholm',
 'smadalaro': 'https://www.smadalarogard.se/en/wedding-party/wedding/',
 'haringe': 'https://www.haringeslott.se/en/brollop',
 'orust': 'https://www.vastsverige.com/orust/brollopsportal/lokaler/',
 'tofta': 'https://www.vastsverige.com/orust/produkter/tofta-gard-event-boende/',
 'hampholmen': 'https://www.vastsverige.com/sotenas/produkter/mojligheternas-magasin/?site=5',
 'tanum': 'https://www.vastsverige.com/tanum/brollopsportal/helhetslosningar/',
 'vaderoarna': 'https://www.vastsverige.com/tanum/produkter/vaderoarnas-vardshus-konferens/',
 'bjorholmen': 'https://www.vastsverige.com/sodrabohuslan/produkter/bjorholmen-hotell-o-restaurang/',
 'gullmarsstrand': 'https://app.bridebook.com/se-en/wedding-venues/gullmarsstrand-hotell-konferens-fiskeb-ckskil-v-stra-g-taland-seA0Y19wYn',
 'styrso': 'https://www.vastsverige.com/foretag/goteborg/kusthotellet-styrso/',
 'vinga': 'https://www.vastsverige.com/foretag/goteborg/vinga-event/',
 'bjorko': 'https://www.vastsverige.com/visitockero/produkter/seaside-bjorko/',
 'kyrkor_gbg': 'https://www.svenskakyrkan.se/vastra-frolunda-pastorat/skargardsbrollop',
 'uddevallabat': 'https://vastsverige.vgregion.se/en/uddevalla-eng/produkter/skargardsbatarna/',
 'hogakusten': 'https://bridebook.com/se-en/wedding-venues/hotell-h-ga-kusten-sand-verken-v-sternorrland-seqnXkn68x',
 'norrfallsviken': 'https://www.hogakusten.com/de/norrfallsviken-rum-kok-konferens',
 'tjaro': 'https://www.visitblekinge.se/en/tjaro-summer-dream-island',
 'furillen': 'https://www.bartsboekje.com/en/hotel-fabriken-furillen-zweden/',
 'faro': 'https://junebugweddings.com/wedding-blog/intimate-island-wedding-sweden/',
 'visbykyrka': 'https://www.svenskakyrkan.se/visby/brollop',
 'stanna': 'https://swedenherald.com/travel/ostergotland/skargardsbyn',
}
R = [
 # id, namn, typ, region, område, lat, lng, gäster, boende, båt, webb, profilslug, källa, beskrivning, taggar
 ('badholmen','Badholmen – Restaurang Magasinet','lokal','stockholm','Vaxholm',59.4048,18.3478,135,False,True,'https://www.stromma.com/','', 'badholmen','En liten ö strax utanför Vaxholm som hyrs för bröllop. Vigseln kan hållas utomhus och festen i Restaurang Magasinet med utsikt över sundet. Säsong maj–september.',['Egen ö','Vigsel utomhus','Sommar']),
 ('vaxholms-kastell','Vaxholms Kastell – Pansarbatteriet','lokal','stockholm','Vaxholm',59.4022,18.3586,None,False,True,'https://www.stromma.com/','', 'stromma','Bröllopsmiddag under stenvalven i Pansarbatteriet på den gamla fästningen mitt i Vaxholmsfjärden.',['Historisk miljö','Fästning']),
 ('stromma','Strömma – skärgårdsbåtar','bat','stockholm','Stockholm',59.3294,18.0757,190,False,True,'https://www.stromma.com/','', 'stromma','Hyr ett sekelskiftesfartyg eller en modernare båt för fest eller transfer. Största restaurangfartyget har plats för 190 sittande gäster.',['Sekelskiftesfartyg','Transfer','Året runt']),
 ('sandhamn','Sandhamn Seglarhotell','hotell','stockholm','Sandhamn',59.2880,18.9110,None,True,True,'https://www.sandhamn.com/','', 'strommablogg','Seglarnas ö längst ut i skärgården. Hotellet är en klassisk samlingspunkt för fester och bröllop, och gästerna tar sig ut med båt.',['Ytterskärgården','Boende']),
 ('smadalaro','Smådalarö Gård Hotell & Spa','hotell','stockholm','Dalarö',59.1330,18.4900,None,True,False,'https://www.smadalarogard.se/','smadalaro-gard-hotell-spa','smadalaro','Historisk herrgårdsmiljö vid havet söder om Dalarö, med hotell, spa och bröllop i skärgårdsbrisen.',['Herrgård','Spa','Boende']),
 ('grinda','Grinda','lokal','stockholm','Grinda',59.4110,18.5640,None,True,True,'','grinda-brollop','', 'Naturskön ö i mellanskärgården med värdshus, klippor och bryggor. Gästerna kommer med skärgårdsbåt.',['Ö','Boende','Sommar']),
 ('arholma','Arholma Nord Archipelago Lodge','hotell','stockholm','Arholma',59.8560,19.1130,None,True,True,'','arholma-nord-archipelago-lodge','', 'Lodge på Arholma i norra skärgården, längst ut mot Ålands hav.',['Ytterskärgården','Boende']),
 ('var-gard','Vår Gård Saltsjöbaden','hotell','stockholm','Saltsjöbaden',59.2800,18.3100,None,True,False,'','var-gard-saltsjobaden','', 'Hotell och konferensgård vid vattnet i Saltsjöbaden, nära Stockholm.',['Nära stan','Boende']),
 ('hotel-j','Hotel J','hotell','stockholm','Nacka Strand',59.3170,18.1630,None,True,True,'','hotel-j','', 'Maritimt hotell vid inloppet till Stockholm, som också nås med båt från stan.',['Nära stan','Boende','Havsutsikt']),
 ('nynas-havsbad','Nynäs Havsbad','hotell','stockholm','Nynäshamn',58.9010,17.9520,None,True,False,'','nynas-havsbad','', 'Klassiskt havsbad i Nynäshamn med hotell och festvåning nära havet.',['Havsbad','Boende']),
 ('lido','Lidö Värdshus','hotell','stockholm','Lidö',59.7820,19.0900,None,True,True,'https://lidovardshus.com/','lido-vardshus','', 'Värdshus på Lidö i norra skärgården, med boende och fest i gammal herrgårdsmiljö.',['Ö','Boende']),
 ('haringe','Häringe Slott','lokal','stockholm','Västerhaninge',59.0820,18.1050,140,True,False,'https://www.haringeslott.se/','', 'haringe','Slott vid havet en dryg halvtimme söder om Stockholm. Bröllop för upp till 140 gäster, med middag i slottets matsal eller Kreugerflygeln.',['Slott','Boende']),
 ('fagelbro','Fågelbro Säteri','lokal','stockholm','Värmdö',59.2900,18.5500,None,True,False,'','fagelbro-sateri','', 'Säteri på Värmdö i Stockholms skärgård, med fest och boende på gården.',['Herrgård','Boende']),
 ('fredriksborg','Fredriksborg Hotell','hotell','stockholm','Värmdö',59.3700,18.4450,None,True,False,'','fredriksborg-hotell','', 'Hotell vid den gamla fästningen vid Oxdjupet, på vägen ut mot Värmdö och Djurö.',['Fästning','Boende']),
 ('elfvik','Elfviks Herrgård','lokal','stockholm','Lidingö',59.3700,18.2200,None,True,False,'https://elfviksherrgard.se/','elfviks-herrgard','', 'Herrgård vid vattnet på östra Lidingö, med festlokal och boende.',['Herrgård','Nära stan']),
 ('nyckelviken','Nyckelvikens Herrgård','lokal','stockholm','Nacka',59.3250,18.2300,None,False,False,'https://nyckelvikensherrgard.se/','nyckelvikens-herrgard','', 'Herrgård i naturreservat i Nacka, nära vattnet och nära stan.',['Herrgård','Nära stan']),
 ('engsholm','Engsholms Slott','lokal','stockholm','Mörkö',59.0300,17.6100,None,True,False,'','engsholms-slott','', 'Slott på Mörkö vid Himmerfjärden, i Södertäljes skärgård.',['Slott','Boende']),
 ('bomans','Bomans Hotell i Trosa','hotell','stockholm','Trosa',58.8950,17.5520,None,True,False,'https://bomans.se/','bomans-hotell-i-trosa','', 'Hotell vid ån i Trosa, porten till Trosa skärgård.',['Småstad','Boende']),
 ('stockholms-strom','Rederi Stockholms Ström','bat','stockholm','Stockholm',59.3240,18.0760,None,False,True,'','rederi-stockholms-strom','', 'Rederi med fartyg för fest och transport i Stockholms skärgård.',['Transfer']),
 ('borgila','M/S Borgila','bat','stockholm','Stockholm',59.3220,18.0800,None,False,True,'https://borgila.com/','m-s-borgila','', 'Fartyg som hyrs för bröllopsfest och kryssning i skärgården.',['Fest ombord']),
 ('charm-charter','Charm Charter','bat','stockholm','Stockholm',59.3300,18.0900,None,False,True,'https://charmcharter.se/','charm-charter','', 'Båtcharter för bröllop och fest i Stockholms skärgård.',['Charter']),
 # Västkusten
 ('tofta','Tofta Gård','lokal','vastkusten','Orust',58.1780,11.4170,97,True,False,'','tofta-gard','tofta','Gård från 1777 på västra Orust, ett stenkast från havet. Hela gården hyrs i två dagar för upp till 97 gäster, med boende på plats.',['Gård','Boende','Hela helgen']),
 ('lotshotellet','Lotshotellet Käringön','hotell','vastkusten','Käringön',58.1130,11.3700,None,True,True,'','', 'orust','Litet hotell i hamnen på Käringön för ett mindre bröllop. Alla rum har havsutsikt, och bastu och badbrygga finns utanför dörren.',['Litet bröllop','Ö','Bastu']),
 ('strana','Hotel Strana','hotell','vastkusten','Hälleviksstrand',58.1290,11.4400,None,True,False,'','', 'orust','Modernt havshotell i fiskeläget Hälleviksstrand på Orust, med god lokal mat, spa och bastuflotte.',['Spa','Boende','Havsutsikt']),
 ('bryggvingen','Bryggvingen','restaurang','vastkusten','Lyr',58.0560,11.6150,None,False,True,'','', 'orust','Skärgårdskrog på ön Lyr där bröllopsmiddagen bygger på nyfångad fisk och skaldjur. Gästerna kommer med vägfärja eller egen båt.',['Skaldjur','Ö']),
 ('westkust','T/S Westkust','bat','vastkusten','Edshultshall',58.0400,11.5230,80,False,True,'','', 'orust','Orusts skolskepp, där upp till 80 gäster kan samlas för vigsel, middag och fest ute bland öarna.',['Vigsel ombord','Fest ombord']),
 ('gullmarsstrand','Gullmarsstrand Hotell & Konferens','hotell','vastkusten','Fiskebäckskil',58.2470,11.4610,None,True,False,'','', 'gullmarsstrand','Hotell vid Gullmarsfjorden i Fiskebäckskil med havsutsikt, spa och egen restaurang.',['Spa','Boende']),
 ('hampholmen','Hampholmens Magasin','lokal','vastkusten','Smögen',58.3570,11.2230,None,False,True,'','hampholmen','hampholmen','Privat festplats i ett gammalt magasin på en liten ö nära Smögen. Kan kombineras med skaldjurssafari och badtunna.',['Egen ö','Skaldjur']),
 ('grebys','Grebys','lokal','vastkusten','Grebbestad',58.6930,11.2560,None,True,True,'','', 'tanum','Helhetspaket i Grebbestad med vigsellokal, fest, boende och transporter. Vigsel kan ske ombord eller på en klippa i skärgården.',['Helhetspaket','Vigsel till havs']),
 ('vaderoarna','Väderöarnas Värdshus','hotell','vastkusten','Väderöarna',58.5760,11.0700,None,True,True,'','', 'vaderoarna','Värdshus i gamla lotsbostäder långt ut i havet utanför Fjällbacka.',['Ytterskärgården','Boende']),
 ('bjorholmen','Björholmen Hotell & Restaurang','hotell','vastkusten','Tjörn',58.0480,11.6100,None,True,False,'','', 'bjorholmen','Hotell och restaurang vid klipporna på norra Tjörn, mellan Kyrkesund och Mollösund.',['Klippor','Boende']),
 ('carlsten','Carlstens Fästning','lokal','vastkusten','Marstrand',57.8880,11.5830,None,False,True,'','carlstens-fastning','', 'Fästningen som tronar över Marstrand, med festlokaler i historisk miljö.',['Fästning','Historisk miljö']),
 ('segelmakeriet','Segelmakeriet på Marstrand','lokal','vastkusten','Marstrand',57.8860,11.5900,None,False,True,'','segelmakeriet-pa-marstrand', '', 'Festlokal i ett gammalt segelmakeri i hamnen på Marstrand.',['Hamnmiljö']),
 ('styrso','Kusthotellet Styrsö','hotell','vastkusten','Styrsö',57.6150,11.7820,None,True,True,'','', 'styrso','Hotell på bilfria Styrsö i Göteborgs södra skärgård, med spa och lokala smaker.',['Bilfri ö','Spa','Boende']),
 ('vinga','Vinga Event','lokal','vastkusten','Vinga',57.6320,11.6040,None,True,True,'','', 'vinga','Göteborgs västligaste ö. Verksamheten ligger i Fyrfolkets by där fyrpersonalen bodde.',['Fyrö','Ytterskärgården']),
 ('bjorko','Seaside Björkö','restaurang','vastkusten','Björkö',57.7280,11.6750,None,False,True,'','', 'bjorko','Festlokal med egen brygga och havsutsikt i Göteborgs norra skärgård.',['Brygga','Skaldjur']),
 ('kyrkor-gbg','Kyrkorna i Göteborgs södra skärgård','vigsel','vastkusten','Styrsö, Donsö, Brännö, Vrångö',57.6190,11.7730,None,False,True,'','', 'kyrkor_gbg','Svenska kyrkan har kyrkobyggnader på sex öar: Styrsö, Donsö, Brännö, Vrångö, Asperö och Köpstadsö. Vigsel utomhus går också att ordna.',['Kyrkvigsel','Ö']),
 ('hovas','Hovås Kallbadhus','lokal','vastkusten','Göteborg',57.6150,11.9300,None,False,False,'https://hovaskallbadhus.se/','hovas-kallbadhus','', 'Kallbadhus på pålar i havet söder om Göteborg.',['Kallbadhus','Havet runt om']),
 ('gottskar','Gottskär Hotell','hotell','vastkusten','Onsala',57.3850,11.9610,None,True,False,'','gottskar-hotell','', 'Hotell vid havet på Onsalahalvön söder om Göteborg.',['Boende','Havsutsikt']),
 ('stenungsogarden','Stenungsögården','lokal','vastkusten','Stenungsön',58.0600,11.8170,None,True,False,'https://stenungsogarden.se/','stenungsogarden','', 'Gård på Stenungsön med fest och boende vid vattnet.',['Gård','Boende']),
 ('gustafsberg','Gustafsbergs','lokal','vastkusten','Uddevalla',58.3360,11.9070,None,True,False,'','gustafsbergs','', 'Sveriges äldsta badort vid Byfjorden i Uddevalla, med fest och boende.',['Badort','Boende']),
 ('uddevalla-batar','Skärgårdsbåtarna Uddevalla','bat','vastkusten','Uddevalla',58.3480,11.9330,None,False,True,'','', 'uddevallabat','Hundraåriga skärgårdsbåtar som tar brudpar och gäster ut i Bohusläns fjordar.',['Sekelskiftesfartyg','Transfer']),
 # Höga kusten
 ('hotell-hoga-kusten','Hotell Höga Kusten','hotell','hogakusten','Sandöverken',62.7960,17.9400,None,True,False,'','', 'hogakusten','Hotell med utsikt över Höga Kusten-bron och Ångermanälven, med spa och plats för fest utomhus.',['Utsikt','Spa','Boende']),
 ('norrfallsviken','Norrfällsviken Rum & Kök','hotell','hogakusten','Norrfällsviken',63.0070,18.5280,None,True,False,'','', 'norrfallsviken','Det lilla hotellet längst ut i skärgården mitt i Höga Kusten, med restaurang och boende.',['Fiskeläge','Boende']),
 ('sankt-petri','Sankt Petri Logen','lokal','hogakusten','Härnösand',62.6320,17.9400,None,False,False,'','sankt-petri-logen-brollopslokal-harnosand','', 'Bröllopslokal i Härnösand, porten till Höga Kusten.',['Festsal']),
 ('blomsterladan','Blomsterladan Härnösand','florist','hogakusten','Härnösand',62.6330,17.9380,None,False,False,'','blomsterladan-harnosand','', 'Florist i Härnösand för brudbukett och dukning.',['Blommor']),
 # Blekinge
 ('tjaro','STF Tjärö','hotell','blekinge','Tjärö',56.1711,15.0494,None,True,True,'https://www.tjaro.com/','', 'tjaro','Naturreservat och ö mitt i Blekinge skärgård, med boende i röda stugor från 1800-talet och restaurang vid bryggan. Öppet april–september.',['Ö','Boende','Sommar']),
 # Gotland
 ('furillen','Fabriken Furillen','hotell','gotland','Furillen',57.7730,18.9200,None,True,False,'','', 'furillen','Hotell i ett före detta kalkbrott på en halvö på norra Gotland. Rå industrimiljö, hav och kalksten.',['Design','Boende']),
 ('faro-kyrka','Fårö kyrka','vigsel','gotland','Fårö',57.9230,19.1290,None,False,False,'','', 'faro','Vit kyrka på Fårö, populär för vigslar med efterföljande fest vid havet.',['Kyrkvigsel']),
 ('visby-domkyrka','Visby S:ta Maria domkyrka','vigsel','gotland','Visby',57.6410,18.2970,None,False,False,'','', 'visbykyrka','Domkyrkan mitt i Visby innerstad. Vigslar på lördagar.',['Kyrkvigsel','Världsarv']),
 ('wisby-hotel','Wisby Hotel Group','hotell','gotland','Visby',57.6390,18.2920,None,True,False,'','wisby-hotel-group','', 'Hotell innanför ringmuren i Visby för bröllopsgäster och fest.',['Innanför muren','Boende']),
 ('gogotland','goGotland','planering','gotland','Visby',57.6370,18.2880,None,False,False,'','gogotland-brollop-gotland','', 'Hjälp att planera bröllop på Gotland, från resa till boende.',['Planering']),
 # Östergötland
 ('st-anna','Skärgårdsbyn S:t Anna','hotell','ostergotland','Sankt Anna',58.3580,16.8420,None,True,False,'','', 'stanna','Stugor och hotellrum vid havet i S:t Anna skärgård, med bistro vid vattnet. Öppet året runt.',['Stugor','Boende']),
]
REG = {
 'stockholm': {'name': 'Stockholms skärgård', 'lat': 59.38, 'lng': 18.55, 'z': 8.6, 'desc': 'Närmare 30 000 öar från Arholma i norr till Landsort i söder. Skärgårdsbåtar går från Strömkajen och Stavsnäs, och många platser når ni inom en timme från stan.'},
 'vastkusten': {'name': 'Bohuslän och Göteborgs skärgård', 'lat': 58.15, 'lng': 11.55, 'z': 8.2, 'desc': 'Kala klippor, fiskelägen och skaldjur. Göteborgs södra skärgård är bilfri och nås med färja från Saltholmen.'},
 'hogakusten': {'name': 'Höga Kusten', 'lat': 62.85, 'lng': 18.2, 'z': 8.6, 'desc': 'Världsarv med världens högsta landhöjning, branta berg ner i havet och små fiskelägen.'},
 'blekinge': {'name': 'Blekinge skärgård', 'lat': 56.18, 'lng': 15.2, 'z': 9, 'desc': 'Lummiga öar med ek och bok, ett biosfärområde med båtturer från Karlshamn och Karlskrona.'},
 'gotland': {'name': 'Gotland och Fårö', 'lat': 57.6, 'lng': 18.6, 'z': 8.2, 'desc': 'Kalkstensklippor, raukar, ödekyrkor och den medeltida staden Visby. Färja från Nynäshamn och Oskarshamn.'},
 'ostergotland': {'name': 'Östgötaskärgården', 'lat': 58.3, 'lng': 16.95, 'z': 9, 'desc': 'S:t Anna, Gryt och Arkösund: mjuka, gröna öar och rikt fågelliv.'},
}
TYPES = {'lokal': 'Festlokal', 'hotell': 'Hotell & boende', 'restaurang': 'Restaurang', 'bat': 'Båt & transfer', 'vigsel': 'Vigselplats', 'planering': 'Planering', 'florist': 'Florist'}
out = []
for r in R:
    (i, n, t, reg, area, lat, lng, g, stay, boat, web, prof, src, desc, tags) = r
    out.append({'id': i, 'name': n, 'type': t, 'region': reg, 'area': area, 'lat': lat, 'lng': lng, 'guests': g, 'stay': stay, 'boat': boat,
                'web': web, 'profile': P.format(prof) if prof else '', 'src': S.get(src, '') if src else '', 'desc': desc, 'tags': tags, 'published': True})
json.dump({'site': {'name': 'Skärgårdsbröllop', 'by': 'Bröllopsguiden'}, 'regions': REG, 'types': TYPES, 'places': out}, open('pub/places.json', 'w'), ensure_ascii=False, indent=1)
print(len(out))

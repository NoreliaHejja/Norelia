---
name: konyvborito
description: Könyv- és termékborító tervezési szabályok + kötelező ellenőrzés (bélyegméret, kontraszt, műfaji jelek). Használd MINDEN új vagy javított KDP/Gentle Life Guides/kifestő/napló borítónál és Etsy borítóképnél, a cover_*.py generátorok előtt és után.
---
# Könyvborító – beépített tudás (forrás: ALLi, Writer's Digest/Reedsy, Self-Publishing School, Authors Media, Written Word Media, Apple Books, 2026-os trendcikkek; összefoglalva 2026-12-14)

## 1. A borító feladata
A borító nem művészet, hanem **címke és ígéret**: 1 másodperc alatt mondja meg a műfajt, a hangulatot és azt, hogy kinek szól. Amazon-találati listán ~160 px széles, mobilon ~80 px → **a bélyegkép a fő teszt** (a teljes méret csak másodlagos).

## 2. Kötelező szabályok
1. **Hierarchia:** cím a legnagyobb (a bélyegen olvasható) → alcím/cover_sub → szerző. Ismeretlen szerző (Clara Linden) neve kicsi. Sorozatnál a sorozatjel azonos helyen.
2. **Max. 2 betűtípus** (nálunk: Caladea talpas + Inter). Egy elem = egy stílus; ne keverj árnyékot, körvonalat, színátmenetet egyszerre.
3. **Kontraszt:** a cím a szürkeárnyalatos változatban is erősen kiválik (cover_check.py ≥ 0,55). Fehér cím világos ablak/ég előtt TILOS → sötétebb képrész vagy finom sötét átmenet.
4. **Hosszú cím:** sortörés értelmi egységenként (nem szóközönként), max. 3 sor; inkább keskenyebb betű, mint kisebb betű.
5. **Egy fókusz:** egy jelenet / egy tárgy; zsúfolt kép a bélyegen „zaj”. Arc nem látszik (AI-hatás + személyiségi jogok).
6. **Műfaji jelek** (saját kategória top 20 bélyegeihez illeszkedjen, de ne másold):
   - Szülői/önsegítő (Gentle): meleg természetes fény, otthoni jelenet hátulról, nyugodt felső harmad, talpas nagybetűs cím VAGY világos papírhatás + egy akcentusszín. Kerüld: stock-mosoly, túl édes rajzfilm.
   - Napló/journal: egyszerű tipográfia, kis vonalas motívum, sok üres tér, egy szín.
   - Rejtvény/nagybetűs (large print): nagyon nagy „LARGE PRINT” jelzés, rácsminta, élénk kontraszt, a darabszám a borítón („100 PUZZLES”).
   - Kifestő: a belső stílus mintája a borítón (ne ígérj többet, mint amit a belív ad – 3 csillag-szabály).
7. **Ígéret = belív:** a borító (és az alcím) csak azt ígéri, ami benne van; korosztály, darabszám egyezzen.
8. **2026-os irány:** kézzel készült hatás (textúra, akvarell, kézírás-akcentus), nagy merész tipográfia; a „tökéletes AI-fényes” kép kerülendő (az olvasók egyre jobban kiszúrják).
9. **Technika (KDP):** lásd books/SOROZAT.md „KDP-kapu” – szöveg ≥0,5 in a vágóéltől, vonalkód-doboz szabad, gerincfelirat 100+ oldaltól.

## 3. Munkamenet (minden borítónál)
1. Előtte: írd le 1 mondatban a műfajt + olvasót + érzést („fáradt anya, megnyugvás, gyakorlati segítség”).
2. Generálás (cover_photo.py / cover_typo.py / kdp_cover.py).
3. **Ellenőrzés:** `python3 scripts/cover_check.py <front.jpg> <scratchpad>/check.png [--cim-sav 0.05-0.40] [sorozat többi borítója...]` → nézd meg a képet:
   - 80 px-es bélyegen olvasható a cím? A szürkén is kiválik? Kontraszt OK?
   - A sorozat többi tagja mellett egy családnak látszik, de megkülönböztethető (szín)?
   - Kitalálja-e egy idegen 2 mp alatt a műfajt?
4. Ha bármelyik NEM: javíts (kép sötétítése a cím mögött, nagyobb/keskenyebb cím, más képrészlet) és ellenőrizd újra. A riportban: „borító-ellenőrzés: OK (kontraszt x,xx)”.

## 4. Nóra tanulási listája (ha ő is tanulná)
Amazon kategória-top 20 mint mintagyűjtemény; ALLi „Beginner's Guide to Book Cover Design” (ingyenes PDF); Writer's Digest „5 Tips for Better Book Cover Typography”; Derek Murphy (Creativindie) videók; Canva Design School.

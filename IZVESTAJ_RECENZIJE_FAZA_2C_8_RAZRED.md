# Matematička i metodička recenzija osmog razreda

Faza 2C, radna grana `fix/matematikon6-8-math-methodology-phase-2`, nacrt PR-a #6. Inventar osmog razreda: **908 jedinstvenih zadataka i 39 lekcija**. Ranije ciljane provere nisu uračunate u potpunu recenziju.

| Pregledana lekcija | Jedinstveni zadaci | Od toga zadaci u proverama |
| --- | ---: | ---: |
| Kratko obnavljanje gradiva 7. razreda | 40 | 0 |
| Razmera duži | 18 | 1 |
| Samerljive i nesamerljive duži | 24 | 1 |
| Proporcionalnost duži | 24 | 1 |
| Talesova teorema | 20 | 2 |
| Slični trouglovi | 25 | 2 |
| Stavovi sličnosti trouglova | 19 | 2 |
| Primene sličnosti | 26 | 2 |
| Sličnost i pravougli trougao | 25 | 0 |
| **Ukupno** | **221 / 908** | **11** |

## Matematički i metodički nalazi

- Obnavljanje. `8r-1`: √81+(−4)=5. Oba primera o hipotenuzi, uključujući `8r-4`, prvo postavljaju jednakost a²+b²=c², zatim zamenjuju poznate dužine, računaju kvadrate i uzimaju pozitivan koren. Formule za površinu sada imenuju figuru, a zadaci preciziraju mernu jedinicu i brojčani unos. Svih šest varijanti pogrešnog sabiranja korena poredi kvadrate dve pozitivne strane. U teoriji je naveden i granični slučaj kad je jedan sabirak nula.
- Razmera duži. Provereni su pretvaranje m–cm–mm, redosled članova, sve varijante podele zbira i skraćivanje. Npr. 24 mm : 6 cm = 24:60 = 2:5. `8-1a` i `8-1b` imaju nesveden ekvivalentni distraktor, ali eksplicitno traže skraćenu razmeru.
- Samerljivost. Primer 8 cm i 12 cm pokazuje meru od 4 cm, a ne samo racionalni količnik. Proverene su iracionalnost √2, √5 i √7, poništavanje zajedničkog korenskog činioca, NZD(18,24)=6 i kriterijum zajedničke mere. Promenljiva dužina u relevantnim izborima ima uslov a>0. U postupcima su korišćeni horizontalni razlomci.
- Proporcionalnost. Provereni su nenulti imenioci, unakrsni proizvodi, izbor pozitivnog rešenja, obrnut redosled u obe razmere i podela zbira. `8-3h` sada izričito pita da li su redovi a i b proporcionalni. U `8-3i` proizvodi 100 i 120 nisu jednaki.
- Tales. U uvodnim zadacima i teoriji je dato gde se nalaze M i N. Na kracima ugla sa temenom O eksplicitno su dati redosled i pripadnost tačaka, a kod trapeza su navedene paralelne osnovice i presek dijagonala. U `8-4k` uklonjen je crtež koji je prikazivao baš korak čiji se izbor traži; konstrukcija ostaje u teoriji. Proverena je paralelnost na renderovanom crtežu i mera odsečaka zadatih odnosom.
- Metodički nalaz za buduću banku: šest varijanti `sw-r7-compare` ima isti znak, šest `sw-r7-error` isti tip greške, a šest `sw-measure-units` uvek isti broj delova. Sadašnji ključevi, identifikatori, opcije i nivoi nisu promenjeni. Varijante se mogu proširiti novim zadacima bez promene značenja postojećih ID-jeva.

## Završetak oblasti Sličnost

- Slični trouglovi. Osnovna lekcija sada koristi isti smer koeficijenta k kao detaljno objašnjenje: odgovarajuća stranica drugog podeljena stranicom prvog. Zadatak koji izričito zadaje recipročan smer zadržava svoj zapis i ključ. Provereni su odgovarajući uglovi, redosled temena, obimi i sličnost pri rotiranju i ogledanju.
- Stavovi. Razlikovani su UU, SUS i SSS; odnos dve stranice i jednak nezahvaćen ugao nisu dovoljni. U ključnim primerima i završnoj stavci SSS prethodno je provereno da dužine čine trouglove, a razmere su prikazane pravim razlomcima.
- Primene. Primeri sa senkama navode istovremeno merenje na ravnom tlu i uspravne predmete. Zadatak `8-7i` pita za visinu stvarnog objekta koji model predstavlja. Provereni su decimalni zarez, pretvaranje jedinica i direkcija razmere plana.
- Pravougli trougao. Navedeno je da su p=BD i q=AD projekcije kateta a=BC i b=AC. Primer visine izvodi h²=pq iz sličnosti, a računi prikazuju pozitivan koren i jedinice. U svim obrnutim zadacima izvodi se p=a²/c, pa q=c−p. Crtež proverava h²=pq i izbegava upisivanje nepoznatog rezultata.
- Zabeleženi su ponavljajući ključevi kod pojedinih familija (SSS kontraprimeri, imenilac razmere plana i poređenje kateta). Ključevi nisu menjani radi kompatibilnosti napretka.

## Dokazi i ograničenja

- Nezavisna provera: `python qa/phase2c/grade8/verify-uvod.py` (Fraction, celobrojni račun, SymPy). Uz `verify-slicnost.py` obuhvata 221 ključ, sve generisane varijante iz ovih lekcija i 11 stavki iz provera. Provereni su i teorija i prikazani primeri. Na učeničkom ekranu provera oblasti Sličnost je 10/10, a najbolji rezultat ostaje posle osvežavanja (`browser-slicnost-check.py`). Godišnja stavka iz Talesa proverena je u banci, ne kao deo cele godišnje provere.
- Lokalni Pages UI: `QA_CHROME=/putanja/do/chromium python qa/phase2c/grade8/browser-lesson.py`. Deset redovnih kartica po lekciji, na desktopu i u emulaciji dodira (1366×768 i 390×844). Provereni su pogrešan/tačan odgovor, nagoveštaj, postupak, razlomak, ćirilica, paralelnost i čuvanje napretka posle osvežavanja. Sintetički profili, bez učeničkih podataka. Nisu testirani fizički telefon, školska tabla ni čitač ekrana.
- Očuvano svih 908 identifikatora, tipova, ključeva, izbora, nivoa i izvora zadataka, svih 39 redosleda grupa i radnih kartica. Banka lekcija nakon oblasti Sličnost nije menjana. Očuvani su ključevi i šema napretka.
- Worker build, Pages build, 131/131 programskih testova, TypeScript, lint (0 grešaka, 6 odranije prisutnih upozorenja) i zasebna regresija sintetičkog skladišta/probnog ispita. Nema spajanja grana, objave niti promene javnog sajta.

**Sledeće:** `snalazenje-u-prostoru`, zadatak `o8-ms-1`. Oblast Sličnost je završena (181 zadatak, 8 lekcija), kao i uvodno obnavljanje (40 zadataka). Ukupno u Fazi 2C: 2135/2822 zadatka, 103/133 lekcije.

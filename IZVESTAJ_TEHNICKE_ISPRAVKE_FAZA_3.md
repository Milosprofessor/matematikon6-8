# Faza 3: prvi tehnički paket

Baza: završetak recenzije 2C–2E na commitu `32a8239d9168a67b44f0a7097ad7a19ab91d0faf`. Ove izmene ne menjaju identifikatore, ključeve tačnih odgovora, izbor zadataka za test ni nazive lokalnih skladišta. Radna grana je odvojena od nacrta PR-a #6 i produkcije.

| Nalaz | Rezultat |
| --- | --- |
| LOG-06, unos sa jedinicama | Provereno 90 jedinstvenih ciljnih zadataka iz evidencije 6. razreda. Broj bez jedinice i tačna navedena jedinica ostaju prihvaćeni; pogrešna veličina ili dimenzija ne prolazi. Precizna konverzija za metričke dužine, površine i zapremine kada je ciljna jedinica deklarisana. Postojeći `t8-9` i dalje prihvata npr. 750 cm za 7,5 m. Kandidati bez potvrđene jedinice ne menjaju se. |
| LOG-08, procena znanja | Čuva se poslednjih 500 pokušaja i po potrebi do 12 starijih relevantnih pokušaja po lekciji. Procena prethodne lekcije nije poništena radom u drugoj lekciji; istorija izgubljena u staroj verziji ne može se rekonstruisati. |
| Poređenje rezultata | Najbolji rezultat je vezan za tačan skup zadataka i njihove ključeve, ne samo za broj kartica. Rezultat otvorenog testa vezuje se za zadatke sa početka testa, i ako se napredak u drugoj kartici promeni. Stari rezultat bez poznatog skupa ostaje u skladištu i prikazan je odvojeno na ulazu u test, bez pripisivanja novom skupu. |
| G7-008, obavezni oblik | `s7-podaci-8` prihvata 21/5 i 42/10, ali ne 4,2 kad zadatak izričito traži razlomak. Ostali zadaci nisu prebačeni na stroži format. |
| CORE-UI01, grafik | Menjanje nagiba, odsečka ili odgovora na pitanje sa grafikona uklanja prethodnu povratnu informaciju. |
| CORE-UI02, ravna mreža | Kod ravnih mreža kupe i valjka sakrivene su neprimenljive kontrole prostornog pogleda; stvarne dimenzije ostaju podesive, a prostorne kontrole se vraćaju pri prelasku na presek ili telo. |
| CORE-P01, delimično | Interaktivne laboratorije učitavaju se na zahtev. U istom Pages okruženju glavni modul je smanjen sa približno 1.225 kB na 1.171 kB (gzip sa 396 kB na 379 kB). Banka je i dalje u početnom modulu, a dobitak nije meren na fizičkom sporom telefonu. |

Evidencija o jedinicama zadržana je kao istorijski dokaz. Njene duplirane redove nije bezbedno preneti automatski: `ot6-2` traži obim u cm, ne stepenima; `ot6-7`, `o6-nt-3` i `o6-nt-7` traže prirodnu vrednost promenljive, pa nisu dobili jedinicu. Ostali kandidati iz heurističkog spiska ostaju za proveru protiv teksta zadatka.

## Provere i ostatak rada

- Worker i Pages build, lint bez grešaka (6 postojećih upozorenja), 142 programska testa. Provera tipova ponovljena je u drugom paketu; vidi ispravku ES2017 ispod.
- `qa/phase3/browser-technical.py`: lokalni Chromium, desktop 1366×768 i emulirani dodir 390×844; pogrešna/ispravna jedinica i osvežavanje, dve provere Racionalnih brojeva sa po deset, ali različitim zadacima (10/10 i 9/10), nezavisni rezultati i očuvana stara istorija, povratna informacija grafika i kontrole ravne mreže.
- Postojeća `qa/critical-storage.py` prošla je na sintetičkim podacima (osvežavanje, ponovno pokretanje, dve kartice, promena razreda, simulacija ispita i očuvana nečitljiva kopija).
- Pristupačna imena napretka, semantika razlomaka i kontrast (UI-002, UI-003, CORE-A01) ostaju za Fazu 5. Ciljane ilustracije su Faza 4. Fizički telefon, školska tabla i čitač ekrana nisu provereni.
- CORE-P01 nije zatvoren: odvojeno planirati deljenje banke i meriti učitavanje na sporom telefonu. LOG-06 nije zatvoren za svu banku: ne dodeljivati jedinice pre potvrde. Nema spajanja niti produkcijske objave.

## Drugi tehnički paket

- **LOG-06:** među 349 dodatnih kandidata potvrđeno je 278 jedinica: 57 za 6, 106 za 7. i 115 za 8. razred. Ukupno 368 dodatno pokrivenih stavki iz oba tehnička paketa, uz ranije deklarisan t8-9. Na 71 kartici je zadržan brojčani format ili se pomenuta jedinica ne odnosi na traženi rezultat (broj mogućnosti, koeficijent uz π ili jedinica date veličine). Prihvaćene i izuzete stavke su u `qa/phase3/verified-units-round2.json`. Izbori, celobrojni koeficijenti i autorske simulacije nisu pretvoreni u unos veličina.
- **Tačnost unosa:** prema deklarisanoj jedinici, npr. prihvatamo 100 l, 100.000 cm³ (uneto kao 100000) ili 0,1 m³ za 100 litara, a ne 100 cm³. Za simboličke zadatke prihvatamo zapis sa odgovarajućom ciljnom jedinicom bez pretvaranja tačnog π u decimalni rezultat. Simboličke konverzije u drugu jedinicu nisu dodate. Programski test obilazi svih 278 stavki, proverava isti odgovor sa i bez jedinice i odbija neželjeni sufiks.
- **CORE-P01:** početna strana više ne preuzima banku lekcija. Pregledač je učitava tek po izboru razreda ili otvaranju direktne adrese. U istom lokalnom Pages okruženju početni JavaScript smanjen je sa 372.425 na 65.731 bajt posle gzip kompresije, oko **82% manje**. Lokalni Worker preuzima 90.713 gzip bajtova na početnoj strani, takođe bez banke. CSS nije predmet ovog merenja. Paket gradiva se i dalje učitava zajedno pri prvom ulasku u gradivo; dalje deljenje po razredima je zasebna optimizacija, ne izmerena dobit na telefonu.
- **Navigacija i kompatibilnost:** direktne adrese, podputanja GitHub Pages-a, izbor pisma i očuvanje rada provereni su nakon razdvajanja. Nevažeća adresa oblasti ili lekcije daje povratak na razred. Ispravljeni su BigInt literali iz prethodnog paketa koji nisu prolazili TypeScript sa ciljem ES2017; ovde je provera ponovljena i prošla.
- **Završne provere paketa:** 144 programska testa, TypeScript, lint (0 grešaka, 6 postojećih upozorenja), Worker i Pages build; hladno učitavanje na oba izlaza i regresije napretka u Chromiumu na desktopu i emuliranom dodiru. Na učeničkom ekranu potvrđeni su prihvatanje 100π l, odbijanje 314 l, provere Racionalnih brojeva sa odvojenim rezultatima i postojeće interaktivne kontrole. Fizička tabla, telefon i čitač ekrana nisu testirani.
- Preostali heuristički predlozi bez potvrđene ciljne jedinice nisu greške po automatizmu; ne uključivati ih bez konteksta. Bez spajanja, promene domena i objave. Faze 4 i 5 ostaju odvojene.

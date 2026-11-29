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

- Worker i Pages build, TypeScript, lint bez grešaka (6 postojećih upozorenja), 142 programska testa.
- `qa/phase3/browser-technical.py`: lokalni Chromium, desktop 1366×768 i emulirani dodir 390×844; pogrešna/ispravna jedinica i osvežavanje, dve provere Racionalnih brojeva sa po deset, ali različitim zadacima (10/10 i 9/10), nezavisni rezultati i očuvana stara istorija, povratna informacija grafika i kontrole ravne mreže.
- Postojeća `qa/critical-storage.py` prošla je na sintetičkim podacima (osvežavanje, ponovno pokretanje, dve kartice, promena razreda, simulacija ispita i očuvana nečitljiva kopija).
- Pristupačna imena napretka, semantika razlomaka i kontrast (UI-002, UI-003, CORE-A01) ostaju za Fazu 5. Ciljane ilustracije su Faza 4. Fizički telefon, školska tabla i čitač ekrana nisu provereni.
- CORE-P01 nije zatvoren: odvojeno planirati deljenje banke i meriti učitavanje na sporom telefonu. LOG-06 nije zatvoren za svu banku: ne dodeljivati jedinice pre potvrde. Nema spajanja niti produkcijske objave.

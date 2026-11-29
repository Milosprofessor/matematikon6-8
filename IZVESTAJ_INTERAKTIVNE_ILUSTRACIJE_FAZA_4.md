# Faza 4: interaktivne ilustracije

Prvi paket na grani `fix/matematikon6-8-interactive-phase-4`, sa početkom na potvrđenom tehničkom commitu `a6fa89da3f0d189855ba7206fb28e80960fe516e`. Nastavak postojećeg MatematikON6–8, bez spajanja ili produkcijske objave.

| Razred i lekcija | Šta učenik dobija |
| --- | --- |
| 6, Zbir uglova u trouglu | Dva klizača za uglove kod A i B menjaju stvarnu geometriju trougla, ne samo brojeve. Kod A, B i C ucrtani su lukovi, zajedno sa računom do 180°. Dinamičke granice ne dopuštaju degenerisan trougao. |
| 7, Pitagorina teorema | Katete se menjaju od 2 do 12 cm. Trougao je nacrtan sa tri prava kvadrata spolja, nad stvarnim stranicama. Postupak ide od standardne jednakosti, kroz zamenu, računanje kvadrata i rešavanje jednačine, do pozitivne dužine u cm. Kada rezultat nije ceo, tačan koren i decimalna aproksimacija ostaju jasno razdvojeni. |
| 8, Talesova teorema | Učenik pomera presek, dok M i N ostaju na odgovarajućim stranicama i MN ostaje paralelna sa BC. Prikaz osvetljava mali trougao i horizontalnim razlomcima poredi tri jednaka količnika. Brzo dugme postavlja presek na polovinu. |

Ilustracije se otvaraju iz odeljka „Istraži menjajući podatke“, odvojeno od kartica i kontrolnih provera. Veće oznake i kontrole rade bez prelaska mišem; na projekcijskom prikazu imaju posebne dimenzije. Nisu menjani sadržaj banke, identifikatori zadataka, tačni odgovori, redosled kartica, lokalno čuvanje ili javni sajt.

## Dokazi

- `tests/interactive-geometry-phase4.test.mjs`: nezavisni vektorski proračun za svih 11.476 dozvoljenih parova uglova, svih 121 parova kateta i 81 položaj Talesovog preseka. Provereni su uglovi, ortogonalnost i spoljašnji položaj kvadrata, jednakost površina, paralelnost i sve tri razmere.
- `qa/phase4/browser-geometry.py`: tri stvarne lekcije kroz Chromium; desktop i emulirani dodir. Proverene su promene oblika, koraci Pitagore, tačno i približno očitavanje, Talesove proporcije, promena pisma i uvećane kontrole u režimu časa. Fizička školska tabla nije testirana.
- 147 programskih testova, TypeScript, lint bez grešaka i oba builda. Nema novih zavisnosti.

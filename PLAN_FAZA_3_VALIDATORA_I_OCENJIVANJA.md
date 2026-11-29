# Plan Faze 3 — zajednički validator, ocenjivanje i pedagoška raznovrsnost

Datum: 29.11.2026.  
Polazna grana: `fix/matematikon6-8-math-methodology-phase-2`  
Pull Request: #6 (nacrt)  
Polazni završni commit Faze 2C: `32a8239d9168a67b44f0a7097ad7a19ab91d0faf`

## 1. Polazno stanje

Faza 2C je završena za 2.822/2.822 jedinstvena zadatka i 133/133 lekcije:
- VI razred: 919 zadataka, 45 lekcija;
- VII razred: 995 zadataka, 49 lekcija;
- VIII razred: 908 zadataka, 39 lekcija.

Ovaj dokument ne menja zaključak Faze 2C i ne predstavlja potvrdu spremnosti za v1.0. U završnim izveštajima ostaju izdvojena pitanja za zasebnu tehničku i pedagošku fazu. Ne ponavljati završenu sadržajnu recenziju bez konkretnog novog nalaza.

## 2. Prioritet P1 — LOG-06: unos odgovora sa mernom jedinicom

### Potvrđeni nalaz

QA evidencija šestog razreda sadrži 97 zapisa u 12 datoteka `units.json`, sa 93 različita ID-ja zadataka. Zabeleženo je da je numerički unos prihvaćen, a odgovarajući unos sa jedinicom odbijen.

Raspodela zapisa:
| Očekivana jedinica | Broj zapisa |
|---|---:|
| ° | 63 |
| cm | 24 |
| °C | 3 |
| °C na sat | 6 |
| dinara dnevno | 1 |
| **Ukupno** | **97** |

Četiri ID-ja se pojavljuju više puta. Dva imaju različite očekivane jedinice:
- `ot6-2`: cm u evidenciji `trougao-vrste`, ° u `uglovi-na-transverzali`;
- `ot6-7`: cm u evidenciji `nejednakost-trougla`, ° u `uglovi-na-transverzali`.

Dva druga ponavljanja imaju istu jedinicu: `ot6-3` (°) i `ot6-4` (°). Zato se evidencija i buduća konfiguracija validatora ne smeju spajati samo po ID-ju. Potreban je kontekst lekcije/zadatka (najmanje putanja oblasti + ID ili drugi stabilan ključ iz stvarnog modela podataka).

### Pravila prihvatanja koja treba sačuvati

1. Zadržati postojeću kompatibilnost: numerički odgovor bez jedinice ostaje prihvaćen tamo gde je do sada prihvatan.
2. Dodati prihvatanje matematički ispravnog broja sa očekivanom jedinicom, sa razmakom ili bez njega gde je to uobičajeno (npr. `7 cm`, `7cm`, `140°`, `−12 °C`).
3. Ne prihvatati pogrešnu dimenziju ili proizvoljan tekstualni sufiks (npr. `7 m` za očekivano cm; `7°` za očekivano cm; `−12 °C` za očekivano cm).
4. Sačuvati tačnost numeričkog poređenja: decimalni zarez, negativne vrednosti, razlomke i postojeće ekvivalentne zapise ne smeju pokvariti izmene parsiranja jedinica.
5. Ne uvoditi automatsko pretvaranje jedinica (npr. cm u mm) dok se ne definiše zasebna pedagoška i tehnička politika.
6. Jedinica se proverava samo kada je eksplicitno tražena u zadatku/modelu. Ne menjati ponašanje ostalih odgovora.
7. Ne uklanjati nasumično slova iz odgovora i ne svoditi svaki unos na prvi pronađeni broj; takav pristup bi mogao da prihvati pogrešne odgovore.

### Obavezna regresiona matrica

Za svaki od 97 zapisa proveriti:
- tačan broj bez jedinice (kompatibilnost);
- isti broj sa očekivanom jedinicom;
- isti broj sa pogrešnom jedinicom;
- isti broj sa proizvoljnim tekstualnim nastavkom;
- negativan broj i decimalni zapis tamo gde su relevantni;
- varijante razmaka i znaka minus.

Posebno proveriti svih 93 različita ID-ja i oba kontekstualna sudara ID-ja. Test mora dokazati da `ot6-2` i `ot6-7` dobijaju jedinicu prema konkretnom zadatku, a ne prema globalnoj mapi ID-jeva.

Pre implementacije pregledati stvarni zajednički tok unosa, model zadatka i ocenjivač. Ne pretpostavljati naziv funkcije niti menjati lokalni parser bez provere svih pozivalaca.

## 3. Prioritet P2 — doslednost numeričkog formata

U izveštaju sedmog razreda zabeleženo je:
- ekvivalentan naučni zapis `2,8e3` prihvata se;
- ekvivalentan razlomak `1/100` prihvata se;
- grupisani zapis `18 000` odbija se, dok zadatak eksplicitno traži unos `18000`.

Ovo nije automatski matematička greška. Potrebno je napraviti inventar dozvoljenih formata po tipu odgovora i uskladiti tekst instrukcije sa ocenjivačem. Ne menjati format globalno ako pojedini zadaci namerno zahtevaju tačan zapis.

## 4. Prioritet P3 — uporedivost provera

Završni izveštaj sedmog razreda navodi potrebu da se razmotri uporedivost rezultata provera različitog obuhvata. Pre izmene bodovanja:
- inventarisati broj i tip stavki, nivoe i maksimalan broj bodova svake provere;
- utvrditi da li su prikazani procenti, bodovi ili nivoi znanja;
- ne porediti sirove bodove iz provera različite dužine kao da su ekvivalentni;
- dokumentovati pravilo normalizacije i proveriti ga na postojećim rezultatima;
- sačuvati istorijske rezultate i postojeće ključeve napretka.

## 5. Prioritet P4 — pedagoška raznovrsnost generisanih porodica

U izveštaju sedmog razreda zabeležene su porodice u kojima sve varijante daju isti odgovor ili ponavljaju isti obrazac greške (npr. `sw-findroot-compare`, `ow-power-compare`). To ne mora biti greška ključa, ali umanjuje raznovrsnost vežbe.

Postupak:
- sačuvati postojeće ID-jeve, ključeve i ranije sačuvane odgovore;
- za svaku porodicu dokumentovati broj različitih odgovora, strategija i tipova distraktora;
- dodavati nove matematički nezavisne varijante ili nove ID-jeve, umesto tihe promene značenja postojećih zadataka;
- proveriti da li se nivo težine zaista menja, a ne samo brojevi;
- zahtevati nezavisnu egzaktnu proveru svih novih varijanti.

## 6. Ograničenja i kriterijumi završetka

- Bez spajanja PR-a #6, menjanja `main`, javne objave ili izmene produkcionog domena.
- Bez resetovanja, brisanja ili migracije učeničkog napretka; sačuvati postojeće localStorage ključeve i šemu.
- Bez izmene ID-jeva, redosleda i ključeva odgovora u postojećim zadacima.
- Posle svake celine: ciljani testovi, puna regresija, TypeScript, lint, Worker i Pages build, browser provera na desktopu i touch emulaciji, storage regresija i QA evidencija.
- Fizički školski uređaj, stvarni telefon, čitač ekrana i rad sa učenicima ostaju zasebne terenske provere. Emulacija nije dokaz fizičke kompatibilnosti.

**Predloženi redosled rada:** P1 (LOG-06) → P2 (format odgovora) → P3 (uporedivost provera) → P4 (raznovrsnost). Prvo implementirati i zatvoriti P1, jer ima konkretne reprodukcije i 97 QA zapisa. Ovaj plan je specifikacija rada, ne tvrdnja da je bilo koja od ovih stavki već ispravljena.

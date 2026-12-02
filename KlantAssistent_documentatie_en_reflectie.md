# KlantAssistent – WerkZeker Nederland

## Korte documentatie

### Wat doet de tool?
De KlantAssistent is een eenvoudige Python-applicatie die medewerkers van het klantcontactcentrum ondersteunt. De medewerker voert per klant een naam, leeftijd, maandelijks bestedingsniveau en klanttype in. De applicatie geeft vervolgens één advieslabel per klant en toont een samenvatting van alle ingevoerde klanten.

De adviezen zijn uitsluitend interne signalen. De applicatie voert geen acties uit, neemt geen besluiten en kent geen rechten toe.

### Hoe werkt de beslislogica?
De applicatie controleert de voorwaarden in deze volgorde:

1. Klanttype is `premium` → **Intensievere begeleiding (complex dossier)**
2. Leeftijd is 67 jaar of hoger → **AOW-check en extra begeleiding**
3. Bestedingsniveau is hoger dan €100 per maand → **Check aanvullende regelingen / samenloop**
4. Geen van bovenstaande voorwaarden → **Standaard dienstverlening**

De volgorde is belangrijk. Als meerdere voorwaarden gelden, wordt alleen het advies met de hoogste prioriteit getoond.

### Hoe gebruik je de applicatie?
1. Zorg dat Python is geïnstalleerd.
2. Open de map waarin `klant_assistent.py` staat.
3. Open een terminal in die map.
4. Start het programma met:

   ```bash
   python klant_assistent.py
   ```

5. Geef aan hoeveel klanten je wilt invoeren.
6. Vul per klant de gevraagde gegevens in. Het klanttype moet `nieuw`, `bestaand` of `premium` zijn.
7. Bekijk de adviezen en de samenvatting in de terminal.

Bij een ongeldige leeftijd, besteding of klanttype vraagt het programma opnieuw om invoer. Bij het bestedingsniveau mag een punt of komma als decimaalteken worden gebruikt.

### Technische opbouw
- Een **dictionary** bevat de gegevens van één klant.
- Een **list** bevat alle ingevoerde klant-dictionaries.
- `verzamel_klant()` verzamelt en controleert de invoer.
- `genereer_advies(klant)` bepaalt het advieslabel.
- `samenvatting(klanten)` toont het aantal klanten en telt de advieslabels.
- `main()` bestuurt de volgorde van het programma.

Er zijn geen externe Python-libraries nodig.

---

## Reflectie

Ik heb de applicatie stapsgewijs opgebouwd. In iteratie 1 heb ik eerst de invoer voor één klant uitgewerkt. De gegevens worden opgeslagen in een dictionary, zodat de naam, leeftijd, besteding en het klanttype bij elkaar blijven. Vervolgens heb ik de beslisregels toegevoegd om één advieslabel terug te geven.

In iteratie 2 heb ik het programma uitgebreid zodat de gebruiker kan aangeven hoeveel klanten worden ingevoerd. Met een list en een for-loop kunnen meerdere klant-dictionaries worden opgeslagen en verwerkt. In iteratie 3 heb ik de code opgesplitst in de functies `verzamel_klant()`, `genereer_advies(klant)` en `samenvatting(klanten)`. Hierdoor heeft iedere functie een eigen taak en is de code overzichtelijker.

In iteratie 4 heb ik gecontroleerd wat er gebeurt bij ongeldige invoer. Eerst kan een gebruiker bijvoorbeeld tekst invullen bij leeftijd, een negatief bedrag invoeren of een niet-bestaand klanttype kiezen. Met try/except en while-loops wordt de gebruiker dan gevraagd de invoer opnieuw te geven. Ook heb ik gecontroleerd dat de leeftijd en het bestedingsniveau als getallen worden opgeslagen.

Als extra uitbreiding heb ik in iteratie 5 een telling van de advieslabels toegevoegd. De samenvatting laat zien hoe vaak ieder advies voorkomt. Dit geeft een uitgebreider overzicht van de ingevoerde klanten.

Een belangrijk aandachtspunt was de prioriteit van de beslisregels. Een klant kan bijvoorbeeld zowel premium zijn als 67 jaar of ouder. Door de voorwaarden in de juiste volgorde met if, elif en else te controleren, krijgt iedere klant toch precies één advies. Ik heb ook rekening gehouden met het verschil tussen `>= 67` en `> 100`, omdat de grenswaarden precies zo in de opdracht staan.

Door de iteraties heb ik de eerste eenvoudige versie uitgebreid tot een applicatie die meerdere klanten kan verwerken, invoer controleert en een overzichtelijke samenvatting geeft.

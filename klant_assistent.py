"""
CODE KICKSTART — KlantAssistent (WerkZeker Nederland)
-----------------------------------------------------

Context:
Dit project is onderdeel van de training Code Kickstart.
Je bouwt een eenvoudige Python applicatie die gegevens van burgers/aanvragers verwerkt
en op basis daarvan één advieslabel genereert.

De tool is beslisondersteunend: het advies is een intern signaal voor de medewerker.
De tool voert geen acties uit, kent geen rechten toe en neemt geen echte besluiten.

Doel:
- Oefenen met Python fundamentals (variables, types, if/elif/else, loops)
- Denken in iteraties
- Vertalen van pseudocode naar Python
- Structureren met dicts/lists en functies (parameters + return)

Spelregels:
- Werk stap voor stap
- Test elke iteratie
- Houd de code leesbaar
- Werk toe naar een werkende terminal-applicatie
"""

print("OUTPUT HELLO")


        if klanttype in GELDIGE_KLANTTYPEN:
            break

        print("Ongeldig klanttype. Kies uit: nieuw, bestaand of premium.")

    # Alle gegevens worden samen opgeslagen in één dictionary.
    klant = {
        "naam": naam,
        "leeftijd": leeftijd,
        "besteding": besteding,
        "klanttype": klanttype
    }

    return klant


# ITERATIE 1: één advies bepalen.
# ITERATIE 2: deze functie kan voor iedere klant in een lijst worden herhaald.
# De volgorde van if/elif bepaalt de vereiste prioriteit.
def genereer_advies(klant):
    """Ontvang een klant-dictionary en retourneer precies één advieslabel."""

    if klant["klanttype"] == "premium":
        return ADVIES_PREMIUM
    elif klant["leeftijd"] >= 67:
        return ADVIES_AOW
    elif klant["besteding"] > 100:
        return ADVIES_BESTEDING
    else:
        return ADVIES_STANDAARD


# ITERATIE 3: de samenvatting is een aparte, herbruikbare functie.
# ITERATIE 5: deze functie telt ook hoe vaak ieder advies voorkomt.
def samenvatting(klanten):
    """Print het aantal klanten en het aantal keer dat elk advies voorkomt."""

    aantallen = {
        ADVIES_PREMIUM: 0,
        ADVIES_AOW: 0,
        ADVIES_BESTEDING: 0,
        ADVIES_STANDAARD: 0
    }

    for klant in klanten:
        advies = genereer_advies(klant)
        aantallen[advies] += 1

    print("\n========== SAMENVATTING ==========")
    print(f"Totaal aantal klanten: {len(klanten)}")
    print("\nAantal keer per advieslabel:")

    for advies, aantal in aantallen.items():
        print(f"- {advies}: {aantal}")

    print("==================================")


# ITERATIE 2: meerdere klanten invoeren met een loop.
# ITERATIE 3: het hoofdprogramma gebruikt de aparte functies.
def main():
    """Start en voert de KlantAssistent uit."""

    print("======================================")
    print(" KlantAssistent - WerkZeker Nederland")
    print("======================================")
    print("Let op: adviezen zijn interne signalen.")
    print("De tool neemt geen besluiten en kent geen rechten toe.")

    # Vraag hoeveel klanten worden ingevoerd.
    while True:
        try:
            aantal_klanten = int(input("\nHoeveel klanten wil je invoeren? "))
            if aantal_klanten < 1:
                print("Voer minimaal 1 klant in.")
                continue
            break
        except ValueError:
            print("Ongeldige invoer. Vul een heel getal in.")

    # ITERATIE 2: alle klant-dictionaries worden verzameld in één lijst.
    klanten = []

    for nummer in range(aantal_klanten):
        print(f"\nKlant {nummer + 1} van {aantal_klanten}")
        klant = verzamel_klant()
        klanten.append(klant)

    # Print per klant precies één advies.
    print("\n========== KLANTADVIEZEN ==========")
    for klant in klanten:
        advies = genereer_advies(klant)
        print(f"Naam: {klant['naam']}")
        print(f"Advies: {advies}")
        print("-----------------------------------")

    # Print het overzicht en de aantallen.
    samenvatting(klanten)


# Dit zorgt ervoor dat main() alleen wordt gestart wanneer dit bestand
# rechtstreeks wordt uitgevoerd.
if __name__ == "__main__":
    main()

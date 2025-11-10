
items = []  


def voeg_item_by():
    """
    Hierdie funksie vra die gebruiker om 'n produk naam en prys.
    Dit voeg die item as 'n tuple (naam, prys) by die 'items' lys.
    """
    naam = input("Voer produk naam in: ")
    while True:
        try:
            prys = float(input("Voer produk prys in (bv. 50.00): "))
            break
        except ValueError:
            print("Voer asseblief 'n geldige numeriese waarde in vir prys.")
    items.append((naam, prys))
    print(f"{naam} is bygevoeg teen R{prys:.2f}.\n")


def vertoon_items():
    """
    Hierdie funksie vertoon al die items in die 'items' lys saam met hul pryse.
    Dit bereken en wys ook die totaal van al die pryse.
    """
    if len(items) == 0:
        print("Daar is geen items om te vertoon nie.\n")
        return
    totaal = 0
    print("\n--- Lys van items ---")
    for item in items:  
        print(f"{item[0]}   R{item[1]:.2f}")
        totaal += item[1]
    print("---------------")
    print(f"Totaal R{totaal:.2f}\n")


def vee_items_uit():
    """
    Hierdie funksie leeg die 'items' lys.
    """
    items.clear()
    print("Al die items is verwyder.\n")


def pos_program():
    """
    Hierdie hoof funksie bevat die 'sentinel loop'.
    Die loop sal voortgaan totdat die gebruiker besluit om die program te verlaat.
    """
    while True:
        print("Kies 'n opsie:")
        print("1 - Voeg item by")
        print("2 - Vertoon items en totaal")
        print("3 - Verwyder alle items")
        print("4 - Verlaat POS")
        
        keuse = input("Voer jou keuse in (1/2/3/4): ")
        
        if keuse == "1":
            voeg_item_by()
        elif keuse == "2":
            vertoon_items()
        elif keuse == "3":
            vee_items_uit()
        elif keuse == "4":  
            print("Verlaat POS. Totsiens!")
            break
        else:
            print("Ongeldige keuse. Probeer asseblief weer.\n")


if __name__ == "__main__":
    pos_program()
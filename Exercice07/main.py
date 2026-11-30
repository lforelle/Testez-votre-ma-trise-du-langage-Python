def square(number):
    """fonction appelée `square` qui prend en paramètre un nombre
    et renvoie le carré de ce nombre."""

    try:
        number = int(number)

    except ValueError:
        try:
            number = float(number)

        except ValueError:
            print("Le paramètre doit être un nombre !")
            return None

    if isinstance(number, (int, float)):    
        return number**2


number = 0
while number != "":
    number = input("Entrer un nombre: ")
    print(square(number))

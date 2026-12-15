# REVERSING A STRING
hero = "spiderman"

# SOLUTION 01: UMKEHR DURCH SLICEN
def reverse_string1(str):
    str_reversed = str[::-1]
    return str_reversed

# SOLUTION 02: UMKEHR ÜBER LISTE
def reverse_string2(str):
    # str in eine liste verwandeln
    liste = list(str)
    # liste umkehren
    liste.reverse()
    # liste wieder zu einem string machen
    str_reversed = "".join(liste)
    return str_reversed

# SOLUTION 03: UMKEHR ÜBER NEGATIVE ITERATION
def reverse_string3(str):
    str_reversed = ""
    for i in range(len(str)-1,-1,-1):
        str_reversed += str[i]
    return str_reversed
 
# MAIN 
print(reverse_string1(hero))
print(reverse_string2(hero))
print(reverse_string3(hero))


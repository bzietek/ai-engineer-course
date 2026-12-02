from collections import Counter 
import string
import itertools

# 1.
# tekst = 'Ala ma kota, a kot ma Alę.'
# # tekst = tekst.lower()
# # tekst = (tekst.replace(',', '')).strip('.').split()


# tekst = tekst.lower()
# tekst = Counter((''.join(znak for znak in tekst if znak not in string.punctuation)).lower().split())
# print(tekst)


# liczniki = {"b": 2, "a": 2, "c": 5, "d": 1}
# liczniki = sorted(liczniki.items(), key=lambda p: (-p[1], p[0]))
# liczniki = dict(itertools.islice(liczniki.items(), 3)) 
# print(liczniki[:3])


# listy = [[[1]], [2]]
# print([x for n in listy for x in n])

# rekordy = [{"miasto": "Kraków", "n": 1}, {"miasto": "Gdańsk", "n": 2}, {"miasto": "Kraków", "n": 3}, {"n": 4}]
# klucz = "miasto"
# wynik = {}

# for rekord in rekordy:
#     if klucz in rekord:
#         if rekord[klucz] in wynik:
#            wynik[rekord[klucz]].append(rekord)
#         else:
#             wynik[rekord[klucz]] = [rekord] 
    

# print(wynik)


# {"a": 1, "b": 2, "c": 1}) == {1: ["a", "c"], 2: "b"}


testowy = {"a": 1, "b": 2, "c": 1}
wynik = {}
for key, value in testowy.items():
    if value in wynik:
        wynik[value] = list(wynik[value])
        wynik[value].append(key)
        # list(wynik[value]).append(key)
    else:
        wynik[value] = key

print(wynik)
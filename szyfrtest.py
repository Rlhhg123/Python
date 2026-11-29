import math

alphabet = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"

word = input("Podaj słowo do zaszyfrowania: ")
while not word or not all(character in alphabet for character in word):
    word = input("Niepoprawna wartość. Podaj słowo do zaszyfrowania WYŁĄCZNIE literami: ")

ch1 = int(input("Wybierz liczbę 1 lub 2: "))
while ch1 != 1 and ch1 != 2:
    ch1 = int(input("Niepoprawna wartość. Wybierz liczbę 1 lub 2: "))

while True:
    try:
        ch2 = int(input("Wybierz dowolną liczbę większą od 0: "))
        while ch2 <= 0:
            ch2 = int(input("Niepoprawna wartość. Wybierz dowolną liczbę większą od 0: "))
        break
    except ValueError:
        print("Liczba musi być całkowita. ")

if ch1 == 1:
    result = math.pi * math.sqrt(ch2)

elif ch1 == 2:
    result = math.e * math.sqrt(ch2)

text = str(result)
text = text.partition(".")[2]

coded = ""

for character, digit in zip(word, text):
    base = ord("a") if character.islower() else ord("A")
    add = chr((ord(character) - base + int(digit)) % 26 + base)
    coded += add

print(f"Zakodowane słowo: {coded} ")
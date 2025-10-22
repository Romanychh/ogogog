text = ""

while True:
    print("\n1. Sisesta tekst")
    print("2. Kärbi servad")
    print("3. Eemalda topeltvahed")
    print("4. Näita pikkust ilma tühikuteta")
    print("5. Välju")

    valik = input("Vali: ")

    if valik == "1":
        text = input("Sisesta tekst: ")

    elif valik == "2":
        if text:
            text = text.strip()
            print("Uus tekst:", text)
        else:
            print("Sisesta tekst kõigepealt")

    elif valik == "3":
        if text:
            while "  " in text:
                text = text.replace("  ", " ")
            print("Uus tekst:", text)
        else:
            print("Sisesta tekst kõigepealt")

    elif valik == "4":
        if text:
            print("Pikkus ilma tühikuteta:", text )
        else:
            print("Sisesta tekst kõigepealt")
#B)
while True:
    nimi = input("Sisesta nimi: ")
    if len(nimi) > 12:
        print("Too long nimi")
        continue
    elif len(nimi) < 4:
        print("Too small nimi")
        continue
    elif not nimi.isalnum():
        print("There's symbols in nimi")
        continue
    if " " in nimi:
        print("There's spaces in nimi")
    else:
        print("Correct nimi")
        break
   
#C)
def normaliseeri_nimi():
    while True:
        sisend = input("Sisesta nimi (ees-/perekonnanimi või ees-/keskmine-/perekonnanimi): ")
        puhastatud = " ".join(sisend.strip().split())
        osad = [osa.title() for osa in puhastatud.split()]
 
        if len(osad) < 2:
            print("Palun sisesta vähemalt ees- ja perekonnanimi.")
        else:
            normaliseeritud_nimi = " ".join(osad)
            print(normaliseeritud_nimi)
            return normaliseeritud_nimi
normaliseeri_nimi()

#for ja while tekstianalüüs
#A
text = input("Sisesta tekst: ").strip()

cleaned_text = ""
prev_space = False

for ch in text:
    if ch.isalpha() or ch.isdigit():
        cleaned_text += ch
        prev_space = False
    elif ch in [' ', '\t', '\n']:
        if not prev_space:
            cleaned_text += ' '
            prev_space = True

print("Algne tekst:")
print(text)
print("Puhastatud tekst:")
print(cleaned_text)

#B

kokku_ridu = 0
tuhjad = 0
luhikesi = 0

while True:
    rida = input("Sisesta rida (tühi rida lõpetab): ")
    if rida == "":
        break
    kokku_ridu += 1    
    puhastatud_rida = rida.strip()
   
    if puhastatud_rida == "":
        tuhjad += 1
    if len(puhastatud_rida) < 5:
        luhikesi += 1

print(f"Kokku ridu: {kokku_ridu}")
print(f"Tühje ridu: {tuhjad}")
print(f"Lühikesi ridu (<5 märki): {luhikesi}")


#C
rida = input("Sisesta nimed komadega: ").strip()

nimed = []
nimi = ""
i = 0
while i < len(rida):
    ch = rida[i]
    if ch == ",":
        nimi_stripped = nimi.strip()
        if nimi_stripped != "":
            nimed.append(nimi_stripped.title())
        nimi = ""
    else:
        nimi += ch
    i += 1

nimi_stripped = nimi.strip()
if nimi_stripped != "":
    nimed.append(nimi_stripped.title())

for n in nimed:
    print(f"Hello, {n}!")

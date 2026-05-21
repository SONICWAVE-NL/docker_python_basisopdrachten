# Opdracht 3 Tekst opslaan
# Naam student:
# Groep:



encrypt = input("Voer een tekst in dat jij wil encrypten:")

encryptedPhrase = ""
for x in encrypt:
    ordItem = ord(x)
    encryptedItem = chr(ordItem+5)
    encryptedPhrase+=encryptedItem

print(encryptedPhrase)
exit()


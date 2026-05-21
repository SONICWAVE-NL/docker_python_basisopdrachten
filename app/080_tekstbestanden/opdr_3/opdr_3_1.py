
encrypted = input("Voer een tekst in dat encrypted is:")

encryptedPhrase = ""
for x in encrypted:
    ordItem = ord(x)
    encryptedItem = chr(ordItem-5)
    encryptedPhrase+=encryptedItem

print(encryptedPhrase)
exit()
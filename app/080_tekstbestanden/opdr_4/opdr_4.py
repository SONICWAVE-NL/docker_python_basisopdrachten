# Opdracht 4 Tekst opslaan
# Naam student:
# Groep:


# Party enquete
partylst = ["1. Wat is je voornaam", "2. Wat is je achternaam", "3. Wat neem je mee aan drank", "4. Wat neem je mee om te eten"]
counter = 1
answers = {}
for party in partylst:
    answer = input(str(counter) + ". " + party + "? ")
    item = party.split()[-1]
    answers[item] = answer
    counter += 1

fo = open('Party Shopping List.txt', 'wt')
for key, value in answers.items():
    fo.write(key + ": " + value + "\n")
fo.write("\n\n")
fo.close()
        


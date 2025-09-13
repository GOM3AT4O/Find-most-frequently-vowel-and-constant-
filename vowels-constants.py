word = input("Enter a word: ")
count1 = 0 
count2 = 0
maxo1 = 0
maxo2 = 0
vow = []
con = []
for i in range(len(word)):
    if word[i] in 'aeiou':
        vow.append(word[i])

    else: 

        con.append(word[i])

counts1  = {}
counts2  = {}
for ch in vow:
    counts1[ch] = counts1.get(ch, 0) + 1
for ch in con:
    counts2[ch] = counts2.get(ch, 0) + 1
try:
    max1 = max(counts1.values())
except ValueError:
        max1  = 0
try :
    max2 = max(counts2.values())
except ValueError:
        max2 = 0
maxo = max1 +max2
print(maxo)




        











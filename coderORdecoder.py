import random
import string
r1= ''.join(random.choices(string.ascii_lowercase, k=3))
r2= ''.join(random.choices(string.ascii_lowercase, k=3))
#a is the message
#e is the split message
#b is code or decode choice
#c is the list to store splited coded or decoded words
#d is each word after coding or decoding

a = input("Enter the Message: ")
e = a.split(" ")

while True :
  b = input("1)code or 2)decode: ")

  if b == "code" or b == "1":
    c = []
    for i in e:
      if (len(i)>=3):
        d = r1 + i[1:]+i[0] + r2
        c.append(d)
      else:
        d = i[::-1]
        c.append(d)

    print(" ".join(c))
    continue

  elif b == "decode" or b == "2":
    c = []
    for i in e:
      if len(i)>= 3:
        d = i[3:-3]
        d = d[-1] + d[:-1]
        c.append(d)
      else:
        d = i[::-1]
        c.append(d)
    print(" ".join(c))
    continue
  else:
    continue


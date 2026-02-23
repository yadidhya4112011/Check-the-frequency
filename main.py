dict = {'Name': 'Aruna', 'Subject': 'computer', 'Age': 'Aruna'}

x = 'Aruna'
count = 0
for key in dict:
    if dict[key] == x:
        count += 1
print("Frequency of", x, "is:", count)
# ages = {"Ayse":20,"Can":10,"Zeynep":21}
# empty={}
# print(ages)
# print(len(ages))
# print(ages["Ayse"])
#
# for key in ages.keys():
#   print(key)
# for value in ages.values():
#   print(value)
#
# for key, value in ages.items():
#   print(key,value)
#
#
# from pipes import stepkinds
from encodings import normalize_encoding

# ages["mehmet"]=30
# ages[0]="onur"

# print(ages["mehmet"])
#
# for key,value in ages.items():
#   print(key,value)


# fruits=["elma","armut","elma","muz","elma","muz"]
# counts={}
# for fruit in fruits:
#   if fruit in counts:
#       counts[fruit]+=1
#   else:
#       counts[fruit]=1
#
# print(counts)
#
#
# def lettertable(text):
#     alphabet = "abcdefghijklmnopqrstuvwyz"
#     count = {}
#     for ch in text.lower():
#         if ch in alphabet:
#             if ch in count:
#                 count[ch] += 1
#             else:
#                 count[ch] = 1
#     for letter in sorted(count):
#         print(letter, count[letter])
#
# sentence = input("enter the sentence: ")
# lettertable(sentence)
#
#
#
# def add_fruit(inventory, fruit, quantity = 0 ):
#     if fruit in inventory:
#         inventory[fruit] += quantity
#     else:
#         inventory[fruit] = quantity
#
# new_inventory = {}
# add_fruit(new_inventory, "strawberries", 10)
# print("apple" in new_inventory)
# print(new_inventory)
# add_fruit(new_inventory, "strawberries", 25)
# print(new_inventory)
#
# def translator(sentence):
#     pirate = {"sir": "matey", "hotel": "fleabag inn",
#               "student": "swabbie", "boy": "matey",
#               "madam": "proud beauty",
#               "professor": "foul blaggart" , "hello": "avast",
#               "students": "swabbies"}
#     result = []
#     for word in sentence.split():
#         if word in pirate:
#             result.append(pirate[word])
#         else:
#             result.append(word)
#
#     return " ".join(result)
#
# print(translator("hello there students"))


grades = {"Ayşe": [85, 92, 78], "Mehmet": [55, 61, 48],
            "Zeynep": [90, 88, 95], "Can": [70, 65, 80]}


def average(scores):
    total = 0
    for score in scores:
        total += score
    return total / len(scores)

def getGrade(mark):
    if mark >= 90:
        return "A"
    elif mark >= 80:
        return "B"
    elif mark >= 70:
        return "C"
    elif mark >= 60:
        return "D"
    else:
        return "F"

def reportGrades(grades):
    for name in grades:
        avg = average(grades[name])
        print(name, round(avg, 1), getGrade(avg))

def  topStudents(scores):
    best = None
    for name in scores:
        if best is None or average(scores[name]) > average(scores[best]):
            best = name
    return best

reportGrades(grades)
print(topStudents(grades))



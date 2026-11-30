# words = ["python", "programmation", "langage", "ordinateur", "apprentissage"]
# vowels = ("a", "e", "i", "o", "u", "y")
# result_list = []

# for word in words:
#     success = 0
#     for letter in word:
#         if letter in vowels:
#             success += 1
#     result = (word, success)
#     result_list.append(result)

# print(result_list)

words = ["python", "programmation", "langage", "ordinateur", "apprentissage"]
vowels = ("a", "e", "i", "o", "u", "y")

result_list = [(word, sum(word.count(letter) for letter in vowels)) for word in words]
print(result_list)

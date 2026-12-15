sentence = (input("Enter the Sentence: "))
characters = len(sentence)
print(f"Number of characters in the above sentence: {characters}")

words = len(sentence.split())
print(f"Number of words in the sentence: {words}")

vowels = 0 
for char in sentence:
    if char.lower() in 'aeiou':
        vowels += 1
print(f"Number of vowels in the sentence: {vowels}")

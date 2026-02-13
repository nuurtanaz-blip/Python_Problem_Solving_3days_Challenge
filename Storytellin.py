# Take input
sentence = input("Enter a sentence: ")

words = sentence.split()
result = []

for word in words:
    # Remove articles
    if word.lower() not in ["a", "an", "the"]:
        # Remove letter 'a' from remaining words
        new_word = word.replace('a', '').replace('A', '')
        new_word = word.replace('the','').replace('THE', '')
        result.append(new_word)

# Join and print
print("Output:")
print(" ".join(result))
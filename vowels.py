word = str(input("Word "))

def num_of_vowels(word):
    count = 0
    for i in word:
        if i in 'aeiouAEIOU':
            count += 1

    print("There are", count, "vowels")
    return count

num_of_vowels(word)
   
s = str(input("Word "))

def reverse_str(s):
    print(s)
    new_s = ''
    for i in range(len(s)):
        char = s[-i-1]
        new_s = new_s + char
    print(new_s)
    return new_s

reverse_str(s)
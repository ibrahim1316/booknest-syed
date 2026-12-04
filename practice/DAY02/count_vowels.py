def main():
    title = input("Enter the title: ")
    print(count_vowels(title))

def count_vowels(title):
    """ This function return the count of vowels present in the given title.hehe"""
    title=title.strip().lower()
    count=0
    for ch in title:
        if(isVowel(ch)):
            count+=1
    return count

def isVowel(ch):
    """ This function return weather the character is vowel or not."""
    return "aeiou".count(ch)==1

main()
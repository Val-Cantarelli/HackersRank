def minion_game(string):
    countVowel = 0
    countConst = 0
    for i in range(len(string)):
        if is_vowel(string[i]):
            countVowel += (len(string) - i)
        else: 
            countConst += (len(string)-i)
                              
    if countConst > countVowel:
        print("Stuart " + str(countConst))
    elif countConst < countVowel:
        print("Kevin " + str(countVowel))
    else:
        print("Draw")                
                
def is_vowel(string):
    vowels = "AEIOUaeiou"
    return string in vowels        
    
       
    
    
if __name__ == '__main__':
    s = "BANANA"
    minion_game(s)
    
    
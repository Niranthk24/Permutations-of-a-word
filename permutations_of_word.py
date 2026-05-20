#setting up
import random
target=input("Enter the word: ")
permutations=[]
lst=list(target)
size=len(lst)
target_set=set(lst)
    
#check if letters are repeated    
def check_rep(z):
    rep=0
    for char in z:
        if z.count(char) != 1:
            rep=1
            break
    if rep==1:
        return True
    else:
        return False
        
#calculate factorial
def factorial(q):
    ans=1
    for i in range(1,q+1):
        ans=ans*i
    return ans

#calculate the number of permutations of the word
def num_of_perms(n):
    if check_rep(target)==False:
        return factorial(size)
    else:
        final=factorial(size)
        for char in target_set:
            final=(final)/(factorial(lst.count(char)))
        return final
        
#form and add the words to the list
def perms(x):
    while len(permutations)!=num_of_perms(x):
        temp_list=list(x)
        word=""
        while len(word)!=len(x):
            y=random.choice(x)
            if check_rep(x)==False:
                if y not in word:
                    word=word+y
            else:
                if y in temp_list:
                    word=word+y
                    temp_list.remove(y)
                    
        if word not in permutations:
            permutations.append(word)
            
    return permutations

#display
print(perms(target))
print(num_of_perms(target))

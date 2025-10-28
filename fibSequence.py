echo "# fibonacci_and_more" >> README.md
git init
git add README.md
git commit -m "first commit"
git branch -M main
git remote add origin https://github.com/RidhimaKoninty/fibonacci_and_more.git
git push -u origin main

import math

def fibSequence(n):
    if(n==0):
        return []
    elif(n==1):
        return [0]
    else:
        fibSequence = [0, 1]
        while(len(fibSequence)<n):
            fibSequence.append(fibSequence[-1]+ fibSequence[-2])
    
    return fibSequence

def findClosestValInFib(n):
    sequence = [0,1]
    while(sequence[-1]<=n):
        sequence.append(sequence[-1]+sequence[-2])
    if(sequence[-1]>n):
        return sequence[-2]
    else:
        return sequence[-1]

def findSumOfFibNumsEqualToN(n):
    fibNums=[]
    N=n
    while(N!=0):
        add = findClosestValInFib(N)
        fibNums.append(add)
        N=N-add
        
    return fibNums






def findClosestValInPowTwo(n):
    sequence = [1]
    while(sequence[-1]<=n):
        sequence.append(sequence[-1]*2)
    if(sequence[-1]>n):
        return sequence[-2]
    else:
        return sequence[-1]

def findSumOfPowTwoNumsEqualToN(n):
    PowTwoNums=[]
    N=n
    while(N!=0):
        add = findClosestValInPowTwo(N)
        PowTwoNums.append(add)
        N=N-add
        
    return PowTwoNums

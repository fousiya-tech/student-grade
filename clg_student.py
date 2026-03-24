print("student grade calcutator:")

language = int(input("Enter language: "))
english = int(input("Enter english: "))
cpp = int(input("Enter cpp: "))
fin_accounts = int(input("Enter fin_accounts: "))
qa = int(input("Enter qa: "))
practicals = int(input("Enter practicals: "))

total =language+english+cpp+fin_accounts+qa+practicals 
average = total / 6

print("Total Marks =", total)
print("Average =", average)

if(average>=80):
    print("A Grade")
elif(average>=70 and average>=79):
    print("B Grade")
elif(average>=60 and average>=69):
    print("C Grade")
elif(average>=40 and average>=59):
    print("D Grade")
else:
    print("E Grade")

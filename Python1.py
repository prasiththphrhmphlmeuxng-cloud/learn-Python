score = int(input("your score =")) 

if score <= 100  :
    print("you get A")
elif score < 80 and score >= 70 :
    print("you get B") 
elif score < 70 and score >= 60 :
    print("you get C")
elif score < 60 and score >= 50 :
    print("you get D")
elif score < 50 and score >= 0 :
    print("you get F")
else :
    print("Error Try agian") 
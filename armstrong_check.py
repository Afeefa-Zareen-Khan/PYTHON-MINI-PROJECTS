print("hello and welcome to this project :::: ")
while True:
    num=input("Enter the number :")
    try:
        num=str(num)
        numt=int(num)
        nums=num.split()
        power=len(num)
        sum=0
        for digits in num:
            digits=int(digits)
            digit=digits**power
            sum=sum+digit
        print(sum)
        if sum==numt:
            print("Armstrong number")
        else:
            print("Ordinary number") 
    except ValueError:
        print("Enter a valid number ::")
    if num.lower().strip()=='stop':
        print("Thankyou you for using my code ::")
        break    
print("=" * 100)
print("","                                     login", sep=">>")
print("=" * 100)
a = str(input("are you redy (yes/no)"))
if a == "yes" :
    for i in range(0 , 10001 , 3):
        print(f"please wait : 10000 %  //  {i} %")
    print("=" * 100)
    print("","                                     login", sep=">>")
    print("=" * 100)
    u = str(input("pls enter user : "))
    p = str(input("pls enter paasword :"))
    while u != "yahya" or p != "yahya" :
        print("error user or password uncorect try again")
        u = str(input("pls enter user : "))
        p = str(input("pls enter paasword :"))
    print("Login successful")
elif a == "no" :
    print("exit")
else :
    print("whaaaaat????")
# print("__________________________________________________________________________")

# number = int(input("enter a number: "))
# print("range:")
# i=0;
# while i<number:
#     print(i)
#     i+=1

#################################
# giai thừa
# a = int(input("enter a number: "))
# giai_thua = 1
# while a>0:
#     giai_thua *= a
#     a -= 1
# print("factorial:", giai_thua)

##################################
# i=0
# while True:
#     a = int(input("enter a number: "))
#     if(a == 1206):
#         print("you entered the correct number, exiting the loop")
#     break
# i += 1
# print("you entered:", a)

#####################
otp = 1234
tried_time = 0
while tried_time < 3:
    user_input = int(input("enter your otp: "))
    if user_input == otp:
        print("you entered the correct otp, exiting the loop")
        break
    else:
        print("you entered the wrong otp, please try again")
        tried_time += 1

####################

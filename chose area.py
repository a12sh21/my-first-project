area = input("chose an area: (istanbul) , (izmir) , or (bursa)\n")
if area.lower() == "istanbul":
    print ("you chose istanbul")
elif area.upper() == "BURSA":
    print ("you chose bursa")
elif area.lower() == "izmir":
    print ("you chose izmir")
else :
    print (f"sorry , {area} your area in not in the list")
    print()
    print()
 
#we can short it using or in one line not useing elif like in the example
area = input("chose an area: (istanbul) , (izmir) , or (bursa)\n")
if area.lower() == "istanbul" or area.upper() == "BURSA"  or area.lower() == "izmir": print (f"you chose {area}")
else :
    print (f"sorry , {area} your area in not in the list")
   


name = input("enter your name:" )
code = input("enter your password" )
if name.lower() == "shalizi" and code == "ZAHER" :
    print ("welcome back")
else :
    print ("name or password are wrong")
    # and     we use it we prove the condaitions like in the example above 
 print()
 print() 

 
    is_afghan = input("are you afghan? type [yes] or [no]\n ").lower()
    if is_afghan == "yes":
          print("good, that's the first step")
          is_18 = input("are you 18? type [yes] or [no]\n ").lower()
          if is_18 == "yes" :
           print("you can have ID")
          else :
           print("sorry , you can't have an ID you are under 18")
    else :
        print("sorry , you are not an afghan")
            
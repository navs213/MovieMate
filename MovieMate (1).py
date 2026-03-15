    #Classes and functions made:
import mysql.connector
import ast
mydb=mysql.connector.connect(user='root',host='localhost',database='mate',password='jogenno3')
mycursor=mydb.cursor()





#SIGN-IN :
        
        

print("")
print("-------------------------")
print("| WELCOME TO MOVIE MATE! |")
print("-------------------------")
print("")
mycursor.execute("select UserID from user")
userlist = mycursor.fetchall()
watched=""
        
l=len(userlist)
flag=False
print("")
nm=(input("Please enter your username:"))
print("")
for i in range(0,l):
    if str(userlist[i][0])==nm: 
        flag=True
        print(f"Welcome back '{nm}'")
        print("")
        break
while flag==False:
    print("You do not have an account. Would you like to create an account? (Yes/No)")
    
    acc=input()
    acc=acc.capitalize()
    if acc=="Yes" or "Y":
        print("")
        newname=input("Please enter your name:")
        while True:
            nm=(input("Please enter your desired username:"))
            mycursor.execute("select UserID from user")
            idlist=mycursor.fetchall()
            list_idlist = [i[0] for i in idlist]
            if nm in list_idlist:
                print("")
                print(f"The username '{nm}' already exists! Please enter another username!")
            elif nm=="'" or nm=='"':
                print("Quotation marks are not allowed in the username, please enter a new username!")
                print("")
            else:
                break
        
        mycursor.execute("SELECT DISTINCT City from theatre")
        cities = mycursor.fetchall()

        
        print("\n".join([str(i + 1) + '. ' + c[0] for i, c in enumerate(cities)]))
        print("")
        print("Please select your current city:")
        while True:
            loc=input()
            try:
                loc=int(loc)
                if loc > len(cities) or loc < 1:
                    print("Please enter a valid choice!")
                else:
                    break
            except:
                print("Please enter an integer!")

        

        newloc = [c[0] for c in cities][loc - 1]
        sql="insert into user(Name,UserID,City,WatchHistory)values(%s,%s,%s,%s)"
        val=(newname,nm,newloc,watched)
        mycursor.execute(sql, val)
        mydb.commit()
        print("")
        print("Welcome,",newname,'!')
        break

    elif acc=='No' or "N":
        print("Please create an account to use our services!")
    else:
        print("Please enter 'Yes' or 'No'")

t=0
def account():
    while True:
        print("Would you like to view your account? ('Yes/No')")
        g=input()
        if g.lower()=="yes" or g.lower=="y":
            print("")
            sel=f"select * from user where UserID='{nm}'"
            mycursor.execute(sel)
            d=mycursor.fetchall()
            print("")
            print("--------------------------------------------------")
            print("Movie Mate account")
            print("--------------------------------------------------")
            print("")
            print(f"Name : '{d[0][0]}'")
            print("")
            print(f"Username : '{d[0][1]}'")
            print("")
            print(f"City : '{d[0][2]}'")
            print("")
            print(f"Watch History : '{d[0][3]}'" )
            print("")  
            print("--------------------------------------------------")
            print("")  
            break
    
        elif g.lower()=="no" or g.lower=="n":
            break
        else:
            print("Please enter a valid choice!")

account()



                
   



          
print("")
print("Here are the available movie theatres in your city:")
print("")
mycursor.execute(f'select City from user where UserID="{nm}"')
city=mycursor.fetchone()[0]
mycursor.execute(f'select Name, Location from theatre where City="{city}"')
theatres = mycursor.fetchall()

# print(cities[result])

for n, t in enumerate(theatres):
    print(f"{n + 1}. ", end='')
    print(f"{t[0]}: {t[1]}")
    mycursor.execute(f'select  distinct Movie from availability where Theatre="{t[0]}"')
    movies = mycursor.fetchall()
    print(f"{[i[0] for i in movies]}")
    print('\n')
print(f"Please enter your preferred theatre ({'/'.join([str(i + 1) for i in range(len(theatres))])}):")
while True:
    th=input()
    try: 
        th=int(th)
        if th<1 or th>len(theatres):
            print("Please enter a valid choice!")
        else:
            break
    except:
        print("Please enter an integer!")
theatre = theatres[th - 1][0]
mycursor.execute(f'select distinct movie from availability where Theatre="{theatre}"')
movies = mycursor.fetchall()
print("")
print(f"These are the available movies at {theatres[th - 1][0]}:")
print([i[0]for i in movies])
print("")


mov=None
while True:
         print("Please enter your preferred movie:")
         mov=input()
         mov=mov.upper()

         if mov not in [i[0].upper() for i in movies]:
             print(f"The movie '{mov}' does not exist, please enter an available movie!")
         else:
             mov = [i[0].upper() for i in movies].index(mov)
             break
         



    



#MOVIE CALENDAR :

print("")
print("")
movie = movies[mov][0]
mycursor.execute(f'select * from availability where Theatre="{theatre}" and movie="{movie}"')
showtimes = mycursor.fetchall()
print(f"The movie {movie} is available in {theatre} on these dates:")
for i, m in enumerate(showtimes):
    print(f"{i + 1}. {m[2]} - {m[3]}")
print("")
print(f"Please select your preferred show ({'/'.join([str(i + 1) for i in range(len(showtimes))])}):")
while True:
    date=input()
    try:
        date=int(date)
        if date<1 or date>len(showtimes):
            print("Please enter a valid choice!")
        else:
            break
    except:
        print("Please enter an integer!")

k=date-1
u=showtimes[k]
print(f"You have selected {movie} for the show {u[2]} - {u[3]}")
seats = ast.literal_eval(u[4])



def disp_seat_matrix(seats):
    
    print("                      Screen")
    print("----------------------------------------------------")
    print("")
    print("    1    2    3    4    5    6    7    8    9    10")
    for index, row in enumerate(seats):
        if index==0:
            print(chr(index+65), row,end='      ',)
            print(" Classic: ₹300")
            
        elif index==4:
            print("")
            print(chr(index+65), row,end='      ',)
            print(" Silver: ₹350")
            
        elif index==7:
            print("")
            print(chr(index+65), row,end='      ',)
            print(" Gold: ₹400 ")
        else:
            print(chr(index+65), row)

# seats = list()
def book(seats, x, y):
    if seats[y - 1][x - 1] == 'X':
        return False, seats
    seats[y - 1][x - 1] = 'X'
    return True, seats

'O is open seat, X is booked seat'
print("")
print("How many seats would you like to book?")
while True:
    ns=input()
    try:
        ns=int(ns)
        if ns<1 or ns>100:
            print("Please enter a valid choice!")
        else:
            break
    except:
        print("Please enter an integer!")
disp_seat_matrix(seats)
tcost=0
slist=[]
for i in range(0,ns):
    success = False
    while success == False:
        print("Which seat do you want to book?")
        while True:
            print("Enter Row (ABCD....):")
            z = input()
            z=z.upper()
            if z.isalpha():
                y=(ord(z))-64
                if y>0 and y<=len(seats):
                    break
                else:
                    print("Please enter a valid seat!")
            else:
                print("Invalid seat entry, please enter a valid entry")
            
            
            
                    
        while True:
            print("Enter Seat Number:")
            x=input()
            try:
                x=int(x)
                if x<1 or x>len(seats[0]):
                    print("Please enter a valid choice!")
                else:
                    break
            except:
                print("Please enter an integer!")
        slist.append((z,x))

        if(y<5):
            cost=300
            group="Classic"
        elif y<8 :
            cost=350
            group="Silver"
        else:
            cost=400
            group="Gold"

        tcost=tcost+cost


        success, seats = book(seats, x, y)
        if not success:
            print("This seat is already booked, please select another seat!")

        print("")
        print("Seat number(s): ",z,x)
        print("Cost is ₹",cost)
        print("")







print("")

    

mycursor.execute(f'update availability set SeatMap="{str(seats)}" where movie="{movie}" and theatre="{theatre}" and Datevar="{u[2]}" and Timing="{u[3]}"')
disp_seat_matrix(seats)

print("")
print("Seat number: ",slist)
print("Cost is ₹",tcost)
print("")


#FOOD/BEVERAGES :
item=None
s=0
r=[]
def food(p):
    for i in p:
        print(i,":",p[i])
    global item
    global s
    global r
    while item not in p:
        print("")
        print("Please enter your preferred food/beverage:")
        item=input()
        item=item.title()
        if item not in p:
            print("Please enter an available food/beverage!!")
        else:
            r.append(item)
            print("")
            print("")
            print("Your order is:",item)
            print("Price of",item,"is",p[item])
            s=s+p[item]
            print(f"Total price of items is {s}")
            item=None
            break

print("Would you like any food or beverages?")
popcorn=input()
popcorn=popcorn.capitalize()
if popcorn=='Yes' or popcorn=="Y":
    print("")
    print("Please choose from our menu:")
    print("")
    menu={'Salted Popcorn':150, 'Caramel Popcorn':250, 'Coke':95,'Momos':120,'Nachos':60}
    food(menu)
    while True:
        print("")
        print("Would you like to order more? (Yes/No)")
        ch=input()
        if ch.lower()=="no" or "n":
            break
        else:
            print("")
            food(menu)
    print("")
    print("Total movie cost (Seat + food):",tcost+s)
    print("")


#PAYMENT OPTIONS :
booked=True
while True:
    print("Would you like to proceed to payment? (yes/no)")
    confirm=input()
    print("")
    confirm=confirm.capitalize()
    if confirm == "No" or confirm=="N":
        print("We would love to see you some other time!")
        booked=False
        break
    elif confirm == "Yes" or confirm=="Y":
        myrecord=mycursor.execute(f'Select WatchHistory from user where UserID="{nm}"')
        a=mycursor.fetchall()
        h=a[0][0]+movie+","
        

        abc="update user set WatchHistory=%s where UserID=%s"
        vul=(h,nm)
        mycursor.execute(abc,vul)

        print ("Your total bill is :",tcost)

        
        pay = ['UPI', 'Card']
        print("Payment options: ",pay)
        print("")
        print("Please select your preferred mode of payment(1/2): ")
        while True:
            way=input()
            try:
                way=int(way)
                if way<1 or way>2:
                    print("Please enter a valid choice!")
                else:
                    break
            except:
                print("Please enter an integer!")

        
        print("")
        while True:
            if (way == 1):
                print ("Please scan the QR code")
    
                print ('''
                            .  ...... ... .. .
                            ...  ......  .  ..
                            ...  ......  .. ..
                            ...          .. ..
                            ..     ...       .
                            . 
                            ...  ....  .... ..
                            . . ...... . .   .
                            .. .. .. ... . . .
                            . ... .. ..    . .
                            .. ... ... ... ...''')
                break

            elif (way == 2):
                print("")
                print("Please click on the given link to access our payment portal")
                print("")
                print("https/:moviemate/payment/portal.in")
                break
    
            else:
                print("Please enter a valid choice!")
        break
    else:
        print("Please enter a valid choice!")
        

#MOVIE TICKET DISPLAY :

    

if booked:
    mydb.commit()
    print("")
    print("Would you like to view your ticket? (Yes/No)")
    view=input()
    view=view.capitalize()
    while True:
        if view=="Yes" or view=="Y":
            print("")
            print(f"Your movie ticket for {movie} is given below:")
            print("")
            print("")
            print(f"-----------------------------------------\n|Movie Mate E-Copy of Movie Ticket|\n-----------------------------------------\nName           :{nm}\nMovie          :{movie}\nTheatre        :{theatre}: {theatres[th - 1][1]}\nDate           :{u[2]}\nSeat No.       :{slist}\nTime Slot      :{u[3]}\nFood/Beverage  :{r}")
            break
        elif view=="No" or view=="N":
            print("Thank you for using our services!")
            break
        else:
            print("Please enter a valid choice!")
        break
else:
    pass

print("")
account()

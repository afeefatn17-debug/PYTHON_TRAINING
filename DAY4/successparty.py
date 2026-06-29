#attantand=int(input("entre:"))
#day=" sun","mon","tue","wed","thu","fri","sat"
#d=input("entreday")
#if d in ("mon","tue","wed","thu") and 700<=attantand<=1000 or d in ("fri","sat","sun") and 1200<=attantand<=1500 :
#    print("sucesss")
#else:
#    print("not")


#day=input("entre day").strip() # strip remove the forwaed and backword spaces
# remove leading and 

#day=("Sun","Mon","Tue","Wed","Thu","Fri","Sat")
#d=input("enter day")
#amount=int(input("enter amount"))
#def party(day,amount):
#    if day in ("Mon","Tue","Wed","Thu") and 700<amount<=1000 or day in ("Fri","Sat","Sun") and 1000<amount<1500:
#        return "party succesfull"
#    else:
#        return "party unsucessfull"
#print(party(d,amount))

###############

day=input("day").strip()  #strip-remove leading and trailing function
attendees=int(input("no"))
def PartySuccessfulClassifier(day,attendees):
    weekdays=['MON','TUE','WED','THUR']
    weekends=['FRI','SAT','SUN']
    if day not in weekdays and day not in weekends:
        return 'INVALID DAY'
    if attendees<0:
        return 'INVALID ATTENDEES'
    if day in weekdays:
        if 700<=attendees<=1000:
            return 'Successfull'
        else:
            return "Unsuccessfull"
    if day in weekends:
        if attendees>=1500:
            return 'Successfull'
        else:
            return "Unsuccessfull"
a=PartySuccessfulClassifier(day,attendees)
print(a)
    
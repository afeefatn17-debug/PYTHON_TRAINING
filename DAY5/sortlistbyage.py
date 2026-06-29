people=[("d",25),("z",21),("c",26)]

sorted_people=sorted(people,key=lambda x: x[0])
                     #      x[1]==why 0th and 1st position here age in 1st
print(sorted_people)
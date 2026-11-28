field1=86
field2=25
field3=23
field4=82
field5=12

total=field1+field2+field3+field4+field5
average=total/5

print("total harvest : ",total,"kg")
print("Average per field : ",average,"kg")



price_per_kg=15
earnings=total*price_per_kg
print("TOTAL EARNING :RS",earnings)


total=580
bag_size=25

bags=total//bag_size
leftover=total%bag_size
print("Full bags : ",bags)
print("leftover : ",leftover)



last_year=560
print("Better than last year? :", total > last_year)
print("Same as last year? : ",total == last_year)
print("At least as good? : ",total>=last_year)


total+=30
print("After bonus crops" ,total,"kg")
total-=15
print("After seed reserve",total,"kg")
bags=total//5
print("final bags packed",bags)

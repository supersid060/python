l1=(1,2,3)
l2=("a","b","c")
l3=list(zip(l1,l2))
print(l3,"\n")
list1=[10,20,30,40]
list2=[100,200,300,400]
for x,y in zip(list1,list2[::-1]):
    print(x,y)
stocks=["reliance","infosys","tcs"]
prices=[4322,3343,24142]
new_dict={stocks:prices for stocks,prices in zip(stocks,prices)}
print("\n{}".format(new_dict))
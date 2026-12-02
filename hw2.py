import matplotlib.pyplot as plt
### 1. traffic
cph=[100,70,50,60,55,150,90,40,30]
h=[1200,1300,1400,1500,1600,1700,1800,1900,2000]
plt.bar(h,cph)
plt.plot(h,cph)
plt.legend()
plt.title("Traffic Data") 
plt.xlabel("Time")
plt.ylabel("Cars/hr")
plt.show()
####
numbers=[
    75, 49, 2, 78, 49, 1, 54, 13, 9, 97,
    77, 23, 100, 96, 25, 6, 97, 63, 8, 22,
    17, 64, 47, 48, 43, 42, 73, 66, 71, 77,
    65, 2, 92, 75, 96, 81, 48, 35, 96, 96,
    11, 83, 50, 73, 92, 88, 59, 72, 2, 22
]
bins=[0,30.5,50.5,70.5,90.5,100]
#labels=['0-30','31-50','51-70','71-90','91-100']labels=labels
plt.hist(numbers,bins,histtype="bar",rwidth=0.8)
plt.show()
###
days=[1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30]
steps=[
    13476, 4824, 3409, 7506, 7012, 6657, 5286, 4679, 11935, 4424,
    12674, 9912, 3520, 3488, 4535, 6582, 6811, 11279, 12863, 3434,
    12195, 6257, 13647, 11928, 9873, 6611, 10359, 12654, 7557, 3106
]
plt.plot(days,steps)
plt.xlabel('Days')
plt.ylabel('Steps')
plt.scatter(days,steps)
plt.show()
####
prices=[19.7,50.7,12.4,5.2,12]
costs=['Entertainment','Rent','Food','Savings','Transport']
colours=['b','m','r','c','g']
plt.pie(prices,labels=costs,colors=colours,startangle=90)
plt.show()
###
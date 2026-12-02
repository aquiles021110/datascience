import matplotlib.pyplot as plt
x=[4,5,6,7,8,9,10,11,12,13,15,17,18,20]
y=[12,4,15,16,16,19,20,19,10,12,11,8,7,20]
plt.figure()
plt.subplot(221)
plt.plot(x,y,color='blue')
plt.subplot(223)
plt.scatter(x,y)
plt.subplot(222)
plt.bar(x,y)
### stackplot
days=[1,2,3,4,5]
eating=[30,42,55,53,65]
sleeping=[15,14,22,20,10]
working=[18,20,35,35,29]
freetime=[2,3,5,2,7]
plt.subplot(224)
plt.stackplot(days,eating,sleeping,working,freetime,colors=['m','g','c','r'])
plt.show()
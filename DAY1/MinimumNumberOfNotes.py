# Generate min no.of notes
#N=242 #static ip
N=int(input("N: "))
# Division of 100
c100=N//100
N=N%100
# Division of 50
c50=N//50
N=N%50
# Division of 20
c20=N//20
N=N%20
# Division of 10
c10=N//10
N=N%10
# Division of 2
c2=N//2
N=N%2
# Division of 1
c1=N

tot=c1+c2+c10+c20+c50+c100
print(tot)
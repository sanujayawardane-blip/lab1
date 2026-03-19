import random
import time

#create cashier to handle random number of customer
cashier = 0
customer=0
ticks = 360 # simulate 6 hours, 3600 seconds / 10=360"minutes"
# statistics of how cashier operate during simulation
idletime = 0
max_cashier=0
numofserved=0
max_idletime=0

while ticks>0:
    if random.randint(0,100)%5==0: # randomly decide if a new customer arrives(every 5th = 20% chance)
        customer +=1
        cashier +=1
        if cashier> max_cashier:
            max_cashier = cashier# update maximum
            
            time.sleep(0.1)# simulate passing of time
            if cashier>0:
                idletime=0 # cashier has customers, rest idle time
                if random.randint(0,2)==0:#randomly decide if customer service is ready (1 in 3 chance)
                    cashier -=1# remove one customerfrom the queue
                    numofserved+=1
                    
                elif cashier ==0:
                    idletime +=1 # no customer in queue, increase idle time
                    if idletime > max_idletime:
                        max_idletime=idletime # update maximum idle time
                    print(ticks, cashier*"*")

                    ticks -= 1 #remove one "minute"from simulation

print(f"simulation ended with{cashier} customer in queue.")
print(f"simulation served:{numofserved}customers.")
print(f"simulation's maximum numbers of customers in queue:{max_cashier}")
print(f"simulation's maximum idletime : {max_idletime}minutes.")    
                        


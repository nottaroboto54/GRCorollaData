import matplotlib.pyplot as plt
import matplotlib.ticker as ticker

#testing1
#Notes Deleted all starting values below 80.0 throttle position % to ensure values started at 0 seconds at full throttle
# deleted all values below the lowest and above the maximum speed for each run
# using 9 runs with new spark plugs due to data issues with run 3 and 5, and using an extra run with new plugs to replace one of the bad runs (marked as run 9)
#
#For old spark plugs, runs 2 and 6 were discarded due to data issues, so only 8 runs used for old spark plugs

new_plugs = ['New_pass_1.csv','New_pass_2.csv','New_pass_4.csv','New_pass_6.csv','New_pass_7.csv','New_pass_8.csv','New_pass_9.csv','New_pass_10.csv','New_pass_11.csv']
old_plugs = ['Old_pass_1.csv','Old_pass_3.csv','Old_pass_4.csv','Old_pass_5.csv','Old_pass_7.csv','Old_pass_8.csv','Old_pass_9.csv','Old_pass_10.csv']

new_time = []
tnt = []
new_speed= []
tns = []
old_time = []
tot = []
old_speed= []
tos = []
ls = [] #lowest speed of each pass
hs = []

TIME = 0  #position of "time" marker
SPEED = 4 #position of "Vehcile Speed" marker

speedlast = -1

st = 0 #speed temp
tt = 0 #time temp
time_first = 0 #fist time reading. subtract from all times to start at 0
c = 1 #count for averaging each mph and time

lowest = -1 # for recording the lowest speed of each run
highest = -1 # for recording the highest speed of each run

state = False
fig, ax = plt.subplots()
ph = 0

def sp(new_plugs):
    for i in range(len(new_plugs)):
        del new_time[:]
        del new_speed[:]
        st = -1
        tt = -1
        speedlast = -1
        time_first = -1
        with open(new_plugs[i],'r') as f:
            next(f)
            lowest = -1
            highest = -1
            
            time_first = -1
            
            
            for j in f:
                j = j.split(',')
                if(speedlast == -1):  #setup speed: if first time seeing this speed
                    speedlast = int(j[SPEED])
                    st = float(j[SPEED])
                    tt = float(j[TIME])
                    c = 1
                    if(lowest == -1):
                        lowest = int(j[SPEED])
                    if(highest == -1):
                        highest = int(j[SPEED])
                    
                    
                    #new_speed.append(st)
                elif(speedlast == int(j[SPEED])): #setup speed: if the speed is the same as last
                    st = (st + float(j[SPEED]))
                    tt = round(float(f'{((tt + float(j[TIME]))):.2f}'))
                    c += 1
                    if(int(j[SPEED]) < lowest):
                        lowest = int(j[SPEED])
                    if(int(j[SPEED]) > highest):
                        highest = int(j[SPEED])
                else:                                  #append the averaged data to the string
                    
                    new_speed.append(int((int(st)/c)*0.621371))
                    tt = round((float(f'{((tt + float(j[TIME])))/c:.2f}')))
                    if time_first == -1:
                        time_first = tt
                    new_time.append((tt-time_first)*.001)
                    speedlast = -1
                    tt = 0
                    c = 1
            


        #print(i+1)
        #print(new_speed)
        #print()
        tns.append(new_speed.copy())
        tnt.append(new_time.copy())

        
        
        #print(new_time)
        #########################for debuging each set of runs (old vs new)  plt.plot(new_time,new_speed,label=f'Pass {i+1}')
        #print()
        #tnt.append(new_time)
        #tns.append(new_speed)
        #ls.append(int(lowest*0.621371))   #speed in MPH
        #hs.append(int(highest*0.621371))  #speed in MPH
        ls.append(lowest)   #speed in MPH
        hs.append(highest)  #speed in MPH

#tns.append(new_speed)
                
    #print(new_time)
    
#print(tns)
#print()




print('-------------------------------- Spark Plugs Data --------------------------------')

## Old 85 = 10.97
## New 85 = 10.89
## Difference = 0.08 seconds faster with new spark plugs on average
## using linear interpolation between points to find time at 85 mph for each run
# y = y1 + ((x - x1)/(x2 - x1)) * (y2 - y1)
# where y is time at 85 mph
# x is 85 mph
#
# x1 is speed just below 85 mph
# y1 is time at speed just below 85 mph
# x2 is speed just above 85 mph
# y2 is time at speed just above 85 mph
time = 10.722 + ((85 - 83.875)/(86.25 - 83.875)) * (11.243 - 10.722)
print(f'Old time to 85mph:{round(time, 3)}')
print()
# y = y1 + ((x - x1)/(x2 - x1)) * (y2 - y1)
time = 10.717 + ((85 - 84.556)/(86.889 - 84.556)) * (11.243 - 10.717)
print(f'New time to 85mph:{round(time, 3)}')
print()
print(f'Difference in time to 85mph: {round((10.969 - 10.817),3)} seconds faster with new spark plugs on average')
print()

def avg(tns, tnt,r='0'):
    read = 25
    # Use zip(*list_of_lists) to transpose the list.
    # zip returns iterators for each "column".
    transposed_lists = zip(*tns)

    # Iterate through the transposed "columns" and sum each one
    column_sums = [sum(column) for column in transposed_lists]
    #print(f"Sums of all columns: {column_sums}")
    i = 0
    k = len(tns)
    nsl = []
    while i < read:
        #print(f"Average speed at index {i}: {(column_sums[i]/k):.2f}")  #####Gets the average speed at each index
        nsl.append(round((column_sums[i]/k), 3))
        i += 1
####   #print(nsl)  # Final average speed list for new spark plugs

    # Time averages calculated above are stored in ntl list
    transposed_lists = zip(*tnt)

    # Iterate through the transposed "columns" and sum each one
    column_sums = [sum(column) for column in transposed_lists]
    #print(f"Sums of all columns: {column_sums}")
    i = 0
    k = len(tns)
    ntl = []
    while i < read:
        #print(f"Average speed at index {i}: {(column_sums[i]/k):.2f}")  #####Gets the average speed at each index
        ntl.append(round((column_sums[i]/k), 3))
        i += 1
#####print(ntl)  # Final average time list for new spark plugs

    # i = 0
    # while i < len(ntl):
    #     #plt.plot(ntl,nsl)
    #     i += 1
    #print(ntl)
    #print(nsl)
    plt.plot(ntl,nsl,label=f'{r}')
################################################################### final code execution starts here #####################################################################

sp(old_plugs)
avg(tns,tnt, 'Old Spark Plugs')

sp(new_plugs)
avg(tns, tnt, 'New Spark Plugs')
#########################################################
x_interval = 1
y_interval = 5
ax.xaxis.set_major_locator(ticker.MultipleLocator(base=x_interval))
ax.yaxis.set_major_locator(ticker.MultipleLocator(base=y_interval))
plt.xlabel('Time (s)')
plt.ylabel('Speed (MPH)')   
plt.title('Old spark plugs vs New spark plugs')
plt.grid(axis= 'both',which='both')
plt.legend()
plt.show()


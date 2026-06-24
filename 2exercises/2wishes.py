import time

name = input("Enter Your Name: ")

timestamp = time.strftime('%H:%M:%S')

if timestamp >= '03:00:00' and timestamp <= '11:59:59':
    print(f"Good Morning, {name}!")
    print(f"Current Time is: {timestamp}")

elif timestamp >= '12:00:00' and timestamp <= '16:59:59':
    print(f"Good Afternoon, {name}!")
    print(f"Current Time is: {timestamp}")

elif timestamp >= '17:00:00' and timestamp <= '20:59:59':
    print(f"Good Evening, {name}!")
    print(f"Current Time is: {timestamp}")
elif timestamp >= '21:00:00' and timestamp <= '02:59:59':
    print(f"Good Night, {name}!")
    print(f"Current Time is: {timestamp}")
else:
    print(f"Hello, {name}!")
    print(f"Current Time is: {timestamp}")
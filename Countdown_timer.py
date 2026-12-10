import time
print("Hello and welcome to my countdown timer ...")
ask=(input("Enter the time in 'min:sec' -> "))
time.sleep(0.5)
ask=ask.split(':')
min=int(ask[0])
sec=int(ask[1])
print(f"<<<---Countdown for {min:02d}:{sec:02d} starts now--->>>") 
time.sleep(1.5) 
print(f"{min:02d}:{sec:02d}")
time.sleep(1)

while True :
   
   if min==0 and sec==0:
      break
   elif sec==0:
      min-=1
      sec+=59
   elif sec>0:
      sec-=1
   print(f"{min:02d}:{sec:02d}") 
   time.sleep(1)  
print("Time up")         
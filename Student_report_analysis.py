print("____ Welcome to the student report analyser ____")
name=input("Enter student name :: ")
subjects=list()
marks=list()
while True :
    total_subjects=input("Enter total number of subjects :: ")
    try:
     total_subjects=int(total_subjects)
     for i in range(0,total_subjects):
       subject=input("Enter name  of subject :: ")
       subjects.append(subject)  
     break   
    except ValueError:
     print("Enter a integer value : ") 
     break

while True :
 for subject in subjects:
      mark=input(f"Enter marks of {subject} :: ")
      try:
       mrk=int(mark)
       marks.append(mrk) 
      except ValueError:
       print("____Enter a integer value ____")
       continue
 break     

total=0
mrks_total=len(subjects)*100
def pass_fail(Percentage):
   if Percentage>=33 :
    print("Pass")
   else :
    print("Fail") 
def grade_calculator(Percentage):
   if Percentage>=90:
    print("Grade : 'A' ")   
   elif Percentage >=80 and Percentage<90 :
    print("Grade : 'B' ")   
   elif Percentage >=60 and Percentage<80 :
    print("Grade : 'C' ")  
   elif Percentage >=40 and Percentage<60 :
    print("Grade : 'D' ")  
   elif Percentage >=30 and Percentage<40 :
    print("Grade : 'E' ")       
   elif Percentage < 30:
    print("Grade : 'F' ")   
def result():
  print("__- RESULT-___")
  print(f"Name - {name}")
  for i in range(0,total_subjects):
   print(f"{subjects[i]}:{marks[i]}")
  pass_fail(Percentage)  
  grade_calculator(Percentage)             
  print(f"Total marks : {total}/{mrks_total}")
  print(f"Total Percent : {Percentage}%")

for num in marks:
    total+=num
Percentage=(total/mrks_total)*100 

 
result()  

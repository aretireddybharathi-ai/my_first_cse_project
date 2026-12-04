name = input("Enter student name:")
marks=[]
for i in range(5):
  mark=int(input("Enter subject marks:"))
  marks.append(mark)
  total=sum(marks)
  average=total/5
  print("\nStudent Name:",name)
  print("Total Marks:",total)
  print("Average:",average)
  if average>=90:
    print("Grade: A")
  elif average>=75:
    print("Grade: B")
  elif average>=50:
    print("Grade: C")
else:
  print("Grade: Fail")

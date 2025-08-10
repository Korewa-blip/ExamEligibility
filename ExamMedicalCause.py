medicalcause=input("Do you have medical cause? Y or N")
atten=int(input("Enter the attendance"))
if medicalcause=='Y':
 print("Allowed")
else:
 if( atten>=75):
  print("Allowed")
 else:
  print("Not allowed")
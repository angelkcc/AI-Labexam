income=int(input("Enter your monthly income"))
budget=int(input("Enter your budget for the car"))
distance_travelled=int(input("Enter the distance you travel"))
decision=""

#rule1:buy a car
if income >= 90000 and budget>30000 and distance_travelled >= 10:
  decision="Buy a car"
  print("\nRule Applied: High income + good budget + long daily travel.")
  print("You should BUY a car.")

#rule2: Lease a car
elif income>=70000 and budget<30000 and distance_travelled>=20:
  decision="You should lease a car"
  print("\nRule Applied: Medium income+ low budget +long daily travel.")
  print("You should LEASE a car.")

#rule3: Not buy a car
elif income<40000 or distance_travelled<10:
  decision="You should not buy a car"
  print("\nRule applied: Low income+short daily travel.")
  print("You should NOT BUY a car.")
else:
   decision = "LEASE A CAR"
   print("\nRule Applied: Middle range situation.")
   print("Leasing is the safer option.")

print("\nFinal Decision:", decision)






# Vehicle Service Reminder System
# Made by Harshit Chaurasiya

print("--- Vehicle Service Reminder System ---")

vehicle_name = input("Enter Vehicle Name: ")
last_service_km = int(input("Enter Last Service KM: "))
current_km = int(input("Enter Current KM: "))

next_service_km = last_service_km + 5000
remaining_km = next_service_km - current_km

print(f"\nVehicle: {vehicle_name}")
print(f"Next Service Due At: {next_service_km} KM")

if remaining_km <= 0:
    print("Status: SERVICE DUE! Visit service center.")
elif remaining_km <= 500:
    print(f"Status: Service Soon! Only {remaining_km} KM left.")
else:
    print(f"Status: Good. {remaining_km} KM left for next service.")

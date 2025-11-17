#Python program to check pressure vessel safety 
 
# Input values 
P = float(input("Enter internal pressure (Pa): ")) 
ri = float(input("Enter inner radius (m): ")) 
ro = float(input("Enter outer radius (m): ")) 
sigma_y = float(input("Enter material yield strength (Pa): ")) 
 
# Calculations 
t = ro - ri 
ratio = ri / t 
 
if ratio > 10: 
    print("\nVessel Type: Thin-Walled Vessel") 
    sigma_h = (P * ri) / t 
    sigma_l = (P * ri) / (2 * t) 
else: 
    print("\nVessel Type: Thick-Walled Vessel") 
    sigma_h = (P * (ri ** 2) * (ro ** 2 + ri ** 2)) / ((ro ** 2 - ri ** 2) * (ro ** 2)) 
    sigma_l = (P * (ri ** 2)) / (ro ** 2 - ri ** 2) 
 
# Safety check 
sigma_max = max(sigma_h, sigma_l) 
 
print(f"Hoop Stress: {sigma_h:.2f} Pa") 
print(f"Longitudinal Stress: {sigma_l:.2f} Pa") 
 
if sigma_max < sigma_y: 
    print("Status: SAFE (Design is within material limit)") 
else: 
    print("Status: UNSAFE (Design exceeds material strength)") 
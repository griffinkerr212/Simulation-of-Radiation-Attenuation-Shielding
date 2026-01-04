##### 
##### Griffin Kerr
#####
##### 12/22/25
#####

###Simulation of Radiation Attenuation/Shielding Random extension

#Import libraries
import random

def random_attenuation(material, energy, thickness=10, N=10000, dx=0.01): # Calculate random attenuation
    _, _, mu = calculate_attenuation(material, energy) #ignore thickness array(x), and intensity array(I), keep mu
    transmitted = 0 #Count photons make it through full thickness
    for _ in range(N): #For loop, loop in range of (N)
        x = 0
        while x < thickness: #While loop
            if random.uniform(0, 1) < mu * dx:
                break # photon absorbed
            x += dx
        else:
            transmitted += 1
    return transmitted / N

#Example
for mat in ['Al', 'Pb']:
    frac = random_attenuation(mat, 1.0, thickness=10)
    print(f'{mat} transmitted fraction at 1 MeV, 10 cm: {frac:.4f}')
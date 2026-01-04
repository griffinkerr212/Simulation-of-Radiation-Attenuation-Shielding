##### 
##### Griffin Kerr
#####
##### 12/22/25
#####

###Simulation of Radiation Attenuation/Shielding

#Import libraries
import numpy as np
import matplotlib.pyplot as plt
import random

#Material data from NIST
materials = {
        'Al': {'rho': 2.70, 'mu_rho': {0.1: 0.1704, 0.5: 0.08445, 1: 0.06146, 10: 0.02318}},
        'Pb': {'rho': 11.34, 'mu_rho': {0.1: 5.549, 0.5: 0.1614, 1: 0.07102, 10: 0.04972}}
}

#Calculation function
def calculate_attenuation(material, energy, max_thickness=10, I0=1, steps=100):
    if energy not in materials[material]['mu_rho']:
        raise ValueError("Energy not in database.")
    mu_rho = materials[material]['mu_rho'][energy]
    rho = materials[material]['rho']
    mu = mu_rho * rho #Linear coeff
    x = np.linspace(0, max_thickness, steps)
    I = I0 * np.exp(-mu * x)
    return x, I, mu

##Example
energy = 1.0
for mat in ['Al', 'Pb']:
    x, I, mu = calculate_attenuation(mat, energy)
    plt.plot(x, I, label=f'{mat} (μ={mu:.4f} cm-1')
    hvl = np.log(2) / mu
    print(f'{mat} HVL at {energy} MeV: {hvl:.2f} cm')
    
plt.xlabel('Thickness (cm)')
plt.ylabel('Transmitted Intensity (normalized)')
plt.title(f'Gamma Ray Attenuation at {energy} MeV')
plt.legend()
plt.grid(True)
plt.show()



###Random 
def random_attenuation(material, energy, thickness=10, N=10000, dx=0.01):
    _, _, mu = calculate_attenuation(material, energy)
    transmitted = 0
    for _ in range(N):
        x = 0
        while x < thickness:
            if random.uniform(0, 1) < mu * dx:
                break
            x += dx
        else:
            transmitted += 1
    return transmitted / N

#Example
for mat in ['Al', 'Pb']:
    frac = random_attenuation(mat, 1.0, thickness=10)
    print(f'{mat} transmitted fraction at 1 MeV, 10 cm: {frac:.4f}')
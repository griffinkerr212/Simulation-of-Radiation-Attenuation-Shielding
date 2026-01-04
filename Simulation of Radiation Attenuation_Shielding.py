##### 
##### Griffin Kerr
#####
##### 12/22/25
#####

###Simulation of Radiation Attenuation/Shielding

#Import libraries
import numpy as np #Import numpy as np, used for math
import matplotlib.pyplot as plt #Import matplot as plt, used for plotting

# Material data from NIST
materials = { # Dictionary of data
        # Format 'Key(Element)': {'rho': density, 'mu_rho': {energy: attenuation coefficients}}
        'Al': {'rho': 2.70, 'mu_rho': {0.1: 0.1704, 0.5: 0.08445, 1: 0.06146, 10: 0.02318}}, #Aluminum Material
        'Pb': {'rho': 11.34, 'mu_rho': {0.1: 5.549, 0.5: 0.1614, 1: 0.07102, 10: 0.04972}} #Lead Material
}

#Calculation function
def calculate_attenuation(material, energy, max_thickness=10, I0=1, steps=100): 
    if energy not in materials[material]['mu_rho']: #Check if energy is not a material in materials dictionary
        raise ValueError("Energy not in database.") #Raise error and print
    mu_rho = materials[material]['mu_rho'][energy] #Gather mu_rho from materials dictionary -> key -> 'mu_rho' -> energy
    rho = materials[material]['rho'] #Gather rho from materials dictionary -> key -> 'rho' -> density
    mu = mu_rho * rho #Linear coeff #Calculate linear coefficient
    x = np.linspace(0, max_thickness, steps)  #Array of thickness values from 0 to max thickness
    I = I0 * np.exp(-mu * x)  #Array of transmitted intensities
    return x, I, mu 

##Example
energy = 1.0 #Give energy
for mat in ['Al', 'Pb']:  #Loop over 'Al' and 'Pb'
    x, I, mu = calculate_attenuation(mat, energy)
    plt.plot(x, I, label=f'{mat} (μ={mu:.4f} cm-1')
    hvl = np.log(2) / mu #Half value layer
    print(f'{mat} HVL at {energy} MeV: {hvl:.2f} cm')
    
plt.xlabel('Thickness (cm)')
plt.ylabel('Transmitted Intensity (normalized)')
plt.title(f'Gamma Ray Attenuation at {energy} MeV')
plt.legend()
plt.grid(True)
plt.show()
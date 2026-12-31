import numpy as np
import scipy as sp
import pandas as pd
import matplotlib.pyplot as plt
from Data_Import import angles, deflexions, D_THETA
etiquettes = [1, 2, 4, 8, 16, 32, 64]


def fft(data_vector:np.ndarray, d_theta:float) -> np.ndarray:
    """
    Parameters : 
    data_vector: le vecteur de données en déflexion selon l'angle.
    a: indice de la première valeur sur laquelle on roule la FFT.
    d_theta: incrément angulaire des données.
    Return : 
    Harmoniques de la roue, coefficients de proportion
    """
    data_to_compute = data_vector
    N = len(data_to_compute)
    X = np.fft.rfft(data_to_compute)
    amplitudes = 2 * np.abs(X) / N
    harmoniques = np.arange(len(X))
    amplitudes[0] /= 2
    phases = np.angle(X)
    print(phases)

    return harmoniques, amplitudes, phases

h, a, p = fft(data_vector=deflexions, d_theta=D_THETA)
fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(10,6))
ax1.plot(h, a)
ax1.grid()
ax1.set_ylabel("Déflexion [mm]")
ax1.set_xlabel("Nombre de déflexions par tour (harmoniques)")
ax1.set_xscale("log")
ax1.set_title("Déflexion fréquentielle")
ax1.set_xticks(etiquettes)
ax1.set_xticklabels([str(_) for _ in etiquettes])

ax2.plot(angles*180/np.pi, deflexions)
ax2.grid()
ax2.set_xlabel("Angles [degrés]")
ax2.set_ylabel("Déflexion normalisée [mm]")
ax2.set_title("Déflexions")

plt.tight_layout()
plt.savefig("Résultats.png")
plt.show()
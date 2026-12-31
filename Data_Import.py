import pandas as pd
from numpy import pi, mean

DATA = pd.read_csv(filepath_or_buffer="Donnees_acquises_18-10-2026.txt", decimal=",", sep=None)
D_THETA = 2 * pi / (max(DATA["Index"]) + 1)        # Incrément angulaire de la prise de données.
DATA["Angles [rad]"] = DATA["Index"] * D_THETA
angles, deflexions = DATA["Angles [rad]"], DATA["Valeur [mm]"] - mean(DATA["Valeur [mm]"])


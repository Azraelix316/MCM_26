"""
Model nomenclature and units for the Space Elevator / Rocket comparison model.
This module defines the variables and constants listed in the provided table.
All numeric placeholders are initialized to `None` or 0.0 — replace with real values.
"""
from typing import Optional, Dict

# Indices
# Time index (years since 2050). This is typically used per-simulation step.
# Note: `t` is an index in model code, not a constant value.

# Daily payload counts (per day t)
# Number of payloads sent via Space Elevator on day t
x_t: Optional[int] = None
# Number of payloads sent via Traditional Rocket on day t
z_t: Optional[int] = None

# Constants (placeholders — set to real values)
# Energy consumption per individual elevator ascent (J)
E_EL: Optional[float] = None
# Energy density of rocket fuel (J/m^3)
E_VOL: Optional[float] = None
# Emissions coefficient per unit of fossil fuel (kg per J)
G_FF: Optional[float] = None
# Fixed emissions produced per rocket launch (kg CO2e)
G_L: Optional[float] = None
# Weighting coefficient for financial badness (1 / USD)
W_FIN: Optional[float] = None
# Weighting coefficient for environmental badness (1 / kg)
W_ENV: Optional[float] = None

# Objective / Outputs
# Global "Badness" score (objective function)
J_score: Optional[float] = None
# Total financial expenditures at time t (USD)
Y_cost: Optional[float] = None
# Total environmental impact at time t (kg CO2e)
Y_env: Optional[float] = None

# Risk (expected disaster costs)
# Expected disaster cost for the elevator structure (USD)
D_hat_el: Optional[float] = None
# Expected disaster cost for elevator-launched rockets (USD)
D_hat_er: Optional[float] = None
# Expected disaster cost for traditional rockets (USD)
D_hat_tr: Optional[float] = None

# Costs
# Direct financial cost of elevator operations (USD)
C_el: Optional[float] = None
# Financial cost of elevator-launched rockets (USD)
C_er: Optional[float] = None
# Financial cost of traditional rockets (USD)
C_tr: Optional[float] = None

# Pollution
# Emissions resulting from elevator use (kg CO2e)
P_el: Optional[float] = None
# Emissions from traditional rocket use (kg CO2e)
P_tr: Optional[float] = None

# Helpers
# Market price of energy at time t (USD / J)
E_cost: Optional[float] = None
# Total fuel volume for elevator rockets (m^3)
V_er: Optional[float] = None
# Total fuel volume for traditional rockets (m^3)
V_tr: Optional[float] = None
# Total energy consumed by elevator system (J)
U_el: Optional[float] = None
# Total energy consumed by traditional rockets (J)
U_tr: Optional[float] = None
# Ratio of energy grid using fossil fuels (0-1)
alpha: Optional[float] = None

# A mapping to preserve the table definitions (LaTeX symbol -> (name, unit, description))
NOMENCLATURE: Dict[str, Dict[str, str]] = {
    "t": {"name": "time_index", "unit": "yr", "desc": "Time elapsed since year 2050."},
    "x_t": {"name": "x_t", "unit": "Count", "desc": "Number of payloads sent via Space Elevator on day t."},
    "z_t": {"name": "z_t", "unit": "Count", "desc": "Number of payloads sent via Traditional Rocket on day t."},
    "E_{EL}": {"name": "E_EL", "unit": "J", "desc": "Energy consumption per individual elevator ascent."},
    "E_{VOL}": {"name": "E_VOL", "unit": "J/m^3", "desc": "Energy density of rocket fuel."},
    "G_{FF}": {"name": "G_FF", "unit": "kg/J", "desc": "Emissions coefficient per unit of fossil fuel."},
    "G_{L}": {"name": "G_L", "unit": "kg CO2e", "desc": "Fixed emissions produced per rocket launch."},
    "W_{FIN}": {"name": "W_FIN", "unit": "1/USD", "desc": "Weighting coefficient for financial badness."},
    "W_{ENV}": {"name": "W_ENV", "unit": "1/kg", "desc": "Weighting coefficient for environmental badness."},
    "J(t,x,z)": {"name": "J_score", "unit": "Score", "desc": "Global 'Badness' score (Objective Function)."},
    "Y_{cost}": {"name": "Y_cost", "unit": "USD", "desc": "Total financial expenditures at time t."},
    "Y_{env}": {"name": "Y_env", "unit": "kg CO2e", "desc": "Total environmental impact at time t."},
    "\hat{D}_{el}(t)": {"name": "D_hat_el", "unit": "USD", "desc": "Expected disaster cost for the elevator structure."},
    "\hat{D}_{er}(x)": {"name": "D_hat_er", "unit": "USD", "desc": "Expected disaster cost for elevator-launched rockets."},
    "\hat{D}_{tr}(z)": {"name": "D_hat_tr", "unit": "USD", "desc": "Expected disaster cost for traditional rockets."},
    "C_{el}(t,x)": {"name": "C_el", "unit": "USD", "desc": "Direct financial cost of elevator operations."},
    "C_{er}(t,x)": {"name": "C_er", "unit": "USD", "desc": "Financial cost of elevator-launched rockets."},
    "C_{tr}(t,z)": {"name": "C_tr", "unit": "USD", "desc": "Financial cost of traditional rockets."},
    "P_{el}(t,x)": {"name": "P_el", "unit": "kg CO2e", "desc": "Emissions resulting from elevator use."},
    "P_{tr}(t,z)": {"name": "P_tr", "unit": "kg CO2e", "desc": "Emissions from traditional rocket use."},
    "E_{cost}(t)": {"name": "E_cost", "unit": "USD/J", "desc": "Market price of energy at time t."},
    "V_{er}(x)": {"name": "V_er", "unit": "m^3", "desc": "Total fuel volume for elevator rockets."},
    "V_{tr}(z)": {"name": "V_tr", "unit": "m^3", "desc": "Total fuel volume for traditional rockets."},
    "U_{el}(x)": {"name": "U_el", "unit": "J", "desc": "Total energy consumed by elevator system."},
    "U_{tr}(z)": {"name": "U_tr", "unit": "J", "desc": "Total energy consumed by traditional rockets."},
    "\alpha(t)": {"name": "alpha", "unit": "Decimal", "desc": "Ratio of energy grid using fossil fuels."},
}

__all__ = [
    "x_t",
    "z_t",
    "E_EL",
    "E_VOL",
    "G_FF",
    "G_L",
    "W_FIN",
    "W_ENV",
    "J_score",
    "Y_cost",
    "Y_env",
    "D_hat_el",
    "D_hat_er",
    "D_hat_tr",
    "C_el",
    "C_er",
    "C_tr",
    "P_el",
    "P_tr",
    "E_cost",
    "V_er",
    "V_tr",
    "U_el",
    "U_tr",
    "alpha",
    "NOMENCLATURE",
]

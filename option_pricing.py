# Option Pricing Model using Black-Scholes Formula 

import numpy as np
from scipy.stats import norm

# Input values
S = 100     # Stock price
K = 100     # Strike price
T = 1       # Time to expiry (1 year)
r = 0.05    # Risk-free interest rate (5%)
sigma = 0.2 # Volatility (20%)

print("Inputs loaded successfully")
log_value = np.log(S / K)
print("log(S/K) =", log_value)

# Calculate d1 step-by-step

numerator = np.log(S / K) + (r + 0.5 * sigma**2) * T
denominator = sigma * np.sqrt(T)

d1 = numerator / denominator
print("Numerator:", numerator)
print("Denominator:", denominator)
print("d1:", d1)

#Calculate d2

d2 = d1 - sigma * np.sqrt(T)
print("d2:", d2)

# Normal distribution values
Nd1 = norm.cdf(d1)
Nd2 = norm.cdf(d2)

print("N(d1):", Nd1)
print("N(d2):", Nd2)

#Call option price

discount_factor = np.exp(-r * T)
print("Discount factor:", discount_factor)

call_price = S * Nd1 - K * discount_factor * Nd2
print("Call Option Price:", call_price)

# Put option price

N_minus_d1 = norm.cdf(-d1)
N_minus_d2 = norm.cdf(-d2)

print("N(-d1):", N_minus_d1)
print("N(-d2):", N_minus_d2)

put_price = K * discount_factor * N_minus_d2 - S * N_minus_d1
print("Put Option Price:", put_price)

# Delta

delta_call = Nd1
delta_put = Nd1 - 1

print("Delta (Call):", delta_call)
print("Delta (Put):", delta_put)

# Gamma
gamma = norm.pdf(d1) / (S * sigma * np.sqrt(T))
print("Gamma:", gamma)

# Vega

vega = S * norm.pdf(d1) * np.sqrt(T)
print("Vega:", vega)

# Theta (Call)

theta_call = (-S * norm.pdf(d1) * sigma / (2 * np.sqrt(T))
 - r * K * discount_factor * Nd2)

print("Theta (Call):", theta_call)

# Rho (Call)
rho_call = K * T * discount_factor * Nd2
print("Rho (Call):", rho_call)


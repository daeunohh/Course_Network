import math, random
import matplotlib.pyplot as plt
import numpy as np

# Exponential with mean 10
def exponential_sample(mean=10):
    U = random.random()  # uniform(0,1)
    # print(U)
    return -mean * math.log(U)

# Poisson with mean 10 (Knuth's algorithm)
def poisson_sample(lmbda=10):
    L = math.exp(-lmbda)
    k = 0
    p = 1.0
    while p > L:
        k += 1
        p *= random.random()
    return k - 1

# Generate 10 samples
# exp_samples = [exponential_sample(10) for _ in range(10)]
# pois_samples = [poisson_sample(10) for _ in range(10)]

# print("Exponential samples:", exp_samples)
# print("Poisson samples:", pois_samples)

N = 100
samples = [exponential_sample(10) for _ in range(N)]
samples_sorted = np.sort(samples)
ecdf = np.arange(1, N+1) / N

N2 = 10
samples2 = [exponential_sample(10) for _ in range(N2)]
samples_sorted2 = np.sort(samples2)
ecdf2 = np.arange(1, N2+1) / N2

# Theoretical CDF
x_vals = np.linspace(0, max(samples_sorted), 200)
theoretical_cdf = 1 - np.exp(-0.1 * x_vals)

x_vals2 = np.linspace(0, max(samples_sorted2), 200)
theoretical_cdf2 = 1 - np.exp(-0.1 * x_vals2)

plt.step(samples_sorted, ecdf, where='post', label="Empirical CDF (100 samples)")
plt.step(samples_sorted2, ecdf2, where='post', label="Empirical CDF (10 samples)")
plt.plot(x_vals, theoretical_cdf, 'r-', label="Theoretical CDF")
plt.xlabel("x")
plt.ylabel("CDF")
plt.legend()
plt.show()






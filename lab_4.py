import numpy as np
import matplotlib.pyplot as plt

n = 2
N = 100 * n                     # N = 200
f = lambda t: t**(2*n)          # f(t) = t^4

# Обчислення k-го члена інтегралу Фур’є
def fourier_integral(k, T, N=N):
    # F(ω_k) = ∫ f(t)e^{-jω_k t} dt
    
    w_k = 2 * np.pi * k / T
    t = np.linspace(-N, N, 4000)      
    ft = f(t)

    # exp_part = np.exp(-1j * w_k * t)
    # integrand = ft * exp_part
    # F = np.trapz(integrand, t)
    # return F.real, F.imag

    # дійсна частина
    ReF = np.trapezoid(ft * np.cos(-w_k * t), t)

    # yявна частина
    ImF = np.trapezoid(ft * np.sin(-w_k * t), t)

    return ReF, ImF


# спектр амплітуд
def amplitude_spectr(ReF, ImF):
    return np.sqrt(ReF**2 + ImF**2)


# Побудова графіків
def compute_and_plot(T_values, max_k=100):
    for T in T_values:
        Re_vals = []
        Amp_vals = []
        ks = np.arange(0, max_k + 1)

        for k in ks:
            ReF, ImF = fourier_integral(k, T)
            Re_vals.append(ReF)
            Amp_vals.append(amplitude_spectr(ReF, ImF))

        #Re(F(w_k)) графік
        plt.figure(figsize=(10, 4))
        plt.plot(ks, Re_vals)
        plt.title(f"Re(F(ω_k)) для T = {T}")
        plt.xlabel("k")
        plt.ylabel("Re(F)")
        plt.grid(True)
        plt.show()

        # |F(w_k)| графік
        plt.figure(figsize=(10, 4))
        plt.plot(ks, Amp_vals)
        plt.title(f"|F(ω_k)| для T = {T}")
        plt.xlabel("k")
        plt.ylabel("|F|")
        plt.grid(True)
        plt.show()



# 3. T = 4, 8, 16, 32, 64, 128
T_values = [4, 8, 16, 32, 64, 128]
compute_and_plot(T_values)

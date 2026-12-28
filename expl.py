import math


def akar_kuadrat(x):
    """Hitung akar kuadrat dari x menggunakan metode Newton-Raphson."""
    if not math.isfinite(x) or x < 0:
        raise ValueError("x harus berupa angka hingga dan tidak negatif")
    if x == 0:
        return 0.0

    guess = x if x >= 1 else 1.0
    while True:
        next_guess = (guess + x / guess) / 2
        if abs(next_guess - guess) <= 1e-12 * abs(next_guess):
            return next_guess
        guess = next_guess

# Contoh penggunaan
print("Akar kuadrat dari 16 adalah:", akar_kuadrat(16))

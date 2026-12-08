import math

# Parâmetros do lançamento horizontal
g = 9.8 # m/s²
h = 0.80 # altura da mesa (m)
v0 = 2.5 # velocidade inicial medida pelo Arduino (m/s)

# Tempo de voo: h = ½ · g · t² → t = √(2h/g)
t_voo = math.sqrt(2 * h / g)

# Distância horizontal: D = v0 · t
distancia = v0 * t_voo

print(f"Tempo de voo: {t_voo:.3f} s")
print(f"Posição do alvo: {distancia*100:.1f} cm da base da mesa")

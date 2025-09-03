python
import pandas as pd
import matplotlib.pyplot as plt

# Lista de notas (valores aleatórios entre 1 e 10)
notas = [3.5, 7.8, 9.1, 5.2, 8.7, 4.3, 6.9, 10.0, 2.8, 7.0]

# Criando um DataFrame
df = pd.DataFrame(notas, columns=["Notas"])

# Cálculos
media = df["Notas"].mean()
maior = df["Notas"].max()
menor = df["Notas"].min()

print("Média das notas:", media)
print("Maior nota:", maior)
print("Menor nota:", menor)

# Gráfico de barras
df.plot(kind="bar", legend=False, title="Notas da Turma")
plt.ylabel("Valor da Nota")
plt.xlabel("Aluno")
plt.show()
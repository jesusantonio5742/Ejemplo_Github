import pandas as pd
import matplotlib.pyplot as plt
atletas = pd.read_csv("categorias_de_corredores.csv", index_col=0)
atletas.info()
atletas.head()
plt.figure(1)
plt.hist(atletas["Tiempo"], bins=15, color="yellow", edgecolor="black")
plt.title("Histograma Tiempo")
plt.savefig("Histograma.jpg")
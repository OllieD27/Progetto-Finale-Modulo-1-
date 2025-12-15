import random
import csv
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# -------------------- Parte 1 ---------------------

# Dataset di CSV con colonne Data, Negozio, Prodotto, Quantita, Prezzo_unitario
np.random.seed(42)
# Lista di 10 negozi.Lista di prodotti elettronici. Lista di prezzi generati con decimali dietro per simulare prezzi di prodotti poi mescolati per rompere l'ordine.
shops = ["Milano","Roma","Napoli","Firenze","Torino","Bergamo","Verona","Treviso","Bari","Ancona"]
products = ["Smartphone","Laptop","Tv","AiO PC","Stereo","PC","Monitor","Lavatrice","Lavastoviglie","Frigorifero"]
prezzi = [round(i * 0.99,2) for i in range(199,1099,18)]
random.shuffle(prezzi)

# Series di date generate con Pandas.
date = pd.date_range("2025-01-01",periods=50,freq="D")
# Array di negozi generati a caso dalla lista di negozi
negozi = np.random.choice(shops,size=len(date))
# Array di prodotti generati a caso dalla lista di prodotti.
prodotti = np.random.choice(products,size=len(date))
# Array di quanti generato con quantita da 5 a 15 per simulare vendite reali dei prodotti.
quantita = np.random.randint(5,15,np.size(date))
# Array dei prezzi che converte la lista sopra in array.
prezzo_unitario = np.array(prezzi)

# Preparazione del dataset con un dizionario.
vendite = {
    "Data":date,
    "Negozi":negozi,
    "Prodotti":prodotti,
    "Quantita":quantita,
    "Prezzo_Unitario":prezzo_unitario
}

# Scrittura del csv con il metodo with open.
# Preparazione dei nomi delle colonne. Scrittura del header.
# Iterazione del dataset per convertire i dati da array al formatto apposito e scrittura di ogni colonna nel file.
# Nella iterazione si crea un dict provvisorio in modo da pasarlo al writerow
with open("vendite.csv","w",newline="") as file:
    fieldnames = [i for i in vendite.keys()]
    writer = csv.DictWriter(file,fieldnames=fieldnames)
    writer.writeheader()
    for c in zip(date,negozi,prodotti,quantita,prezzo_unitario):
        new = { "Data":str(c[0]).split()[0],
                "Negozi":str(c[1]),
               "Prodotti":str(c[2]),
               "Quantita":int(c[3]),
               "Prezzo_Unitario":float(c[4])
        }
        writer.writerow(new)


# ------------ Parte 2 --------------------
# Lettura del CSV con pandas
data = pd.read_csv("vendite.csv")
df = pd.DataFrame(data)

print(f"Le prime 5 righe del csv {df.head(5)} \n")

print(f"Lo shape del dataset e di: {df.shape}\n")

print(f"Le info del dataset sono:\n {df.info()}")

# ----------------- Parte 3 -------------------
# Elaborazioni con Pandas

# Aggiunta di una nuova Series["Incasso"] che calcola l'incasso totale per ogni prodotto.
incasso_x_prodotto = df["Quantita"] * df["Prezzo_Unitario"]
df["Incasso"] = round(incasso_x_prodotto,2)
print(df["Incasso"])

# Incasso totale della catena
incasso_tot = df["Incasso"].sum()
print(f"L'incasso totale della catena e : {incasso_tot}")

# L'incasso medio per ogni negozio
incasso_medio = df.groupby("Negozi")["Incasso"].mean()
print(incasso_medio)
# I top 3 prodotti piu venduti
top_prodotti = df.groupby("Prodotti")["Quantita"].sum()
print(top_prodotti)

# L'incasso medio di ogni prodotto in ogni negozio
incasso_medio_x_negozio = df.groupby(["Negozi","Prodotti"])["Incasso"].mean()
print(incasso_medio_x_negozio)


# ----------------- Parte 4 ----------------------
# Conversione della Series Quantita in array numpy
quant = df["Quantita"].to_numpy()
print(quant)
# Valore media dell'array
media = np.mean(quant)
print(f"Il valore medio e: {media}")
# Valore massimo dell'array
massimo = np.max(quant)
print(f"Il valore massimo e: {massimo} ")
# Deviazione Standart del array
std = np.std(quant)
print(f"La deviazione standard e: {std}")

# Conversione della Series Prezzo_Unitario in array numpy
price = df["Prezzo_Unitario"].to_numpy()

# Rappresentazione dell array in 2D
arr = np.array([quant,price])
print(arr)
# Multiplicazione dei due array presi dal dataset
incasso_in_numpy = np.multiply(quant,price)

# Verifica e confronto dei valori dell'array creato e della Series["Incasso"]
if np.array_equal(incasso_x_prodotto.to_numpy(),incasso_in_numpy):

    print("I valori sono corretti.")
else:
    print("I valori non sono corretti")

# -------------------- Parte 5 --------------------------

# Grafico a barre che mostra l'incasso totale per ogni negozio
incasso_tot_x_negozio = df.groupby("Negozi")["Incasso"].sum()
plt.figure(figsize=(12,8))
plt.bar(shops,incasso_tot_x_negozio,color="#BBC863",edgecolor="#001F3D")
plt.title("Incasso totale per ogni negozio")
plt.xlabel("Negozi")
plt.ylabel("Vendite totali")
plt.show()

# Grafico a torta che mostra la percentuale di incassi per ciascun prodotto

my_colors = ["#93DA97","#77BEF0","#FFCB61","#FF894F","#EA5B6F","#427A76","#FF5555"]
incasso_tot_prodotto = df.groupby("Prodotti")["Incasso"].sum()
percentuale = (incasso_tot_prodotto / incasso_tot) * 100

plt.figure(figsize=(12,8))
plt.pie(percentuale,labels=products,autopct="%1.1f%%",colors=my_colors)
plt.title("Percentuale Vendite")
plt.show()

# Grafico a linee che mostra l'andamento giornaliero degli incassi totali della catena
incassi_totali = df.groupby("Data")["Incasso"].sum()
plt.figure(figsize=(12,8))
plt.plot(date,incassi_totali,color="#FA6868",marker="o",linestyle = "-",label="vendite")
plt.title("Andamento vendite ")
plt.xlabel("Date")
plt.ylabel("Vendite")
plt.legend()
plt.grid(True,linestyle="--",alpha=0.6)
plt.tight_layout()
plt.show()


# ---------------------- Parte 6 -----------------------------
# Separazione della lista principale per avere dati di confronto
elettro = ["Lavatrice","Frigorifero","Tv","Lavastoviglie","Stereo"]
# Inizializazzione di due set separati per raccogliere i prodotti per le loro categorie.
elettrodomestici = set()
informatica = set()
# Loop sulla lista principale dei prodotti con controllo se il prodotto e nella lista di confronto si aggiunge al suo set
# Altrimeti si aggiunge nell'altro set
for i in products:
    if i in elettro:
        elettrodomestici.add(i)
    else:
        informatica.add(i)

# Dizionario di categorie con i set appositi creati in preparazione per la mappa
categorie = {
    "Informatica":informatica,
    "Elettrodomestici":elettrodomestici
}

map_categorie = {}
# Loop sull dizionario "sporco" per prendere i valori dal set e creare la mappa pulita in preparazione per df.map()
for k,v in categorie.items():
    for i in v:
        map_categorie.update({
            i:k
        })
# Creazione della Series Categorie con i prodotti mappatti
df["Categoria"] = df["Prodotti"].map(map_categorie)

# print di verifica
print(df.head(10))
# Incasso totale per categoria
incasso_tot_x_cat = df.groupby("Categoria")["Incasso"].sum()
print(incasso_tot_x_cat)
# Quantita media venduta per categoria
quantita_media_x_cat = df.groupby("Categoria")["Quantita"].mean()
print(quantita_media_x_cat)

df.to_csv("vendite_analizzate.csv",index=False)

# Incasso medio per categoria
incasso_medio_x_cat = df.groupby("Categoria")["Incasso"].mean()

# Grafico combinato con (barre + linea) che mostra:
# Barre: Incasso medio per categoria
# Linea: Quantita media per categoria
fig,ax = plt.subplots(1,2,figsize=(10,8))
ax[0].bar(categorie.keys(),incasso_medio_x_cat,color="#BBC863",edgecolor="#001F3D")
ax[0].set_title("Incasso medio per categoria")


ax[1].plot(categorie.keys(),quantita_media_x_cat,color="#FA6868",marker="o",linestyle = "-",label="quantita media")
ax[1].set_title("Quantita media venduta per categoria")
ax[1].legend()
ax[1].grid(True,linestyle="--",alpha=0.6)

plt.tight_layout()
plt.show()

# Funzione che ritorna i N di Prodotti piu venduti in termini di incasso totale.

def top_prodotti(d_f,n):
    return d_f.groupby("Prodotti")["Incasso"].sum().head(n).sort_values(ascending=False)

print(top_prodotti(df,5))
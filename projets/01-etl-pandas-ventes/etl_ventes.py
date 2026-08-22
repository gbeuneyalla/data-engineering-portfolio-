import pandas as pd

# 1. Extract : Charger des données
data = {'produit': ['Lait', 'Pain', 'Riz'], 'prix': [1200, 500, 1500], 'quantite': [10, 20, 5]}
df = pd.DataFrame(data)

# 2. Transform : Nettoyer et calculer
df['total'] = df['prix'] * df['quantite']

# 3. Load : Sauvegarder
df.to_csv('ventes_nettoyees.csv', index=False)
print(df)

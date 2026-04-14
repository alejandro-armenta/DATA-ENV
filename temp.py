#it is used to convert semistructures data into structured data

#pandas sirve para contruir estructurado data

#spark, pandas

import numpy as np
import pandas as pd

import matplotlib.pyplot as plt

import seaborn as sns

#son clientes de un supermercado!
df = pd.read_csv('Mall_Customers.csv')

print(df.head())

#df.info()

df.rename(
    {
        'Annual Income (k$)':'Income'
    },
    axis=1, 
    inplace=True
)

print(df)
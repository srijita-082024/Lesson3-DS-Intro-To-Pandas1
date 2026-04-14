import pandas as pd
import numpy as np

df = pd.read_csv('iris.csv')
#display dataset head and info
def display_dataset_info(df):
    print("Dataset Head:")
    print(df.head())
    print("\nDataset Info:")
    print(df.info())
display_dataset_info(df)

#find the mean, min, max for the following - petal_length, petal_width, sepal_length, sepal_width
def calculate_statistics(df):
    stats = {}
    for column in ['petal_length', 'petal_width', 'sepal_length', 'sepal_width']:
        stats[column] = {
            'mean': df[column].mean(),
            'min': df[column].min(),
            'max': df[column].max()
        }
    return stats
statistics = calculate_statistics(df)
print("\nStatistics:")
for column, stat in statistics.items():
    print(f"{column.capitalize()}: Mean = {stat['mean']}, Min = {stat['min']}, Max = {stat['max']}")

#count number of rows present for each type of species present in the dataset.
species_counts = df['species'].value_counts()
print("\nSpecies Counts:")
for species, count in species_counts.items():
    print(f"{species.capitalize()}: {count}")
    
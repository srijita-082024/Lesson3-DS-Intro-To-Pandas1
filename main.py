import pandas as pd

# load data from a file
data = pd.read_csv('titanic.csv')
print(data.head())
print(data.describe())

# print the datatype of each column
print(data.dtypes)

#select multiple columns together
name_and_age = data[['Name', 'Age']]
print(name_and_age.head())
print(name_and_age.shape)

# filter out rows based on a condition
adults = data[data['Age'] >= 18]
print(adults.head())
print(adults.shape)

# combine multiple conditions
class2_and_class3 = data[data['Pclass'].isin([2, 3])]
print(class2_and_class3.head())
print(class2_and_class3.shape)

# get the mean fare of people in each class with gender
male_first_class= data[(data["Sex"] == "male") & (data["Pclass"] == 1)]
print(f"Mean fare for males in first class: {male_first_class['Fare'].mean()}")
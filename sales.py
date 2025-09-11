# Import necessary libraries
import seaborn as sns
import pandas as pd
import numpy as np
from sklearn.datasets import load_iris
import matplotlib.pyplot as plt
#set seaborn style for visuals
sns.set_style('whitegrid')
#task 1: use the iris dataset for analysis
iris = load_iris()
#convert to a dataframe
df = pd.DataFrame(data =iris.data, columns = iris.feature_names)
df['species'] = pd.Categorical.from_codes(iris.target, iris.target_names)
#display first 5 rows
print('the first 5 rows of the iris dataset:')
print(df.head())
#check the datatypes and missing values
print ('data types and missing values:')
print(df.info())
# data analysis
print('basic statistics')
print(df.describe())
#mean
print('the mean of the features:')
group_means = df.groupby('species').mean()
print(group_means)
#data visualization
for column in group_means.columns:
    plt.plot(group_means.index, group_means[column], label=column)
plt.title('Mean Feature Values by Species')
plt.xlabel('Species')
plt.ylabel('Measurements (cm)')
plt.legend()
plt.show()
#barplot
plt.figure(figsize=(10, 6))
sns.barplot(x='species', y='petal length(cm)', data=df)
plt.title('Barplot of Petal Length by Species')
plt.xlabel('Species')
plt.ylabel('Petal Length (cm)')
plt.show()
#histogram
plt.figure(figsize=(10, 6))
sns.histplot(df['sepal length(cm)'], bins=20)
plt.title('distribution of sepal length')
plt.xlabel('sepal length')
plt.ylabel('frequency')
plt.show()
#scatter plot
plt.figure(figsize=(10, 6))
sns.scatterplot(x='sepal length(cm)', y='petal length(cm)')
plt.title('scatter plot of sepal and petal length')
plt.xlabel('sepal length(cm)')
plt.ylabel('petal length(cm)')
plt.legend(title='species')
plt.show()
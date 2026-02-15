import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df=pd.read_csv('heart_data.csv')
print(df.head())
print(df.tail())
print(df.isna().sum())
print(df.duplicated().sum())
data = pd.DataFrame({
    'age': [25, 32, 47, 51, 62, 37, 29],
    'cholesterol': [180, 220, 195, 250, 210, 190, 200]
})
sns.boxplot(data=data['cholesterol'])
plt.title("Cholesterol Boxplot")
plt.ylabel("Cholesterol Level")
plt.show()
mean_value = data['cholesterol'].mean()
print("Mean (Average) of Cholesterol:", mean_value)
correlation = data.corr()
print(correlation)
#single pair correlation
corr_value = data['cholesterol'].corr(data['age'])
print("Correlation between cholesterol and age:", corr_value)
x1=df.iloc[:,1].values      # x1=df.Height
y1=df.iloc[:,2].values      # y1=df.Weight
plt.scatter(x1,y1,label='Height',color='Green',s=1)
plt.xlabel('HEIGHT')
plt.ylabel('WEIGHT')
plt.title("HEIGHT vs WEIGHT CORR")
plt.legend()
plt.show()





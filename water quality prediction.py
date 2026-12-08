import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd

df = pd.read_csv('water_potability.csv')
df.head(9)
df.info()

df.shape
df.describe()
df.isnull().sum()

df.fillna(df.mean(), inplace=True)
df.isnull().sum()

df.Potability.value_counts()

sns.countplot(df['Potability'])
plt.show()

sns.distplot(df['ph'])
plt.show()

sns.histplot(figsize=(14, 14))
plt.show()

plt.figure(figsize=(13, 8))
sns.heatmap(df.corr(), annot=True, cmap='terrain')
plt.show()

from sklearn.model_selection import train_test_split
X_train,X_test,y_train,y_test = train_test_split(X, y, test_size=0.2, random_state=101, shuffle=True)

from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import classification_report, confusion_matrix, accuracy_score

dt = DecisionTreeClassifier(criterion='gini', min_samples_split=10, splitter='best')
dt.fit(X_train, y_train)

prediction = dt.predict(X_test)
print("Confusion Matrix:",confusion_matrix(y_test, prediction))
print("Classification Report:",classification_report(y_test, prediction))
print("Accuracy Score:",accuracy_score(y_test, prediction))

from sklearn.neighbors import KNeighborsClassifier
knn = KNeighborsClassifier(n_neighbors=10)
knn.fit(X_train, y_train)

prediction = knn.predict(X_test)

print("Confusion Matrix:",confusion_matrix(y_test, prediction))
print("Classification Report:",classification_report(y_test, prediction))
print("Accuracy Score:",accuracy_score(y_test, prediction))

from sklearn.linear_model import LogisticRegression
log = LogisticRegression(random_state=0)
print(log.fit(X_train, y_train))

prediction = log.predict(X_test)

print("Confusion Matrix:",confusion_matrix(y_test, prediction))
print("Classification Report:",classification_report(y_test, prediction))
print("Accuracy Score:",accuracy_score(y_test, prediction))
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

data = pd.read_csv('sample_data.csv')
data.head()

from sklearn.model_selection import train_test_split

y = data.pop('TARGET CLASS')
X = data
x_train, x_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

from sklearn.tree import DecisionTreeClassifier
CLF_model = DecisionTreeClassifier(max_depth=3)
CLF_model.fit(x_train, y_train)

from sklearn.metrics import classification_report, confusion_matrix
y_pred = CLF_model.predict(x_test)
accuracy = CLF_model.score(y_pred, y_test)
print("y_predict", y_pred)
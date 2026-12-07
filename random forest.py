
# Random Forest Classification - Pokemon Dataset

import pandas as pd
import numpy as np

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report

# 1. Load dataset
data = pd.read_csv('Pokemon Data.csv')

# 2. Check dataset
print(data.head())
print(data.shape)

# 3. Handle missing values
data['Type 2'] = data['Type 2'].fillna('None')

# 4. Drop unnecessary column
data.drop('Name', axis=1, inplace=True)

# 5. Separate target variable
y = data.pop('Legendary')

# 6. Encode target variable
lb = LabelEncoder()
y = lb.fit_transform(y)

# 7. Convert categorical columns into numerical values
X = pd.get_dummies(data, drop_first=True)

# 8. Split dataset into training and testing
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# 9. Create Random Forest model
model = RandomForestClassifier(random_state=42)

# 10. Train model
model.fit(X_train, y_train)

# 11. Predict results
ypred1 = model.predict(X_test)

# 12. Calculate accuracy
print("Accuracy:", accuracy_score(y_test, ypred1))

# 13. Confusion Matrix
print("Confusion Matrix:")
print(confusion_matrix(y_test, ypred1))

# 14. Classification Report
print("Classification Report:")
print(classification_report(y_test, ypred1))

import numpy as np
import matplotlib.pyplot as plt
from numpy.polynomial.polynomial import Polynomial
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error

np.random.seed(0)
X = np.linspace(0,1,100)
y = np.sin(X) + np.random.normal(0,0.3,size=X.shape)

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

plt.scatter(X_train, y_train, label='TRAINING DATA', color='blue') 
plt.scatter(X_test, y_test, label= 'TESTING DATA', color='red')
plt.legend()
plt.title('UNDERFITTING EXAMPLE')
plt.show()

p1 = Polynomial.fit(X_train, y_train, deg=1)
x_line = np.linspace(0,10,100)

print("TRAIN MSE:", mean_squared_error(y_train, p1(X_train)))
print("TEST MSE:", mean_squared_error(y_test, p1(X_test)))

p2 = Polynomial.fit(X_train, y_train, deg=4)
x_line = np.linspace(0,10,100)

plt.scatter(X_train,y_train, label='TRAINING DATA', color = 'blue')
plt.scatter(X_test, y_test, label = 'TESTING DATA', color = 'red')
plt.legend()
plt.title('GOOD FIT EXAMPLE')
plt.show()

print("TRAIN MSE:", mean_squared_error(y_train, p2(X_train)))
print("TEST MSE:", mean_squared_error(y_test, p2(X_test)))

p3 = Polynomial.fit(X_train, y_train, deg=15)
x_line = np.linspace(0,10,100)

plt.scatter(X_train,y_train, label='TRAINING DATA', color = 'blue')
plt.scatter(X_test, y_test, label = 'TESTING DATA', color = 'red')
plt.legend()
plt.title ('OVERFITTING EXAMPLE')
plt.show()

print("TRAIN MSE:", mean_squared_error(y_train, p3(X_train)))
print("TEST MSE:", mean_squared_error(y_test, p3(X_test)))

degree = range(1, 16)
test_errors = []
train_errors = []

for d in degree:
    p = Polynomial.fit(X_train,y_train, deg=d)
    train_errors.append(mean_squared_error(y_train, p(X_train)))
    test_errors.append(mean_squared_error(y_test, p(X_test)))

plt.plot(degree, train_errors, label = 'TRAINING ERROR', color = 'blue')
plt.plot(degree, test_errors, label = 'TESTING ERROR', color = 'red')
plt.xlabel('Degree of Polynomial')
plt.ylabel('Mean Squared Error')
plt.title('TRAINING AND TESTING ERROR VS DEGREE OF POLYNOMIAL')
plt.legend()
plt.show()
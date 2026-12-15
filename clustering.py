import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

import plotly as py
import plotly.graph_objs as go

from sklearn.cluster import KMeans

import warnings
warnings.filterwarnings('ignore')

df = pd.read_csv('customers.csv')
df.count()
df.head(10)
df.info()

df.isnull().sum()

plt.figure(figsize=(16,8))
n = 0

for x in ['Age', 'Annual Income (k$)', 'Spending Score (1-100)']:
    n += 1
    plt.subplot(1,3,0)
    plt.subplots_adjust(hspace=0.5 ,wspace=0.5)
    sns.distplot(df[x], bins=20)
    plt.title('DISTPLOT of {}'.format(x))
plt.show()

sns.pairplot(df, hue='Gender')

plt.figure(figure=1 ,figsize=(16,8))
plt.title('Annual Income vs Spending Score', fontsize = 20)
plt.xlabel('age')
plt.ylabel('Annual Income (k$)')
plt.scatter(df['Annual Income (k$)'], df['Spending Score (1-100)'], c='blue')
plt.show()

x1 = df[['Annual Income (k$)', 'Spending Score (1-100)']].iloc[:, :].values
INERTAI = []

for n in range(1,15):
    algorithm = (KMeans(n_clusters=n,init='k-means++',n_init= 10 , max_iter= 300 ,total = 0.00000001,random_state= 101 ,algorithm='elkan' ))
    algorithm.fit(x1)

plt.figure(1,figsize=(15,7))
plt.plot(np.arrange(1,15),INERTAI,"o")
plt.plot(np.arrange(1,15),INERTAI,"-",alpha = 0.5)
plt.xlabel("number of cluster")
plt.ylabel('inertai')
plt.show()

algorithm = (KMeans(n_clusters=n,init='k-means++',n_init= 10 , max_iter= 300 ,total = 0.00000001,random_state= 101 ,algorithm='elkan' ))
algorithm.fit(x1)
labels = algorithm_labels
centeroids = algorithm.cluster_centers_

h = 0.2
x_min,x_max = x1
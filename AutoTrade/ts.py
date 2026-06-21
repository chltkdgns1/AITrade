import matplotlib.pyplot as plt
import pandas as pd
import numpy as np
import plotly as py
import plotly.graph_objs as go
import requests
from keras.layers import *
from keras.models import *
from keras.callbacks import *
from datetime import datetime
from sklearn.preprocessing import MinMaxScaler
plt.style.use('bmh')


ret = requests.get('https://poloniex.com/public?command=returnChartData&currencyPair=USDT_BTC&start=1405699200&end=9999999999&period=86400')
js = ret.json()

df = pd.DataFrame(js)
scaler = MinMaxScaler()
df[['close']] = scaler.fit_transform(df[['close']])

price = df['close'].values.tolist()

window_size = 5
x = []
y = []

for i in range(len(price) - window_size):
    x.append([[price[i+j]] for j in range(window_size)])
    y.append(price[window_size + i])

x = np.asarray(x)
y = np.asarray(y)

train_test_split = 1000

x_train = x[:train_test_split, :]
y_train = y[:train_test_split]

x_test = x[train_test_split:, :]
y_test = y[train_test_split :]

model = load_model('bitcoin_01.h5')

train_predict = model.predict(x_train)
test_predict = model.predict(x_test)

print(train_predict)
print(y_train)

for i in range(0,len(train_predict)) :
    train_predict[i] = train_predict[i] * 1000000000


for i in range(0,len(price)) :
    price[i] = price[i] * 1000000000

plt.figure(figsize=(10,10))
plt.plot(price)

split_pt = train_test_split + window_size

plt.plot(np.arange(window_size, split_pt, 1), train_predict, color='g')
# plt.plot(np.arange(split_pt, split_pt + len(test_predict), 1), test_predict, color='r')
plt.show()
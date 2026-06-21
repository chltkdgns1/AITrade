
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

predict_data = np.array([x_train[0]])

model = load_model('bitcoin_03.h5')

plt.figure(figsize=(10,10))
plt.plot(price)

ansPredict = []

for i in range(0,3) :
    res = model.predict(predict_data)
    ansPredict.append(res[0])

    sz = len(predict_data[0])
    
    getPredicData = []

    for k in range(1,sz) :
        getPredicData.append(predict_data[0][k])

    getPredicData.append(res[0])

    predict_data = np.array([getPredicData])

    print('==================')
    print(predict_data)


x_test_result = model.predict(x_test)

split_pt = train_test_split + window_size
# plt.plot(np.arange(window_size, split_pt, 1), train_predict, color='g')

plt.plot(np.arange(split_pt, split_pt + len(ansPredict), 1), ansPredict, color='r')
plt.plot(np.arange(split_pt, split_pt + len(x_test_result ), 1), x_test_result , color='g')

plt.show()
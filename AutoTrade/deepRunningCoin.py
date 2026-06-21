from mainheader import*
from buy import *
from sell import *
from tradeHistory import *
from UserData import*
from datetime import datetime
from keras.layers import *
from keras.models import *
from keras.callbacks import *
from datetime import datetime
from sklearn.preprocessing import MinMaxScaler
import matplotlib.pyplot as plt
import numpy as np
import time 


def setDateString(tData) :
    d = str(tData)
    if len(d) == 1 : return "0" + d
    else : return d

def GetTimeStr(date):
     return str(date.tm_year) + "-" + setDateString(str(date.tm_mon)) + "-" + setDateString(str(date.tm_mday)) + "T" + setDateString(str(date.tm_hour)) + ":"  + setDateString(str(date.tm_min)) + ":" + setDateString(str(date.tm_sec)) +"Z"

# print(getTradePrice("KRW-XRP").json())
# 사고 팔 때 자산 체크 해서 넣어준다. ㅇㅋ?
# 굳이 데이터를 넣어놓을 필요가 없을 듯?

resultData = []
inputData = []

realInputData = []
realResultData = []

nowTime = time.time() + 9 * 3600 
diff = 3600 * 24

for k in range(0,1201) :

    squentialTime = nowTime - diff * (1200 - k)

    date = time.gmtime(squentialTime)
    dateScatter = GetTimeStr(date)

    print("Time : " ,dateScatter)
    data = getTradePriceDay("KRW-XRP", 'days', '30', dateScatter).json()
    
    dataY = []

    
    for i in range(len(data) - 1,0,-1):
        dataX = []
        dataX.append(data[i]['low_price'] )
        dataY.append(dataX)

    inputData.append(dataY)
    resultData.append(data[0]['low_price'] )

    time.sleep(0.1)

    print("실행 index : ", k)

realInputData.append(inputData[len(inputData) - 1])
realResultData.append(resultData[len(resultData) - 1])

inputData = np.array(inputData)
resultData = np.array(resultData)

# model = load_model('upbitDataAbout_Day_Trade_relu_Size1000_ep1000_02.h5')
model = Sequential()
model.add(LSTM(128, activation='relu', input_shape=(29, 1,)))
model.add(Dense(1))
model.compile(loss='mse', optimizer='adam')
model.summary()
model.fit(inputData, resultData, epochs=2000, batch_size=1)
model.save('upbitDataAbout_Day_Low_Trade_relu_Size1200_ep2000_01.h5')

# model = load_model('upbitDataAbout_Day_Hight_relu_01.h5')
predict = model.predict(inputData)

plt.plot(resultData,color='g')
plt.plot(predict,color ='r')
plt.show()




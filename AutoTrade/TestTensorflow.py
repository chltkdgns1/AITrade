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

nowTime = time.time() + 9 * 3600 

date = time.gmtime(nowTime)
dateScatter = GetTimeStr(date)

data = getTradePriceDay("KRW-XRP", 'days', '9', dateScatter).json()

model = load_model('upbitDataAboutDay_03.h5')

inputData = []
dataY = []

res = []
for i in range(len(data) - 1,-1,-1):
    res.append(data[i]['trade_price'])

print(res)

for i in range(len(data) - 2, 0, - 1) :
    dataX = []
    dataX.append(data[i]['trade_price'] )
    dataY.append(dataX)

inputData.append(dataY)
inputData = np.array(inputData)
print(inputData)
resData = data[0]['trade_price']

print("예상가   : " ,model.predict(inputData))
print("실제 가격: ",resData)
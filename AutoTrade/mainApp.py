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
import time 


def setDateString(tData) :
    d = str(tData)
    if len(d) == 1 : return "0" + d
    else : return d


def PriceCheck(price):
    return price >= 5100

userData = User()
myData = userData.findMyData()

getTime = time.time()

model = load_model('upbitDataAbout_Day_Trade_relu_Size1000_ep1000_03.h5')

buyTime = 0 # 매수 걸어놓는 시간을 15 분 이상 두지 않는다.

while(True):
    nowTime = time.time()
    if nowTime - getTime >= 10:

        print("inside Predict")
        getTime = nowTime
        date = time.gmtime(nowTime + 9 * 3600)
        dateScatter = str(date.tm_year) + "-" + setDateString(str(date.tm_mon)) + "-" + setDateString(str(date.tm_mday)) + "T" + setDateString(str(date.tm_hour)) + ":"  + setDateString(str(date.tm_min)) + ":" + setDateString(str(date.tm_sec)) +"Z"

        data = getTradePriceDay("KRW-XRP", 'days', '30', dateScatter).json()

        dataXX = []
        inputData = []
        for i in range(len(data) - 1,0,-1):
            dataX = []
            dataX.append(data[i]['trade_price'])
            dataXX.append(dataX)

        inputData.append(dataXX)


        predict_price = model.predict(inputData)
        print("예측가 : " , predict_price[0][0])

        myData = userData.findMyData()

        print("==================================================================")
        print("Now Time ----------  ", dateScatter," -------------------------------")
        

        data[0]['trade_price'] = float(data[0]['trade_price'])
        data[1]['trade_price'] = float(data[1]['trade_price'])

        myData[1]['balance'] = float(myData[1]['balance'])
        myData[1]['avg_buy_price'] = float(myData[1]['avg_buy_price'])

        krw = float(myData[0]['balance'])                                               # 남은 돈
        xrp = myData[1]['balance'] * data[0]['trade_price']                             # 리플의 현재가에서 갖고 있는 값 
        xrpAvg = myData[1]['avg_buy_price']                                             # 매수 평균가


        realDiffAvgAndNow = data[0]['trade_price'] - xrpAvg                             # 현재 가격과 구매 평균가

        predictTodayPriceDiffer = predict_price[0][0] - data[1]['trade_price']          # 전날 대비 예상 변화 가격
                                    # 당일 예측가   -    전날 가격

        print("Remain Money             :   ", krw)
        print("XRP now Price            :   ", data[0]['trade_price'])
        print("Buy XRP Price            :   ", xrp)
        print("Avg Price                :   ", xrpAvg)
        print("ago Day Price            :   ", data[1]['trade_price'])

        if predictTodayPriceDiffer > 0 and predictTodayPriceDiffer / data[1]['trade_price'] * 100 >= 2.0 :    # 2퍼센트 이상 오를것으로 예상되는 경우 매수
            if krw >= 200000 :  # 20만원 이상인 경우에만
                permitMoney = krw - 200000
                if  PriceCheck(permitMoney) :
                    buyXrpNumber = int(permitMoney / data[0]['trade_price']) # 살 수 있는 xrp 개수
                    buyTime = time.time()

                    print("Differ       :   ", predictTodayPriceDiffer)
                    print("Buy Xrp      :   ", buyXrpNumber)
                    print("Use Money    :   ", permitMoney)
                    print("ago Day Price:   ", data[1]['trade_price'])

        elif (realDiffAvgAndNow < 0 and -realDiffAvgAndNow / xrpAvg * 100 >= 3.0) or (predictTodayPriceDiffer < 0 and -predictTodayPriceDiffer / xrpAvg * 100 >= 3.0) : 
            print("realDiffAvgAndNow        :  ",realDiffAvgAndNow)
            print("predictTodayPriceDiffer  :  ",predictTodayPriceDiffer)
            print("Sell Xrp")



        




    






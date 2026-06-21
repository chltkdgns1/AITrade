from mainheader import*

def getTradePrice(market,time,count,size,start):                              # 일봉 정보
    url = "https://api.upbit.com/v1/candles/" + time + "/" + count

    querystring = {"market": market, "count": size, "to" : start}

    response = requests.request("GET", url, params=querystring)
    return response

def getTradePriceDay(market,time,size,start):                              # 일봉 정보
    url = "https://api.upbit.com/v1/candles/" + time

    querystring = {"market": market, "count": size, "to" : start}

    response = requests.request("GET", url, params=querystring)
    return response

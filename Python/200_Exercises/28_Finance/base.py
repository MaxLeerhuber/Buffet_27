#Run "pip install yfinance" in a terminal

import yfinance as yf
names = ["GOOGL", "AMZN", "NVDA", "AMD", "INTC", "BAC", "YOJ.SG", "TSLA", "AAPL", "MSFT"]
print("Stock List:")
print(names)
choice = int(input("Enter a stock (0-9): "))
stock = yf.Ticker(names[choice])
current_price = stock.history(period="1d")["Close"].iloc[-1]
info = stock.info
for x in range(0,choice+1):
    if x == choice:
       print(names[x])
       print(info["longName"])
       print(info["website"]) 
       print("Current Price:", current_price)
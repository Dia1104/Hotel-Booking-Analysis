import pandas as pd
import matplotlib.pyplot as plt
df=pd.read_csv("hotel_bookings.csv")
print(df.shape)
print(df.isnull().sum())
print("Total Bookings:",len(df))
print("Cancellation %:",df.is_canceled.mean()*100)
print("ADR:",df[df.is_canceled==0].adr.mean())
print("Revenue:",df.revenue.sum())
print(df.groupby("hotel").is_canceled.mean()*100)
print(df.groupby("arrival_date_month").size())
df.groupby("market_segment").size().plot(kind="bar")
plt.title("Bookings by Market Segment"); plt.show()

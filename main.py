# Python Time Series Example (main.py)
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

dates = pd.date_range('20210101', periods=100)
data = np.cumsum(np.random.randn(100))
df = pd.DataFrame({'Value': data}, index=dates)

# Plot time series
plt.figure(figsize=(10,4))
plt.plot(df.index, df['Value'])
plt.title('Random Time Series')
plt.xlabel('Date')
plt.ylabel('Value')
plt.savefig('timeseries.png')
plt.close()

# Moving average
df['MA10'] = df['Value'].rolling(window=10).mean()
plt.figure(figsize=(10,4))
plt.plot(df.index, df['Value'], label='Value')
plt.plot(df.index, df['MA10'], label='MA10')
plt.legend()
plt.title('Time Series with Moving Average')
plt.savefig('timeseries_ma.png')
plt.close()

print("Plots saved: timeseries.png, timeseries_ma.png")

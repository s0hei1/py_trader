import pandas as pd
from httpx import Client

data_address1 = r'C:\Users\Soheil\PycharmProjects\py_trader\.archive\market_data_csv\btc_usdt_2020-01-01_2026-08-23\BTCUSDT-15minute_2020-01-01_2021-12-31.csv'
data_address2 = r'C:\Users\Soheil\PycharmProjects\py_trader\.archive\market_data_csv\btc_usdt_2020-01-01_2026-08-23\BTCUSDT-15minute_2022-01-01_2023-12-31.csv'
data_address3 = r'C:\Users\Soheil\PycharmProjects\py_trader\.archive\market_data_csv\btc_usdt_2020-01-01_2026-08-23\BTCUSDT-15minute_2024-01-01_2026-8-23.csv'

time_frame = 'm15'
broker_id = 1
currency_id = 1

df = pd.read_csv(
    data_address3,
    names=['date', 'time', 'open_', 'high', 'low', 'close', 'volume']
)

df['time_frame_id'] = time_frame
df['symbol_id'] = currency_id
df['broker_id'] = broker_id

df['date_time'] = pd.to_datetime(
    df['date'].astype(str) + ' ' + df['time'].astype(str),
    errors='coerce'
)

df = df.dropna(subset=['date_time']).copy()

df['date_time'] = (
    df['date_time']
    .dt.tz_localize('UTC')
    .dt.strftime('%Y-%m-%dT%H:%M:%S.%fZ')
)

df = df.drop(columns=['date', 'time'])

url = 'candle/create_many'

print(df.loc[0, 'date_time'])

client = Client(
    base_url='http://127.0.0.1:8000/',
    timeout=1000
)

response = client.post(
    url,
    json=df.to_dict(orient='records')
)

print(response.status_code)
print(response.json())
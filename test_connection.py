from bot.client import client
from bot.orders import OrderManager

orders = OrderManager(client)

response = orders.market_sell(
    symbol="BTCUSDT",
    quantity=0.001
)

print(response)
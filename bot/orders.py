from binance.client import Client
from binance.exceptions import BinanceAPIException
from bot.logging_config import logger


class OrderManager:

    def __init__(self, client: Client):
        self.client = client

    def market_buy(self, symbol: str, quantity: float):
        try:
            logger.info(f"Buying {quantity} {symbol}")

            order = self.client.futures_create_order(
                symbol=symbol,
                side="BUY",
                type="MARKET",
                quantity=quantity
            )

            logger.info("Buy order placed successfully.")
            return order

        except BinanceAPIException as e:
            logger.error(f"Buy order failed: {e}")
            return None

    def market_sell(self, symbol: str, quantity: float):
        try:
            logger.info(f"Selling {quantity} {symbol}")

            order = self.client.futures_create_order(
                symbol=symbol,
                side="SELL",
                type="MARKET",
                quantity=quantity
            )

            logger.info("Sell order placed successfully.")
            return order

        except BinanceAPIException as e:
            logger.error(f"Sell order failed: {e}")
            return None
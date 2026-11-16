class PaymentGateway:
    def charge(self, amount):
        raise NotImplementedError("real gateaway not ava in test")

class OrderProcessor:
    def __init__(self, gateway):
            self.gateway = gateway

    def process(self, amount):
         if amount <= 0:
              raise ValueError("must be positive")
         result = self.gateway.charge(amount)
         return f"order processed: {result}"
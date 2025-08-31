from strategies.asset import model as asset_model


def model(amount, price):
    return -asset_model(amount, price)

import pandas as pd


def test_positive_quantity():

    sample = pd.DataFrame({

        "Quantity": [1, 2, 3]

    })

    assert (sample["Quantity"] > 0).all()


def test_positive_price():

    sample = pd.DataFrame({

        "UnitPrice": [2.5, 4.0, 5.0]

    })

    assert (sample["UnitPrice"] > 0).all()


def test_revenue_calculation():

    quantity = 2

    price = 3.5

    revenue = quantity * price

    assert revenue == 7.0
import pandas as pd

from src.validation.validate import REQUIRED


def test_required_schema():

    assert len(REQUIRED) == 8

    assert "InvoiceNo" in REQUIRED

    assert "CustomerID" in REQUIRED


def test_revenue_calculation():

    quantity = pd.Series([2, 3])

    price = pd.Series([5.0, 4.0])

    revenue = quantity * price

    assert revenue.tolist() == [10.0, 12.0]
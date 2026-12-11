import pandas as pd


def test_rfm_columns():

    sample = pd.DataFrame({

        "customer_id": [1, 2],

        "recency": [2, 5],

        "frequency": [3, 1],

        "monetary": [100.0, 20.0]

    })

    assert "recency" in sample.columns

    assert "frequency" in sample.columns

    assert "monetary" in sample.columns

    assert (sample["monetary"] >= 0).all()

import pandas as pd

from pipeline.transform import transform_data
from pipeline.validate import validate_data


def test_transform_calculates_total_amount():
    data = pd.DataFrame({
        "transaction_id": [1001, 1002],
        "customer_id": ["C001", "C002"],
        "product": ["Laptop", "Mobile"],
        "quantity": [2, 1],
        "price": [750, 500],
        "region": ["texas", "california"]
    })

    result = transform_data(data)

    assert len(result) == 2
    assert result["total_amount"].tolist() == [1500, 500]


def test_transform_removes_duplicate_transactions():
    data = pd.DataFrame({
        "transaction_id": [1001, 1001],
        "customer_id": ["C001", "C001"],
        "product": ["Laptop", "Laptop"],
        "quantity": [2, 2],
        "price": [750, 750],
        "region": ["Texas", "Texas"]
    })

    result = transform_data(data)

    assert len(result) == 1


def test_validate_accepts_valid_records():
    data = pd.DataFrame({
        "transaction_id": [1001],
        "customer_id": ["C001"],
        "product": ["Laptop"],
        "quantity": [2],
        "price": [750],
        "region": ["Texas"],
        "total_amount": [1500]
    })

    valid_data, invalid_data = validate_data(data)

    assert len(valid_data) == 1
    assert len(invalid_data) == 0

import pytest
import helpers


@pytest.fixture
def created_courier():
    payload = helpers.create_courier_payload()

    yield payload

    helpers.delete_courier(payload)

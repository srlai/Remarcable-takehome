import pytest

from golden_data.services import load_golden_data


@pytest.fixture
def golden_data(admin_user):
    """The 40-product dataset, for tests that need realistic data."""
    load_golden_data(admin_user)

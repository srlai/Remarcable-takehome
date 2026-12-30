import pytest
from django.urls import reverse


@pytest.mark.parametrize("name", ["schema", "docs"])
def test_api_docs_load(client, name):
    assert client.get(reverse(name)).status_code == 200

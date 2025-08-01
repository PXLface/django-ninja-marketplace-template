"""
1. Test product count: product count zero, product count with existing products
2. Test product returns all/, w/pagination, test filter (description, title, no match)
"""
import pytest
from core.apps.products.fitlers.products import ProductFilters
from tests.facttories.products import ProductModelFactory
from tests.services.conftest import IProductService

from api.filters import PaginationIn



@pytest.mark.django_db
def test_get_products_count_zero(product_service: IProductService):
    """Test product count zero with no products in database."""
    products_count = product_service.get_product_count(ProductFilters())
    assert products_count == 0, f'{products_count=}'


@pytest.mark.django_db
def test_get_product_count_exists(product_service: IProductService):
    """"""
    expected_count = 5
    ProductModelFactory.create_batch(size=expected_count)
    products_count = product_service.get_product_count(ProductFilters())
    assert products_count == expected_count, f'{products_count=}'


@pytest.mark.django_db
def test_get_products_all(product_service: IProductService):
    """"""
    expected_count = 5
    products = ProductModelFactory.create_batch(size=expected_count)
    products_titles = {product.title for product in products}

    fetched_products = product_service.get_product_list(ProductFilters(), PaginationIn())
    fetched_titles = {product.title for product in fetched_products}

    assert len(fetched_titles) == expected_count, f'{fetched_titles=}'
    assert products_titles == fetched_titles, f'{products_titles=}'

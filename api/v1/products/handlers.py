from django.http import HttpRequest
from ninja import (
    Query,
    Router,
)

from api.filters import (
    PaginationIn,
    PaginationOut,
)
from api.schemas import (
    ApiResponse,
    ListPaginatedResponse,
)

from api.v1.products.schemas import ProductSchema
from api.v1.products.filters import ProductFilters
from core.apps.products.fitlers.products import ProductFilters as ProductFiltersEntity
from core.project.containers import get_container
from core.apps.products.services.products import (
    IProductService,
    ORMProductService,
)

router = Router(tags=["Products"])


@router.get('', response=ApiResponse[ListPaginatedResponse[ProductSchema]])
def get_product_lits(
    request: HttpRequest,
    filters: Query[ProductFilters],
    pagination_in: Query[PaginationIn],
) -> ApiResponse[ListPaginatedResponse[ProductSchema]]:
    container = get_container()
    service: IProductService = container.resolve(IProductService)
    
    product_list = service.get_product_list(
        filters=ProductFiltersEntity(search=filters.search),
        pagination=pagination_in,
    )
    product_count = service.get_product_count(filters=filters)
    items = [ProductSchema.from_entity(obj) for obj in product_list]
    pagination_out = PaginationOut(
        offset=0,
        limit=product_count,
        total=product_count,
    )
    return ApiResponse(data=ListPaginatedResponse(items=items, pagination=pagination_out))
 
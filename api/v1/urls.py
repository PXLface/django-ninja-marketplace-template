from ninja import Router

from api.v1.products.handlers import router as product_router


router = Router(tags=['v1'])
router.add_router('products/', product_router)

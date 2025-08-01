from dataclasses import dataclass

from core.apps.common.exceptions import ServiceException


@dataclass
class ProductNotFound(ServiceException):
    product_id: str
    
    @property
    def message(self):
        return 'Product not found'




from dataclasses import dataclass

from core.apps.common.exceptions import ServiceException


@dataclass
class CustomerTokenInvalid(ServiceException):
    token: str
    
    @property
    def message(self):
        return 'A customer with provided token not found'
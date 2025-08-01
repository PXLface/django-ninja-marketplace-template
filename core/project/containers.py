from functools import lru_cache
from logging import (
    getLogger,
    Logger,
)

import punq

from core.apps.customers.services.auth import (
    AuthService,
    IAuthService,
)
from core.apps.customers.services.codes import (
    DjangoCacheCodeService,
    ICodeService,
)
from core.apps.customers.services.customers import (
    ICustomerService,
    ORMCustomerService,
)
from core.apps.customers.services.senders import (
    ComposedSenderService,
    DummySenderService,
    EmailSenderService,
    ISenderService,
)
from core.apps.products.services.products import (
    IProductService,
    ORMProductService,
)
from core.apps.products.services.reviews import (
    ComposedReviewValidatorService,
    IReviewService,
    IReviewValidatorService,
    ORMReviewService,
    ReviewRatingValidatorService,
    SingleReviewValidatorService,
)
from core.apps.products.use_cases.reviews.create import CreateReviewUseCase


@lru_cache(1)
def get_container() -> punq.Container:
    return _initialize_container()


def _initialize_container() -> punq.Container:

    container = punq.Container()

    # Initialize products
    container.register(IProductService, ORMProductService)

    # Initialize customers
    container.register(ICustomerService, ORMCustomerService)
    container.register(ICodeService, DjangoCacheCodeService)
    container.register(
        ISenderService,
        ComposedSenderService,
        sender_services=(
            DummySenderService(),
            EmailSenderService(),
        ),
    )
    container.register(IAuthService, AuthService)
    container.register(IReviewService, ORMReviewService)
    container.register(
        IReviewValidatorService, ComposedReviewValidatorService, validators=[
            SingleReviewValidatorService(service=container.resolve(IReviewService)),
        ],
    )

    container.register(SingleReviewValidatorService)
    container.register(ReviewRatingValidatorService)
    container.register(Logger, factory=getLogger, name='elasticapm.errors')

    def build_validators() -> IReviewValidatorService:
        return ComposedReviewValidatorService(
            validators=[
                container.resolve(SingleReviewValidatorService),
                container.resolve(ReviewRatingValidatorService),
            ],
        )
    container.register(IReviewValidatorService, factory=build_validators)
    container.register(CreateReviewUseCase)

    return container

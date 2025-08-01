from abc import (
    ABC,
    abstractmethod,
)
from dataclasses import dataclass

from core.apps.customers.entities import Customer as CustomerEntity
from core.apps.products.entities.products import Product as ProductEntity
from core.apps.products.entities.reviews import Reviews as ReviewEntity
from core.apps.products.exceptions.reviews import (
    ReviewInvalidRating,
    SingleReviewError,
)
from core.apps.products.models.reviews import Review as ReviewModel


class IReviewService(ABC):

    @abstractmethod
    def check_review_exists(
        self,
        review: ReviewEntity,
        customer: CustomerEntity,
        product: ProductEntity,
    ) -> bool:
        ...

    @abstractmethod
    def save_review(
        self,
        review: ReviewEntity,
        customer: CustomerEntity | None,
        product: ProductEntity | None,
    ) -> ReviewEntity:
        ...


class ORMReviewService(IReviewService):

    def save_review(
        self,
        review: ReviewEntity,
        customer: CustomerEntity,
        product: ProductEntity,
    ) -> ReviewEntity:
        review_dto = ReviewModel.from_entity(
            review=review,
            product=product,
            customer=customer,
        )

        review_dto.save()
        return review_dto.to_entity()

    def check_review_exists(
        self,
        customer: CustomerEntity,
        product: ProductEntity,
    ) -> bool:
        return ReviewModel.objects.filter(product_id=product.id, customer_id=customer.id).exists()


class IReviewValidatorService(ABC):
    def validate(
        self,
        customer: CustomerEntity,
        product: ProductEntity,
        review: ReviewEntity,
    ):
        ...


@dataclass
class SingleReviewValidatorService(IReviewValidatorService):
    service: IReviewService

    def validate(
        self,
        customer: CustomerEntity,
        product: ProductEntity,
        *args,
        **kwargs,
    ):
        if self.service.check_review_exists(product=product, customer=customer):
            raise SingleReviewError(product_id=product.id, customer_id=customer.id)


class ReviewRatingValidatorService(IReviewValidatorService):
    def validate(
        self,
        review: ReviewEntity,
        *args,
        **kwargs,
    ):
        # TODO: Константы
        if not 1 <= review.rating <= 5:
            raise ReviewInvalidRating(rating=review.rating)


@dataclass
class ComposedReviewValidatorService(IReviewValidatorService):
    validators: list[IReviewValidatorService]

    def validate(
        self,
        review: ReviewEntity,
        customer: CustomerEntity | None = None,
        product: ProductEntity | None = None,
    ):
        for validator in self.validators:
            validator.validate(review=review, customer=customer, product=product)

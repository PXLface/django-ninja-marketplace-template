from abc import (
    ABC,
    abstractmethod,
)
from dataclasses import dataclass
from typing import Iterable

from core.apps.customers.entities import Customer


class ISenderService(ABC):
    @abstractmethod
    def send_code(self, customer: Customer, code: str) -> None:
        ...


class DummySenderService(ISenderService):
    def send_code(self, customer: Customer, code: str) -> None:
        print(f'Code to user: {customer}, sent: {code}')


class EmailSenderService(ISenderService):
    def send_code(self, customer: Customer, code: str) -> None:
        print(f'Code to user: {customer}, sent: {code} to user email: admin@admin')


@dataclass
class ComposedSenderService(ISenderService):
    sender_services: Iterable[ISenderService]

    def send_code(self, customer: Customer, code: str):
        for service in self.sender_services:
            service.send_code(customer, code)

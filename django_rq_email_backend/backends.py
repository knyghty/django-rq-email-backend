from typing import TYPE_CHECKING
from typing import cast

from django.core.mail.backends.base import BaseEmailBackend

from .tasks import send_email

if TYPE_CHECKING:
    from collections.abc import Sequence

    from django.core.mail import EmailMessage
    from rq.job import Job


class RQEmailBackend(BaseEmailBackend):
    def __init__(self, fail_silently: bool = False, **kwargs: object) -> None:
        super().__init__(fail_silently)
        self.init_kwargs = kwargs

    def send_messages(
        self, email_messages: "Sequence[EmailMessage]", **kwargs: "dict[str, object]"
    ) -> list["Job"]:
        kwargs["_backend_init_kwargs"] = self.init_kwargs
        return [
            cast("Job", send_email.delay(message, **kwargs))
            for message in email_messages
        ]

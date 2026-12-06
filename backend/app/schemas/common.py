from datetime import UTC, datetime
from typing import Annotated, ClassVar

from netmiko.ssh_dispatcher import platforms
from pydantic import AfterValidator, BaseModel, Field, StringConstraints, model_validator

from app.core.security import MAX_PASSWORD_BYTES


def Text(max_length: int, min_length: int = 1):  # noqa: N802 - used like a type
    return Annotated[str, StringConstraints(min_length=min_length, max_length=max_length)]


def _check_password(value: str) -> str:
    if len(value.encode()) > MAX_PASSWORD_BYTES:
        raise ValueError(f"must be at most {MAX_PASSWORD_BYTES} bytes")
    return value


def _check_device_type(value: str) -> str:
    if value not in platforms:
        raise ValueError("is not a Netmiko device type, such as cisco_ios")
    return value


def _as_utc(value: datetime) -> datetime:
    # The database stores naive UTC timestamps; label them so clients can tell.
    return value.replace(tzinfo=UTC) if value.tzinfo is None else value


Password = Annotated[str, Field(min_length=1), AfterValidator(_check_password)]
DeviceType = Annotated[str, AfterValidator(_check_device_type)]
Port = Annotated[int, Field(ge=1, le=65535)]
Email = Annotated[str, StringConstraints(max_length=100, pattern=r"^[^@\s]+@[^@\s]+$")]
UTCDateTime = Annotated[datetime, AfterValidator(_as_utc)]


class PatchModel(BaseModel):
    """Base for PATCH bodies: omitted fields stay as they are, null clears a field.

    Fields listed in ``required`` back NOT NULL columns, so null is rejected for them.
    """

    required: ClassVar[frozenset[str]] = frozenset()

    @model_validator(mode="after")
    def _reject_null_for_required(self):
        nulls = sorted(f for f in self.model_fields_set & self.required if getattr(self, f) is None)
        if nulls:
            raise ValueError(f"{', '.join(nulls)} cannot be null")
        return self

    def changes(self) -> dict:
        return self.model_dump(exclude_unset=True)

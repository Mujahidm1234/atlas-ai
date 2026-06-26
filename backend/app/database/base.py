from sqlalchemy.orm import DeclarativeBase


class Base(DeclarativeBase):
    pass


# Import models here so SQLAlchemy knows about them
from app.models.user import User  # noqa

from app.models.workflow import Workflow
from pydantic import BaseModel, ConfigDict
from pydantic.alias_generators import to_camel


class BaseOrmModel(BaseModel):
    """
    Base model that includes from_attributes flag.
    """

    model_config = ConfigDict(from_attributes=True)


class BaseCamelCaseModel(BaseModel):
    """
    Base model that serializes from camel case.
    """

    model_config = ConfigDict(alias_generator=to_camel, populate_by_name=True)

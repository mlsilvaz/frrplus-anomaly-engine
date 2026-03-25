from typing import Annotated, List

from pydantic import BaseModel, Field


FeatureVector = Annotated[List[float], Field(min_length=4, max_length=4)]


class TransactionInput(BaseModel):
    features: FeatureVector


class BatchInput(BaseModel):
    items: List[FeatureVector] = Field(..., min_length=1)

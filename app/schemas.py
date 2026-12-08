import uuid
from datetime import datetime
from enum import Enum

from pydantic import BaseModel, ConfigDict, EmailStr, Field


class LoyaltyTier(str, Enum):
    STANDARD = "STANDARD"
    SILVER = "SILVER"
    GOLD = "GOLD"
    PLATINUM = "PLATINUM"


class AccountCreate(BaseModel):
    account_holder_name: str = Field(min_length=1, max_length=120)
    email: EmailStr | None = None
    loyalty_tier: LoyaltyTier = LoyaltyTier.STANDARD


class AccountOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    account_id: uuid.UUID
    account_holder_name: str
    email: EmailStr | None
    loyalty_tier: LoyaltyTier
    updated_at: datetime

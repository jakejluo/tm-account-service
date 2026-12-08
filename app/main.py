import uuid

from fastapi import Depends, FastAPI, HTTPException
from sqlalchemy.orm import Session

from app.db import get_session
from app.events import ACCOUNT_UPDATED_TOPIC, EventPublisher, account_updated_event, build_publisher
from app.models import Account
from app.schemas import AccountCreate, AccountOut

app = FastAPI(title="account-service", version="1.1.0")
_publisher = build_publisher()


def get_publisher() -> EventPublisher:
    return _publisher


@app.get("/v1/accounts/{account_id}", response_model=AccountOut)
def get_account(account_id: uuid.UUID, session: Session = Depends(get_session)) -> Account:
    account = session.get(Account, account_id)
    if account is None:
        raise HTTPException(status_code=404, detail="account not found")
    return account


@app.post("/v1/accounts", response_model=AccountOut, status_code=201)
def create_account(
    body: AccountCreate,
    session: Session = Depends(get_session),
    publisher: EventPublisher = Depends(get_publisher),
) -> Account:
    account = Account(
        account_holder_name=body.account_holder_name,
        email=body.email,
        loyalty_tier=body.loyalty_tier.value,
    )
    session.add(account)
    session.commit()
    session.refresh(account)
    publisher.publish(ACCOUNT_UPDATED_TOPIC, str(account.account_id), account_updated_event(account))
    return account

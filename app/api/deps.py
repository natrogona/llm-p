from typing import AsyncGenerator

from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.session import AsyncSessionLocal
from app.repositories.chat_messages import ChatMessageRepository
from app.repositories.users import UserRepository
from app.services.openrouter_client import OpenRouterClient
from app.usecases.auth import AuthUseCase
from app.usecases.chat import ChatUseCase

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")


async def get_session() -> AsyncGenerator[AsyncSession, None]:
    async with AsyncSessionLocal() as session:
        yield session


def get_user_repo(session: AsyncSession = Depends(get_session)) -> UserRepository:
    return UserRepository(session)


def get_chat_repo(session: AsyncSession = Depends(get_session)) -> ChatMessageRepository:
    return ChatMessageRepository(session)


def get_auth_usecase(user_repo: UserRepository = Depends(get_user_repo)) -> AuthUseCase:
    return AuthUseCase(user_repo)


def get_chat_usecase(
    chat_repo: ChatMessageRepository = Depends(get_chat_repo),
) -> ChatUseCase:
    return ChatUseCase(chat_repo=chat_repo, llm_client=OpenRouterClient())


async def get_current_user_id(token: str = Depends(oauth2_scheme)) -> int:
    from app.core.security import decode_access_token

    try:
        payload = decode_access_token(token)
        return int(payload["sub"])
    except (ValueError, KeyError) as e:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Could not validate credentials",
            headers={"WWW-Authenticate": "Bearer"},
        ) from e
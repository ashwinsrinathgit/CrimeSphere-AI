from __future__ import annotations

from fastapi import APIRouter, Depends

from ..deps import get_current_user, get_store
from ..schemas import ChatRequest, ChatVoiceRequest
from ..store import CrimeSphereStore


router = APIRouter(prefix="/chat", tags=["Chat"])


@router.post("")
def post_chat(
    payload: ChatRequest,
    _: dict = Depends(get_current_user),
    store: CrimeSphereStore = Depends(get_store),
) -> dict:
    return store.chat(payload.message, payload.language)


@router.post("/voice")
def post_chat_voice(
    payload: ChatVoiceRequest,
    _: dict = Depends(get_current_user),
    store: CrimeSphereStore = Depends(get_store),
) -> dict:
    return store.chat(payload.transcript, payload.language)


@router.get("/history")
def get_chat_history(
    _: dict = Depends(get_current_user),
    store: CrimeSphereStore = Depends(get_store),
) -> dict:
    return {"items": store.chat_history_items()}


@router.post("/export")
def export_chat(
    _: dict = Depends(get_current_user),
    store: CrimeSphereStore = Depends(get_store),
) -> dict:
    return store.export_chat()


@router.get("/export")
def export_chat_get(
    _: dict = Depends(get_current_user),
    store: CrimeSphereStore = Depends(get_store),
) -> dict:
    return store.export_chat()

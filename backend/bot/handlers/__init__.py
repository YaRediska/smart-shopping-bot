from aiogram import Router

from bot.handlers.start import router as start_router

def get_main_router() -> Router:
    root = Router(name="root")
    root.include_router(start_router)
    return root

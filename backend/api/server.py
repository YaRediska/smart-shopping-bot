from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(
    title="Smart Shopping API",
    description="API для Mini App: мэтчинг меню и список покупок",
    version="0.1.0",
)

# CORS: разрешаем запросы с любого домена (Telegram Mini App открывается с разных источников)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/api/matching")
async def get_matching() -> dict:
    """Мок данных для этапа сопоставления: блюда из меню и варианты рецептов."""
    return {
        "dishes": [
            {
                "id": "dish_1",
                "menu_name": "Овсянка с ягодами",
                "recipes": [
                    {"id": "rec_1", "title": "Овсянка с черникой и мёдом"},
                    {"id": "rec_2", "title": "Овсяная каша с малиной"},
                ],
                "selected_recipe_id": None,
            },
            {
                "id": "dish_2",
                "menu_name": "Куриный суп",
                "recipes": [
                    {"id": "rec_3", "title": "Куриный суп с лапшой"},
                    {"id": "rec_4", "title": "Куриный бульон с овощами"},
                ],
                "selected_recipe_id": None,
            },
        ],
    }


@app.get("/api/shopping-list")
async def get_shopping_list() -> dict:
    """Мок данных списка покупок: ингредиенты по категориям."""
    return {
        "people_count": 2,
        "days_count": 3,
        "categories": [
            {
                "id": "cat_1",
                "name": "Овощи",
                "items": [
                    {"id": "item_1", "name": "Морковь", "amount": "2 шт.", "checked": False},
                    {"id": "item_2", "name": "Лук репчатый", "amount": "3 шт.", "checked": False},
                    {"id": "item_3", "name": "Картофель", "amount": "500 г", "checked": False},
                ],
            },
            {
                "id": "cat_2",
                "name": "Молочные продукты",
                "items": [
                    {"id": "item_4", "name": "Молоко", "amount": "1 л", "checked": False},
                    {"id": "item_5", "name": "Сливочное масло", "amount": "200 г", "checked": False},
                ],
            },
            {
                "id": "cat_3",
                "name": "Крупы и бакалея",
                "items": [
                    {"id": "item_6", "name": "Овсяные хлопья", "amount": "400 г", "checked": False},
                    {"id": "item_7", "name": "Соль", "amount": "по вкусу", "checked": False},
                ],
            },
        ],
    }


@app.get("/health")
async def health() -> dict:
    """Проверка доступности API."""
    return {"status": "ok"}

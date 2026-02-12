import { useState } from 'react';

const MOCK_DISHES = [
  {
    id: 'dish_1',
    menuName: 'Овсянка с ягодами',
    recipes: [
      { id: 'rec_1', title: 'Овсянка с черникой и мёдом' },
      { id: 'rec_2', title: 'Овсяная каша с малиной' },
    ],
  },
  {
    id: 'dish_2',
    menuName: 'Куриный суп',
    recipes: [
      { id: 'rec_3', title: 'Куриный суп с лапшой' },
      { id: 'rec_4', title: 'Куриный бульон с овощами' },
    ],
  },
];

function MatchingScreen({ onNavigateToList }) {
  const [selected, setSelected] = useState({});
  const handleSelect = (dishId, recipeId) => {
    setSelected((prev) => ({ ...prev, [dishId]: recipeId }));
  };
  const handleCalculate = () => {
    onNavigateToList?.();
  };

  return (
    <div className="matching-screen">
      <h2 className="screen-title">Проверка меню</h2>
      <p className="screen-desc">Выберите рецепт для каждого блюда.</p>
      <ul className="dish-list">
        {MOCK_DISHES.map((dish) => (
          <li key={dish.id} className="dish-item">
            <label className="dish-name">{dish.menuName}</label>
            <select
              className="dish-select"
              value={selected[dish.id] ?? ''}
              onChange={(e) => handleSelect(dish.id, e.target.value)}
              aria-label={`Рецепт для ${dish.menuName}`}
            >
              <option value="">— выбрать рецепт —</option>
              {dish.recipes.map((r) => (
                <option key={r.id} value={r.id}>
                  {r.title}
                </option>
              ))}
            </select>
          </li>
        ))}
      </ul>
      <button type="button" className="btn-primary" onClick={handleCalculate}>
        Подтвердить и рассчитать
      </button>
    </div>
  );
}

export default MatchingScreen;

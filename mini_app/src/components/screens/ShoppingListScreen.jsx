import { useState } from 'react';

const MOCK_CATEGORIES = [
  {
    id: 'cat_1',
    name: 'Овощи',
    items: [
      { id: 'item_1', name: 'Морковь', amount: '2 шт.' },
      { id: 'item_2', name: 'Лук репчатый', amount: '3 шт.' },
      { id: 'item_3', name: 'Картофель', amount: '500 г' },
    ],
  },
  {
    id: 'cat_2',
    name: 'Молочные продукты',
    items: [
      { id: 'item_4', name: 'Молоко', amount: '1 л' },
      { id: 'item_5', name: 'Сливочное масло', amount: '200 г' },
    ],
  },
  {
    id: 'cat_3',
    name: 'Крупы и бакалея',
    items: [
      { id: 'item_6', name: 'Овсяные хлопья', amount: '400 г' },
      { id: 'item_7', name: 'Соль', amount: 'по вкусу' },
    ],
  },
];

function ShoppingListScreen() {
  const [checked, setChecked] = useState({});

  const toggle = (itemId) => {
    setChecked((prev) => ({ ...prev, [itemId]: !prev[itemId] }));
  };

  return (
    <div className="shopping-screen">
      <h2 className="screen-title">Список покупок</h2>
      <p className="screen-desc">Отметьте купленное.</p>
      <div className="categories">
        {MOCK_CATEGORIES.map((cat) => (
          <section key={cat.id} className="category">
            <h3 className="category-name">{cat.name}</h3>
            <ul className="item-list">
              {cat.items.map((item) => (
                <li key={item.id} className="item-row">
                  <label className="item-label">
                    <input
                      type="checkbox"
                      checked={Boolean(checked[item.id])}
                      onChange={() => toggle(item.id)}
                      className="item-checkbox"
                    />
                    <span className={checked[item.id] ? 'item-name checked' : 'item-name'}>
                      {item.name}
                    </span>
                    <span className="item-amount">{item.amount}</span>
                  </label>
                </li>
              ))}
            </ul>
          </section>
        ))}
      </div>
    </div>
  );
}

export default ShoppingListScreen;

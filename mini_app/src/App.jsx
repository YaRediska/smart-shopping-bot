import { useEffect, useState } from 'react';
import { init } from '@telegram-apps/sdk';
import MatchingScreen from './components/screens/MatchingScreen';
import ShoppingListScreen from './components/screens/ShoppingListScreen';
import './App.css';

const SCREENS = {
  matching: 'matching',
  shopping: 'shopping',
};

function isTelegramWebApp() {
  return typeof window !== 'undefined' && Boolean(window.Telegram?.WebApp?.initData || window.Telegram?.WebApp);
}

function App() {
  const [isWebApp, setIsWebApp] = useState(false);
  const [screen, setScreen] = useState(SCREENS.matching);

  useEffect(() => {
    const run = async () => {
      try {
        await init();
        setIsWebApp(isTelegramWebApp());
        if (window.Telegram?.WebApp?.ready) {
          window.Telegram.WebApp.ready();
        }
        if (window.Telegram?.WebApp?.expand) {
          window.Telegram.WebApp.expand();
        }
      } catch {
        setIsWebApp(isTelegramWebApp());
      }
    };
    run();
  }, []);

  return (
    <div className="app">
      {!isWebApp && (
        <div className="app-banner" role="status">
          Открыто вне Telegram. Для полного опыта откройте через бота.
        </div>
      )}
      <div className="app-nav">
        <button
          type="button"
          className={screen === SCREENS.matching ? 'active' : ''}
          onClick={() => setScreen(SCREENS.matching)}
        >
          Меню
        </button>
        <button
          type="button"
          className={screen === SCREENS.shopping ? 'active' : ''}
          onClick={() => setScreen(SCREENS.shopping)}
        >
          Список
        </button>
      </div>
      {screen === SCREENS.matching && <MatchingScreen onNavigateToList={() => setScreen(SCREENS.shopping)} />}
      {screen === SCREENS.shopping && <ShoppingListScreen />}
    </div>
  );
}

export default App;

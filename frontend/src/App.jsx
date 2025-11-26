import React from 'react';
import PanelLayout from './components/PanelLayout';
import ChatWindow from './components/ChatWindow';
import ProductGrid from './components/ProductGrid';
import CartPanel from './components/CartPanel';
import useStore from './store/useStore';

function App() {
  const { selectedProduct } = useStore();

  return (
    <>
      <header className="app-header bg-gray-800 text-white p-4 flex justify-between items-center">
          <div className="app-logo text-xl font-bold">Conversational Web Shopper</div>
      </header>

      <div className="app-container">
        <PanelLayout
          left={<ChatWindow />}
          middle={<ProductGrid />}
          right={selectedProduct ? <CartPanel /> : null}
        />
      </div>
    </>
  );
}

export default App;

import React from 'react';
import PanelLayout from './components/PanelLayout';
import ChatWindow from './components/ChatWindow';
import ProductGrid from './components/ProductGrid';
import CartPanel from './components/CartPanel';
import useStore from './store/useStore';

function App() {
  const { selectedProduct } = useStore();

  return (
    <PanelLayout
      left={<ChatWindow />}
      middle={<ProductGrid />}
      right={selectedProduct ? <CartPanel /> : null}
    />
  );
}

export default App;

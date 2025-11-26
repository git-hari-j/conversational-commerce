import React from 'react';
import useStore from '../store/useStore';
import { addToCart as addToCartAPI } from '../services/api';

const CartPanel = () => {
  const { selectedProduct, cartItems, addToCart, setSelectedProduct } = useStore();

  const handleAddToCart = async () => {
    if (selectedProduct) {
      try {
        await addToCartAPI(selectedProduct);
        addToCart(selectedProduct);
      } catch (error) {
        console.error("Failed to add item to cart:", error);
      }
    }
  };

  return (
    <div className="bg-white rounded-lg shadow-md p-4">
      <button
        onClick={() => setSelectedProduct(null)}
        className="mb-4 text-blue-500 hover:underline"
      >
        &larr; Back to search results
      </button>

      {selectedProduct && (
        <div className="mb-8">
          <h2 className="text-2xl font-bold mb-4">{selectedProduct.title}</h2>
          <img src={selectedProduct.image} alt={selectedProduct.title} className="w-full h-64 object-cover mb-4 rounded-md" />
          <p className="text-gray-700 text-2xl font-bold mb-4">{selectedProduct.price}</p>
          <button
            onClick={handleAddToCart}
            className="w-full mt-4 p-2 bg-green-500 text-white rounded hover:bg-green-600"
          >
            Add to Cart
          </button>
        </div>
      )}

      <div>
        <h2 className="text-2xl font-bold mb-4">Shopping Cart</h2>
        {cartItems.length === 0 ? (
          <p>Your cart is empty.</p>
        ) : (
          <ul>
            {cartItems.map((item, index) => (
              <li key={index} className="flex justify-between items-center mb-2 p-2 border-b border-gray-200">
                <span>{item.title}</span>
                <span>{item.price}</span>
              </li>
            ))}
          </ul>
        )}
      </div>
    </div>
  );
};

export default CartPanel;

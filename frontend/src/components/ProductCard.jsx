import React from 'react';
import useStore from '../store/useStore';

const ProductCard = ({ product }) => {
  const { setSelectedProduct } = useStore();

  return (
    <div
      className="border border-gray-300 rounded-lg p-4 cursor-pointer hover:shadow-lg"
      onClick={() => setSelectedProduct(product)}
    >
      <img src={product.image} alt={product.title} className="w-full h-48 object-cover mb-4" />
      <h3 className="text-lg font-bold">{product.title}</h3>
      <p className="text-gray-700">{product.price}</p>
    </div>
  );
};

export default ProductCard;

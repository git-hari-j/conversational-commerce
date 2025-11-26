import React from 'react';
import useStore from '../store/useStore';
import ProductCard from './ProductCard';

const ProductGrid = () => {
  const { searchResults, isLoading } = useStore();

  if (isLoading) {
    return <div>Loading...</div>;
  }

  return (
    <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
      {searchResults.map((product, index) => (
        <ProductCard key={index} product={product} />
      ))}
    </div>
  );
};

export default ProductGrid;

import React from 'react';

const PanelLayout = ({ left, middle, right }) => {
  return (
    <div className="flex h-screen bg-gray-100">
      <div className="w-1/3 p-4">{left}</div>
      <div className="w-1/3 p-4 border-l border-r border-gray-300">{middle}</div>
      <div className="w-1/3 p-4">{right}</div>
    </div>
  );
};

export default PanelLayout;

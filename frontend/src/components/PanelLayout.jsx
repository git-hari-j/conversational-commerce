import React from 'react';

const PanelLayout = ({ left, middle, right }) => {
  return (
    <div className="flex h-screen bg-gray-100">
      <div className="w-1/3 p-4">{left}</div>
      <div className={`p-4 border-l border-r border-gray-300 ${right ? 'w-1/3' : 'w-2/3'}`}>
        {middle}
      </div>
      {right && <div className="w-1/3 p-4">{right}</div>}
    </div>
  );
};

export default PanelLayout;

import React from 'react';

const StatCard = ({ title, value, icon: Icon, color = 'primary' }) => {
  const colorClasses = {
    primary: 'bg-primary',
    secondary: 'bg-secondary',
    danger: 'bg-danger',
    warning: 'bg-warning',
  };

  return (
    <div className="bg-white rounded-lg shadow-md p-6">
      <div className="flex items-center justify-between">
        <div>
          <p className="text-gray-600 text-sm mb-1">{title}</p>
          <p className="text-3xl font-bold text-gray-800">{value.toLocaleString('fa-IR')}</p>
        </div>
        {Icon && (
          <div className={`${colorClasses[color]} p-3 rounded-full`}>
            <Icon size={24} className="text-white" />
          </div>
        )}
      </div>
    </div>
  );
};

export default StatCard;

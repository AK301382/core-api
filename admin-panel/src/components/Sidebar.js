import React from 'react';
import { Link, useLocation, useNavigate } from 'react-router-dom';
import { Home, Users, Car, MapPin, DollarSign, Tag, LogOut } from 'lucide-react';
import { authService } from '../services/adminService';

const Sidebar = () => {
  const location = useLocation();
  const navigate = useNavigate();

  const menuItems = [
    { path: '/dashboard', icon: Home, label: 'داشبورد' },
    { path: '/users', icon: Users, label: 'کاربران' },
    { path: '/drivers', icon: Car, label: 'رانندگان' },
    { path: '/transacts', icon: MapPin, label: 'سفرها' },
    { path: '/price-types', icon: DollarSign, label: 'تعرفه‌ها' },
    { path: '/discounts', icon: Tag, label: 'تخفیفات' },
  ];

  const handleLogout = () => {
    authService.logout();
    navigate('/login');
  };

  return (
    <div className="bg-gray-800 text-white w-64 min-h-screen p-4">
      <div className="mb-8">
        <h1 className="text-2xl font-bold text-primary">پنل مدیریت اسنپ</h1>
      </div>

      <nav className="space-y-2">
        {menuItems.map((item) => {
          const Icon = item.icon;
          const isActive = location.pathname === item.path;

          return (
            <Link
              key={item.path}
              to={item.path}
              className={`flex items-center space-x-3 space-x-reverse px-4 py-3 rounded-lg transition-colors ${
                isActive
                  ? 'bg-primary text-white'
                  : 'hover:bg-gray-700'
              }`}
            >
              <Icon size={20} />
              <span>{item.label}</span>
            </Link>
          );
        })}
      </nav>

      <button
        onClick={handleLogout}
        className="flex items-center space-x-3 space-x-reverse px-4 py-3 rounded-lg hover:bg-red-600 transition-colors mt-8 w-full"
      >
        <LogOut size={20} />
        <span>خروج</span>
      </button>
    </div>
  );
};

export default Sidebar;

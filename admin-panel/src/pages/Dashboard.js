import React, { useEffect, useState } from 'react';
import { Users, Car, MapPin, DollarSign } from 'lucide-react';
import StatCard from '../components/StatCard';
import Card from '../components/Card';
import { adminService } from '../services/adminService';

const Dashboard = () => {
  const [stats, setStats] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');

  useEffect(() => {
    fetchStats();
  }, []);

  const fetchStats = async () => {
    try {
      const data = await adminService.getDashboardStats();
      setStats(data);
    } catch (err) {
      setError('خطا در بارگذاری آمار');
    } finally {
      setLoading(false);
    }
  };

  if (loading) {
    return (
      <div className="flex justify-center items-center h-screen">
        <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-primary"></div>
      </div>
    );
  }

  if (error) {
    return (
      <div className="p-6">
        <div className="bg-red-100 border border-red-400 text-red-700 px-4 py-3 rounded">
          {error}
        </div>
      </div>
    );
  }

  return (
    <div className="p-6">
      <h1 className="text-3xl font-bold text-gray-800 mb-6">داشبورد</h1>

      {/* Stats Cards */}
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6 mb-8">
        <StatCard
          title="تعداد کاربران"
          value={stats?.total_users || 0}
          icon={Users}
          color="primary"
        />
        <StatCard
          title="تعداد رانندگان"
          value={stats?.total_drivers || 0}
          icon={Car}
          color="secondary"
        />
        <StatCard
          title="تعداد سفرها"
          value={stats?.total_transacts || 0}
          icon={MapPin}
          color="warning"
        />
        <StatCard
          title="سفرهای فعال"
          value={stats?.active_transacts || 0}
          icon={MapPin}
          color="danger"
        />
      </div>

      {/* Revenue Cards */}
      <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
        <Card title="درآمد کل">
          <div className="flex items-center justify-between">
            <div>
              <p className="text-4xl font-bold text-primary">
                {(stats?.total_revenue || 0).toLocaleString('fa-IR')}
              </p>
              <p className="text-gray-600 mt-2">تومان</p>
            </div>
            <DollarSign size={48} className="text-primary" />
          </div>
        </Card>

        <Card title="درآمد امروز">
          <div className="flex items-center justify-between">
            <div>
              <p className="text-4xl font-bold text-secondary">
                {(stats?.today_revenue || 0).toLocaleString('fa-IR')}
              </p>
              <p className="text-gray-600 mt-2">تومان</p>
            </div>
            <DollarSign size={48} className="text-secondary" />
          </div>
        </Card>
      </div>
    </div>
  );
};

export default Dashboard;

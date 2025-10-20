import React, { useEffect, useState } from 'react';
import Card from '../components/Card';
import Table from '../components/Table';
import Button from '../components/Button';
import { adminService } from '../services/adminService';

const Drivers = () => {
  const [drivers, setDrivers] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');

  useEffect(() => {
    fetchDrivers();
  }, []);

  const fetchDrivers = async () => {
    try {
      const data = await adminService.getDrivers();
      setDrivers(data.drivers);
    } catch (err) {
      setError('خطا در بارگذاری رانندگان');
    } finally {
      setLoading(false);
    }
  };

  const handleConfirm = async (driverId, currentStatus) => {
    try {
      await adminService.confirmDriver(driverId, !currentStatus);
      fetchDrivers();
    } catch (err) {
      alert('خطا در تغییر وضعیت');
    }
  };

  const columns = [
    {
      label: 'شماره موبایل',
      key: 'username',
    },
    {
      label: 'نام',
      key: 'full_name',
      render: (row) => row.full_name || '-',
    },
    {
      label: 'کد ملی',
      key: 'national_code',
      render: (row) => row.national_code || '-',
    },
    {
      label: 'خودرو',
      key: 'car_name',
      render: (row) => row.car_name || '-',
    },
    {
      label: 'پلاک',
      key: 'car_code',
      render: (row) => row.car_code || '-',
    },
    {
      label: 'وضعیت تأیید',
      key: 'is_confirm',
      render: (row) => (
        <span
          className={`px-3 py-1 rounded-full text-xs font-semibold ${
            row.is_confirm
              ? 'bg-green-100 text-green-800'
              : 'bg-yellow-100 text-yellow-800'
          }`}
        >
          {row.is_confirm ? 'تأیید شده' : 'در انتظار'}
        </span>
      ),
    },
    {
      label: 'وضعیت',
      key: 'is_online',
      render: (row) => (
        <span
          className={`px-3 py-1 rounded-full text-xs font-semibold ${
            row.is_online
              ? 'bg-green-100 text-green-800'
              : 'bg-gray-100 text-gray-800'
          }`}
        >
          {row.is_online ? 'آنلاین' : 'آفلاین'}
        </span>
      ),
    },
    {
      label: 'عملیات',
      key: 'actions',
      render: (row) => (
        <Button
          size="sm"
          variant={row.is_confirm ? 'danger' : 'primary'}
          onClick={() => handleConfirm(row.user_id, row.is_confirm)}
        >
          {row.is_confirm ? 'لغو تأیید' : 'تأیید'}
        </Button>
      ),
    },
  ];

  return (
    <div className="p-6">
      <div className="flex justify-between items-center mb-6">
        <h1 className="text-3xl font-bold text-gray-800">مدیریت رانندگان</h1>
      </div>

      {error && (
        <div className="bg-red-100 border border-red-400 text-red-700 px-4 py-3 rounded mb-4">
          {error}
        </div>
      )}

      <Card>
        <Table columns={columns} data={drivers} loading={loading} />
      </Card>
    </div>
  );
};

export default Drivers;

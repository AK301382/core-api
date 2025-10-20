import React, { useEffect, useState } from 'react';
import Card from '../components/Card';
import Table from '../components/Table';
import Button from '../components/Button';
import { adminService } from '../services/adminService';

const Users = () => {
  const [users, setUsers] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');

  useEffect(() => {
    fetchUsers();
  }, []);

  const fetchUsers = async () => {
    try {
      const data = await adminService.getUsers();
      setUsers(data.users);
    } catch (err) {
      setError('خطا در بارگذاری کاربران');
    } finally {
      setLoading(false);
    }
  };

  const handleToggleStatus = async (userId, currentStatus) => {
    try {
      await adminService.updateUserStatus(userId, !currentStatus);
      fetchUsers();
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
      label: 'نقش',
      key: 'role',
    },
    {
      label: 'کیف پول',
      key: 'wallet',
      render: (row) => row.wallet.toLocaleString('fa-IR') + ' تومان',
    },
    {
      label: 'وضعیت',
      key: 'is_active',
      render: (row) => (
        <span
          className={`px-3 py-1 rounded-full text-xs font-semibold ${
            row.is_active
              ? 'bg-green-100 text-green-800'
              : 'bg-red-100 text-red-800'
          }`}
        >
          {row.is_active ? 'فعال' : 'غیرفعال'}
        </span>
      ),
    },
    {
      label: 'عملیات',
      key: 'actions',
      render: (row) => (
        <Button
          size="sm"
          variant={row.is_active ? 'danger' : 'primary'}
          onClick={() => handleToggleStatus(row.id, row.is_active)}
        >
          {row.is_active ? 'غیرفعال' : 'فعال'}
        </Button>
      ),
    },
  ];

  return (
    <div className="p-6">
      <div className="flex justify-between items-center mb-6">
        <h1 className="text-3xl font-bold text-gray-800">مدیریت کاربران</h1>
      </div>

      {error && (
        <div className="bg-red-100 border border-red-400 text-red-700 px-4 py-3 rounded mb-4">
          {error}
        </div>
      )}

      <Card>
        <Table columns={columns} data={users} loading={loading} />
      </Card>
    </div>
  );
};

export default Users;

import React, { useEffect, useState } from 'react';
import Card from '../components/Card';
import Table from '../components/Table';
import { adminService } from '../services/adminService';

const Transacts = () => {
  const [transacts, setTransacts] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');
  const [statusFilter, setStatusFilter] = useState(null);

  useEffect(() => {
    fetchTransacts();
  }, [statusFilter]);

  const fetchTransacts = async () => {
    setLoading(true);
    try {
      const data = await adminService.getTransacts(0, 50, statusFilter);
      setTransacts(data.transacts);
    } catch (err) {
      setError('خطا در بارگذاری سفرها');
    } finally {
      setLoading(false);
    }
  };

  const getStatusLabel = (status) => {
    const statuses = {
      0: { label: 'در انتظار', color: 'bg-yellow-100 text-yellow-800' },
      1: { label: 'در حال انجام', color: 'bg-blue-100 text-blue-800' },
      2: { label: 'تکمیل شده', color: 'bg-green-100 text-green-800' },
      3: { label: 'لغو شده', color: 'bg-red-100 text-red-800' },
    };
    return statuses[status] || { label: 'نامشخص', color: 'bg-gray-100 text-gray-800' };
  };

  const columns = [
    {
      label: 'تاریخ',
      key: 'date',
    },
    {
      label: 'مسافر',
      key: 'passenger',
    },
    {
      label: 'راننده',
      key: 'driver',
      render: (row) => row.driver || '-',
    },
    {
      label: 'مبدأ',
      key: 'start_address',
      render: (row) => (
        <div className="max-w-xs truncate" title={row.start_address}>
          {row.start_address}
        </div>
      ),
    },
    {
      label: 'مقصد',
      key: 'end_address',
      render: (row) => (
        <div className="max-w-xs truncate" title={row.end_address}>
          {row.end_address}
        </div>
      ),
    },
    {
      label: 'مبلغ',
      key: 'total',
      render: (row) => row.total.toLocaleString('fa-IR') + ' تومان',
    },
    {
      label: 'وضعیت',
      key: 'status',
      render: (row) => {
        const status = getStatusLabel(row.status);
        return (
          <span className={`px-3 py-1 rounded-full text-xs font-semibold ${status.color}`}>
            {status.label}
          </span>
        );
      },
    },
    {
      label: 'امتیاز',
      key: 'rate',
      render: (row) => row.rate > 0 ? `${row.rate} ⭐` : '-',
    },
  ];

  return (
    <div className="p-6">
      <div className="flex justify-between items-center mb-6">
        <h1 className="text-3xl font-bold text-gray-800">مدیریت سفرها</h1>
      </div>

      {/* Filters */}
      <div className="mb-4 flex gap-2">
        <button
          onClick={() => setStatusFilter(null)}
          className={`px-4 py-2 rounded-lg ${statusFilter === null ? 'bg-primary text-white' : 'bg-gray-200'}`}
        >
          همه
        </button>
        <button
          onClick={() => setStatusFilter(0)}
          className={`px-4 py-2 rounded-lg ${statusFilter === 0 ? 'bg-primary text-white' : 'bg-gray-200'}`}
        >
          در انتظار
        </button>
        <button
          onClick={() => setStatusFilter(1)}
          className={`px-4 py-2 rounded-lg ${statusFilter === 1 ? 'bg-primary text-white' : 'bg-gray-200'}`}
        >
          در حال انجام
        </button>
        <button
          onClick={() => setStatusFilter(2)}
          className={`px-4 py-2 rounded-lg ${statusFilter === 2 ? 'bg-primary text-white' : 'bg-gray-200'}`}
        >
          تکمیل شده
        </button>
      </div>

      {error && (
        <div className="bg-red-100 border border-red-400 text-red-700 px-4 py-3 rounded mb-4">
          {error}
        </div>
      )}

      <Card>
        <Table columns={columns} data={transacts} loading={loading} />
      </Card>
    </div>
  );
};

export default Transacts;

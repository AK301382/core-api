import React, { useEffect, useState } from 'react';
import Card from '../components/Card';
import Table from '../components/Table';
import Button from '../components/Button';
import Modal from '../components/Modal';
import { adminService } from '../services/adminService';

const Discounts = () => {
  const [discounts, setDiscounts] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');
  const [showModal, setShowModal] = useState(false);
  const [formData, setFormData] = useState({
    name: '',
    code: '',
    price: 0,
    percent: 0,
    desc: '',
    start: '',
    expire: '',
  });

  useEffect(() => {
    fetchDiscounts();
  }, []);

  const fetchDiscounts = async () => {
    try {
      const data = await adminService.getDiscounts();
      setDiscounts(data.discounts);
    } catch (err) {
      setError('خطا در بارگذاری تخفیفات');
    } finally {
      setLoading(false);
    }
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    try {
      await adminService.createDiscount(formData);
      setShowModal(false);
      setFormData({ name: '', code: '', price: 0, percent: 0, desc: '', start: '', expire: '' });
      fetchDiscounts();
    } catch (err) {
      alert('خطا در ایجاد تخفیف');
    }
  };

  const columns = [
    {
      label: 'عنوان',
      key: 'name',
    },
    {
      label: 'کد',
      key: 'code',
      render: (row) => (
        <span className="bg-primary text-white px-3 py-1 rounded font-mono">{row.code}</span>
      ),
    },
    {
      label: 'مبلغ',
      key: 'price',
      render: (row) => row.price > 0 ? row.price.toLocaleString('fa-IR') + ' تومان' : '-',
    },
    {
      label: 'درصد',
      key: 'percent',
      render: (row) => row.percent > 0 ? row.percent + '%' : '-',
    },
    {
      label: 'تاریخ انقضا',
      key: 'expire',
      render: (row) => row.expire || '-',
    },
  ];

  return (
    <div className="p-6">
      <div className="flex justify-between items-center mb-6">
        <h1 className="text-3xl font-bold text-gray-800">مدیریت تخفیفات</h1>
        <Button onClick={() => setShowModal(true)}>افزودن تخفیف</Button>
      </div>

      {error && (
        <div className="bg-red-100 border border-red-400 text-red-700 px-4 py-3 rounded mb-4">
          {error}
        </div>
      )}

      <Card>
        <Table columns={columns} data={discounts} loading={loading} />
      </Card>

      <Modal isOpen={showModal} onClose={() => setShowModal(false)} title="افزودن تخفیف جدید">
        <form onSubmit={handleSubmit}>
          <div className="space-y-4">
            <div>
              <label className="block text-sm font-medium text-gray-700 mb-1">عنوان</label>
              <input
                type="text"
                value={formData.name}
                onChange={(e) => setFormData({ ...formData, name: e.target.value })}
                className="w-full px-3 py-2 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-primary"
                required
              />
            </div>
            <div>
              <label className="block text-sm font-medium text-gray-700 mb-1">کد تخفیف</label>
              <input
                type="text"
                value={formData.code}
                onChange={(e) => setFormData({ ...formData, code: e.target.value.toUpperCase() })}
                className="w-full px-3 py-2 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-primary font-mono"
                required
                maxLength={10}
              />
            </div>
            <div className="grid grid-cols-2 gap-4">
              <div>
                <label className="block text-sm font-medium text-gray-700 mb-1">مبلغ (تومان)</label>
                <input
                  type="number"
                  value={formData.price}
                  onChange={(e) => setFormData({ ...formData, price: parseInt(e.target.value) || 0 })}
                  className="w-full px-3 py-2 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-primary"
                />
              </div>
              <div>
                <label className="block text-sm font-medium text-gray-700 mb-1">درصد</label>
                <input
                  type="number"
                  value={formData.percent}
                  onChange={(e) => setFormData({ ...formData, percent: parseInt(e.target.value) || 0 })}
                  className="w-full px-3 py-2 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-primary"
                  max={100}
                />
              </div>
            </div>
            <div>
              <label className="block text-sm font-medium text-gray-700 mb-1">توضیحات</label>
              <textarea
                value={formData.desc}
                onChange={(e) => setFormData({ ...formData, desc: e.target.value })}
                className="w-full px-3 py-2 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-primary"
                rows={3}
              />
            </div>
            <div className="flex gap-2">
              <Button type="submit" variant="primary" className="flex-1">ایجاد</Button>
              <Button type="button" variant="outline" onClick={() => setShowModal(false)} className="flex-1">
                انصراف
              </Button>
            </div>
          </div>
        </form>
      </Modal>
    </div>
  );
};

export default Discounts;

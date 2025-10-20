import React, { useEffect, useState } from 'react';
import Card from '../components/Card';
import Table from '../components/Table';
import Button from '../components/Button';
import Modal from '../components/Modal';
import { adminService } from '../services/adminService';

const PriceTypes = () => {
  const [priceTypes, setPriceTypes] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');
  const [showModal, setShowModal] = useState(false);
  const [formData, setFormData] = useState({
    name: '',
    start: 0,
    end: 0,
    price: 0,
  });

  useEffect(() => {
    fetchPriceTypes();
  }, []);

  const fetchPriceTypes = async () => {
    try {
      const data = await adminService.getPriceTypes();
      setPriceTypes(data.price_types);
    } catch (err) {
      setError('خطا در بارگذاری تعرفه‌ها');
    } finally {
      setLoading(false);
    }
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    try {
      await adminService.createPriceType(formData);
      setShowModal(false);
      setFormData({ name: '', start: 0, end: 0, price: 0 });
      fetchPriceTypes();
    } catch (err) {
      alert('خطا در ایجاد تعرفه');
    }
  };

  const columns = [
    {
      label: 'عنوان',
      key: 'name',
    },
    {
      label: 'از مسافت (متر)',
      key: 'start',
      render: (row) => row.start.toLocaleString('fa-IR'),
    },
    {
      label: 'تا مسافت (متر)',
      key: 'end',
      render: (row) => row.end.toLocaleString('fa-IR'),
    },
    {
      label: 'نرخ (تومان)',
      key: 'price',
      render: (row) => row.price.toLocaleString('fa-IR'),
    },
  ];

  return (
    <div className="p-6">
      <div className="flex justify-between items-center mb-6">
        <h1 className="text-3xl font-bold text-gray-800">مدیریت تعرفه‌ها</h1>
        <Button onClick={() => setShowModal(true)}>افزودن تعرفه</Button>
      </div>

      {error && (
        <div className="bg-red-100 border border-red-400 text-red-700 px-4 py-3 rounded mb-4">
          {error}
        </div>
      )}

      <Card>
        <Table columns={columns} data={priceTypes} loading={loading} />
      </Card>

      <Modal isOpen={showModal} onClose={() => setShowModal(false)} title="افزودن تعرفه جدید">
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
              <label className="block text-sm font-medium text-gray-700 mb-1">از مسافت (متر)</label>
              <input
                type="number"
                value={formData.start}
                onChange={(e) => setFormData({ ...formData, start: parseInt(e.target.value) })}
                className="w-full px-3 py-2 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-primary"
                required
              />
            </div>
            <div>
              <label className="block text-sm font-medium text-gray-700 mb-1">تا مسافت (متر)</label>
              <input
                type="number"
                value={formData.end}
                onChange={(e) => setFormData({ ...formData, end: parseInt(e.target.value) })}
                className="w-full px-3 py-2 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-primary"
                required
              />
            </div>
            <div>
              <label className="block text-sm font-medium text-gray-700 mb-1">نرخ (تومان)</label>
              <input
                type="number"
                value={formData.price}
                onChange={(e) => setFormData({ ...formData, price: parseInt(e.target.value) })}
                className="w-full px-3 py-2 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-primary"
                required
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

export default PriceTypes;

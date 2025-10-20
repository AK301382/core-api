import React, { useState } from 'react';
import { useNavigate } from 'react-router-dom';
import { authService } from '../services/adminService';
import Button from '../components/Button';

const Login = () => {
  const [step, setStep] = useState(1); // 1: phone, 2: code
  const [username, setUsername] = useState('');
  const [code, setCode] = useState('');
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');
  const navigate = useNavigate();

  const handleSendCode = async (e) => {
    e.preventDefault();
    setError('');
    setLoading(true);

    try {
      await authService.register(username);
      setStep(2);
    } catch (err) {
      setError(err.response?.data?.detail || 'خطا در ارسال کد');
    } finally {
      setLoading(false);
    }
  };

  const handleVerifyCode = async (e) => {
    e.preventDefault();
    setError('');
    setLoading(true);

    try {
      const result = await authService.verify(username, code);
      
      // Check if admin role
      if (result.role !== 'admin') {
        setError('دسترسی غیرمجاز. فقط مدیران می‌توانند وارد شوند.');
        authService.logout();
        return;
      }
      
      navigate('/dashboard');
    } catch (err) {
      setError(err.response?.data?.detail || 'کد تأیید اشتباه است');
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="min-h-screen bg-gradient-to-br from-primary to-secondary flex items-center justify-center p-4">
      <div className="bg-white rounded-lg shadow-2xl p-8 w-full max-w-md">
        <div className="text-center mb-8">
          <h1 className="text-3xl font-bold text-gray-800 mb-2">پنل مدیریت اسنپ</h1>
          <p className="text-gray-600">ورود به پنل مدیریت</p>
        </div>

        {error && (
          <div className="bg-red-100 border border-red-400 text-red-700 px-4 py-3 rounded mb-4">
            {error}
          </div>
        )}

        {step === 1 ? (
          <form onSubmit={handleSendCode}>
            <div className="mb-6">
              <label className="block text-gray-700 text-sm font-bold mb-2">
                شماره موبایل
              </label>
              <input
                type="text"
                value={username}
                onChange={(e) => setUsername(e.target.value)}
                placeholder="09123456789"
                className="w-full px-4 py-3 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-primary"
                required
                maxLength={11}
                pattern="09[0-9]{9}"
              />
            </div>

            <Button
              type="submit"
              variant="primary"
              disabled={loading}
              className="w-full"
            >
              {loading ? 'در حال ارسال...' : 'ارسال کد تأیید'}
            </Button>
          </form>
        ) : (
          <form onSubmit={handleVerifyCode}>
            <div className="mb-6">
              <label className="block text-gray-700 text-sm font-bold mb-2">
                کد تأیید
              </label>
              <input
                type="text"
                value={code}
                onChange={(e) => setCode(e.target.value)}
                placeholder="****"
                className="w-full px-4 py-3 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-primary text-center text-2xl tracking-widest"
                required
                maxLength={6}
              />
              <p className="text-gray-600 text-sm mt-2">
                کد برای {username} ارسال شد
              </p>
            </div>

            <Button
              type="submit"
              variant="primary"
              disabled={loading}
              className="w-full mb-3"
            >
              {loading ? 'در حال تأیید...' : 'تأیید و ورود'}
            </Button>

            <Button
              type="button"
              variant="outline"
              onClick={() => setStep(1)}
              className="w-full"
            >
              بازگشت
            </Button>
          </form>
        )}
      </div>
    </div>
  );
};

export default Login;

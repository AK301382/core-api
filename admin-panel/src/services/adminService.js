import api from './api';

export const authService = {
  // Register admin (for initial setup)
  register: async (username) => {
    const response = await api.post('/api/auth/register/passenger', { username });
    return response.data;
  },

  // Verify code and login
  verify: async (username, code) => {
    const response = await api.post('/api/auth/verify', { username, code });
    const { access_token, refresh_token, user_id, role } = response.data;
    
    localStorage.setItem('access_token', access_token);
    localStorage.setItem('refresh_token', refresh_token);
    localStorage.setItem('user_id', user_id);
    localStorage.setItem('role', role);
    
    return response.data;
  },

  // Logout
  logout: () => {
    localStorage.clear();
    window.location.href = '/login';
  },

  // Check if logged in
  isAuthenticated: () => {
    return !!localStorage.getItem('access_token');
  },

  // Get current role
  getRole: () => {
    return localStorage.getItem('role');
  },
};

export const adminService = {
  // Dashboard stats
  getDashboardStats: async () => {
    const response = await api.get('/api/admin/dashboard/stats');
    return response.data;
  },

  // Users
  getUsers: async (skip = 0, limit = 50) => {
    const response = await api.get(`/api/admin/users/list?skip=${skip}&limit=${limit}`);
    return response.data;
  },

  updateUserStatus: async (userId, isActive) => {
    const response = await api.post('/api/admin/users/update-status', {
      user_id: userId,
      is_active: isActive,
    });
    return response.data;
  },

  // Drivers
  getDrivers: async (skip = 0, limit = 50) => {
    const response = await api.get(`/api/admin/drivers/list?skip=${skip}&limit=${limit}`);
    return response.data;
  },

  confirmDriver: async (driverId, isConfirm) => {
    const response = await api.post('/api/admin/drivers/confirm', {
      driver_id: driverId,
      is_confirm: isConfirm,
    });
    return response.data;
  },

  // Transacts
  getTransacts: async (skip = 0, limit = 50, statusFilter = null) => {
    let url = `/api/admin/transacts/list?skip=${skip}&limit=${limit}`;
    if (statusFilter !== null) {
      url += `&status_filter=${statusFilter}`;
    }
    const response = await api.get(url);
    return response.data;
  },

  // Price Types
  getPriceTypes: async () => {
    const response = await api.get('/api/admin/price-types/list');
    return response.data;
  },

  createPriceType: async (data) => {
    const response = await api.post('/api/admin/price-types/create', data);
    return response.data;
  },

  // Discounts
  getDiscounts: async () => {
    const response = await api.get('/api/admin/discounts/list');
    return response.data;
  },

  createDiscount: async (data) => {
    const response = await api.post('/api/admin/discounts/create', data);
    return response.data;
  },
};

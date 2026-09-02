import axios from 'axios';

const api = axios.create({
  baseURL: '/api',
  headers: {
    'Content-Type': 'application/json',
  },
});

// Attach JWT access token to request headers
api.interceptors.request.use((config) => {
  const token = localStorage.getItem('access_token');
  if (token) {
    config.headers.Authorization = `Bearer ${token}`;
  }
  return config;
}, (error) => Promise.reject(error));

// Global response interceptor for token expiration handling
api.interceptors.response.use(
  (response) => response,
  async (error) => {
    const originalRequest = error.config;
    if (error.response?.status === 401 && !originalRequest._retry && localStorage.getItem('refresh_token')) {
      originalRequest._retry = true;
      try {
        const refreshToken = localStorage.getItem('refresh_token');
        const res = await axios.post('/api/auth/refresh', {}, {
          headers: { Authorization: `Bearer ${refreshToken}` }
        });
        const newAccessToken = res.data.access_token;
        localStorage.setItem('access_token', newAccessToken);
        originalRequest.headers.Authorization = `Bearer ${newAccessToken}`;
        return api(originalRequest);
      } catch (refreshErr) {
        localStorage.removeItem('access_token');
        localStorage.removeItem('refresh_token');
        localStorage.removeItem('user');
        window.location.href = '/login';
        return Promise.reject(refreshErr);
      }
    }
    return Promise.reject(error);
  }
);

// ── Auth APIs ─────────────────────────────────────────────────────────────
export const authApi = {
  login: async (email, password) => {
    const response = await api.post('/auth/login', { email, password });
    if (response.data.access_token) {
      localStorage.setItem('access_token', response.data.access_token);
      localStorage.setItem('refresh_token', response.data.refresh_token);
      localStorage.setItem('user', JSON.stringify(response.data.user));
    }
    return response.data;
  },
  register: async (userData) => {
    const response = await api.post('/auth/register', userData);
    return response.data;
  },
  getMe: async () => {
    const response = await api.get('/auth/me');
    return response.data;
  },
  logout: async () => {
    try {
      await api.post('/auth/logout');
    } finally {
      localStorage.removeItem('access_token');
      localStorage.removeItem('refresh_token');
      localStorage.removeItem('user');
    }
  }
};

// ── Course APIs ────────────────────────────────────────────────────────────
export const coursesApi = {
  listCourses: async (params = {}) => {
    const response = await api.get('/courses', { params });
    return response.data;
  },
  getCourse: async (id) => {
    const response = await api.get(`/courses/${id}`);
    return response.data;
  },
  createCourse: async (courseData) => {
    const response = await api.post('/courses', courseData);
    return response.data;
  },
  updateCourse: async (id, courseData) => {
    const response = await api.put(`/courses/${id}`, courseData);
    return response.data;
  },
  publishCourse: async (id, isPublished) => {
    const response = await api.patch(`/courses/${id}/publish`, { is_published: isPublished });
    return response.data;
  },
  deleteCourse: async (id) => {
    const response = await api.delete(`/courses/${id}`);
    return response.data;
  },
  enroll: async (courseId) => {
    const response = await api.post(`/courses/${courseId}/enroll`);
    return response.data;
  },
  unenroll: async (courseId) => {
    const response = await api.post(`/courses/${courseId}/unenroll`);
    return response.data;
  },
  getMyCourses: async (params = {}) => {
    const response = await api.get('/courses/my-courses', { params });
    return response.data;
  }
};

// ── Assignment APIs ────────────────────────────────────────────────────────
export const assignmentsApi = {
  createAssignment: async (assignmentData) => {
    const response = await api.post('/assignments', assignmentData);
    return response.data;
  },
  getCourseAssignments: async (courseId) => {
    const response = await api.get(`/assignments/course/${courseId}`);
    return response.data;
  },
  getMyAssignments: async () => {
    const response = await api.get('/assignments/my-assignments');
    return response.data;
  },
  submitAssignment: async (assignmentId, data) => {
    const response = await api.post(`/assignments/${assignmentId}/submit`, data);
    return response.data;
  },
  gradeSubmission: async (submissionId, data) => {
    const response = await api.post(`/assignments/${submissionId}/grade`, data);
    return response.data;
  },
  getPendingReview: async () => {
    const response = await api.get('/assignments/pending-review');
    return response.data;
  },
  updateAssignment: async (id, data) => {
    const response = await api.put(`/assignments/${id}`, data);
    return response.data;
  },
  deleteAssignment: async (id) => {
    const response = await api.delete(`/assignments/${id}`);
    return response.data;
  }
};

// ── Certificate APIs ───────────────────────────────────────────────────────
export const certificatesApi = {
  upsertTemplate: async (courseId, filePath) => {
    const response = await api.post(`/certificates/template/${courseId}`, { file_path: filePath });
    return response.data;
  },
  getTemplate: async (courseId) => {
    const response = await api.get(`/certificates/template/${courseId}`);
    return response.data;
  },
  deleteTemplate: async (courseId) => {
    const response = await api.delete(`/certificates/template/${courseId}`);
    return response.data;
  },
  getMyCertificates: async () => {
    const response = await api.get('/certificates/my-certificates');
    return response.data;
  },
  issueCertificate: async (data) => {
    const response = await api.post('/certificates/issue', data);
    return response.data;
  },
  verifyCertificate: async (certId) => {
    const response = await api.get(`/certificates/verify/${certId}`);
    return response.data;
  }
};

// ── Admin APIs ─────────────────────────────────────────────────────────────
export const adminApi = {
  getUsers: async (params = {}) => {
    const response = await api.get('/admin/users', { params });
    return response.data;
  },
  getUser: async (id) => {
    const response = await api.get(`/admin/users/${id}`);
    return response.data;
  },
  updateUser: async (id, data) => {
    const response = await api.put(`/admin/users/${id}`, data);
    return response.data;
  }
};

// ── Monitoring & SOC APIs ─────────────────────────────────────────────────
export const monitoringApi = {
  getLogs: async (params = {}) => {
    const response = await api.get('/monitoring/logs', { params });
    return response.data;
  },
  getUserLogs: async (userId, params = {}) => {
    const response = await api.get(`/monitoring/logs/user/${userId}`, { params });
    return response.data;
  },
  getLoginHistory: async (params = {}) => {
    const response = await api.get('/monitoring/login-history', { params });
    return response.data;
  },
  getStats: async () => {
    const response = await api.get('/monitoring/stats');
    return response.data;
  }
};

// ── Custom DQL Dashboards & OpenSearch APIs ──────────────────────────────
export const dashboardsApi = {
  getDashboards: async () => {
    const response = await api.get('/dashboards');
    return response.data;
  },
  getDashboard: async (id) => {
    const response = await api.get(`/dashboards/${id}`);
    return response.data;
  },
  createDashboard: async (data) => {
    const response = await api.post('/dashboards', data);
    return response.data;
  },
  updateDashboard: async (id, data) => {
    const response = await api.put(`/dashboards/${id}`, data);
    return response.data;
  },
  toggleVisibility: async (id, isVisible) => {
    const response = await api.patch(`/dashboards/${id}/toggle-visibility`, { is_visible: isVisible });
    return response.data;
  },
  deleteDashboard: async (id) => {
    const response = await api.delete(`/dashboards/${id}`);
    return response.data;
  },
  executeDqlQuery: async (dql_query, target_field = 'source.ip', index_pattern = 'arkime-sessions-*', time_range = '24h') => {
    const response = await api.post('/dashboards/query', { dql_query, target_field, index_pattern, time_range });
    return response.data;
  },
  validateDqlQuery: async (dql_query) => {
    const response = await api.post('/dashboards/query/validate', { dql_query });
    return response.data;
  },
  explainDqlQuery: async (dql_query) => {
    const response = await api.post('/dashboards/query/explain', { dql_query });
    return response.data;
  },
  saveDqlAsDashboard: async (data) => {
    const response = await api.post('/dashboards/query/save', data);
    return response.data;
  },
  getOpenSearchIndices: async () => {
    const response = await api.get('/dashboards/indices');
    return response.data;
  }
};

export default api;

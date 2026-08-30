import { createContext, useContext, useState, useEffect } from 'react';
import { authApi } from '../services/api';

const AuthContext = createContext();

export const useAuth = () => useContext(AuthContext);

export const AuthProvider = ({ children }) => {
  const [user, setUser] = useState(null);
  const [loading, setLoading] = useState(true);

  // Initialize user session from localStorage or /auth/me
  useEffect(() => {
    const initAuth = async () => {
      const storedUser = localStorage.getItem('user');
      const token = localStorage.getItem('access_token');
      
      if (token && storedUser) {
        setUser(JSON.parse(storedUser));
        try {
          // Sync with server if token exists
          const res = await authApi.getMe();
          if (res.user) {
            setUser(res.user);
            localStorage.setItem('user', JSON.stringify(res.user));
          }
        } catch (err) {
          console.warn('Failed to verify token with backend, using cached session');
        }
      }
      setLoading(false);
    };

    initAuth();
  }, []);

  const login = async (email, password) => {
    try {
      const res = await authApi.login(email, password);
      setUser(res.user);
      return res;
    } catch (error) {
      // Fallback for mock environment if backend is unreachable
      if (!error.response) {
        console.warn('Backend offline, using local mock auth fallback');
        let role = 'user';
        let level = 10;
        
        if (email.includes('admin')) {
          role = 'admin';
          level = 50;
        } else if (email.includes('teacher')) {
          role = 'teacher';
          level = 40;
        } else if (email.includes('analyst')) {
          role = 'analyst';
          level = 25;
        }
        
        const mockUser = {
          id: 'mock-uuid-1234',
          email,
          full_name: email.split('@')[0],
          role,
          role_level: level,
          is_active: true
        };
        
        localStorage.setItem('user', JSON.stringify(mockUser));
        setUser(mockUser);
        return { user: mockUser };
      }
      throw error;
    }
  };

  const logout = async () => {
    try {
      await authApi.logout();
    } catch (err) {
      console.warn('Logout API failed, clearing local session');
    } finally {
      localStorage.removeItem('access_token');
      localStorage.removeItem('refresh_token');
      localStorage.removeItem('user');
      setUser(null);
    }
  };

  const value = {
    user,
    login,
    logout,
    loading
  };

  return (
    <AuthContext.Provider value={value}>
      {!loading && children}
    </AuthContext.Provider>
  );
};

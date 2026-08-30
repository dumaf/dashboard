import React, { useState, useEffect } from 'react';
import { Search, Plus, UserX, UserCheck, Shield, Edit2 } from 'lucide-react';
import toast from 'react-hot-toast';
import { adminApi } from '../../services/api';

const MOCK_USERS = [
  { id: '1', full_name: 'Admin User', email: 'admin@example.com', role: 'superadmin', role_level: 100, last_login: '2 mins ago', is_active: true },
  { id: '2', full_name: 'Teacher One', email: 'teacher@example.com', role: 'teacher', role_level: 40, last_login: '1 hour ago', is_active: true },
  { id: '3', full_name: 'SOC Analyst', email: 'analyst@example.com', role: 'analyst', role_level: 25, last_login: '4 hours ago', is_active: true },
  { id: '4', full_name: 'John Student', email: 'user@example.com', role: 'user', role_level: 10, last_login: '1 day ago', is_active: true },
  { id: '5', full_name: 'Suspended User', email: 'banned@example.com', role: 'user', role_level: 10, last_login: '1 month ago', is_active: false }
];

const Users = () => {
  const [searchTerm, setSearchTerm] = useState('');
  const [usersList, setUsersList] = useState(MOCK_USERS);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetchUsers();
  }, []);

  const fetchUsers = async () => {
    try {
      const res = await adminApi.getUsers();
      if (res.users && res.users.length > 0) {
        setUsersList(res.users);
      }
    } catch (err) {
      console.warn('Admin API unreachable or non-admin user, using fallback users');
    } finally {
      setLoading(false);
    }
  };

  const handleToggleStatus = async (user) => {
    const newStatus = !user.is_active;
    try {
      await adminApi.updateUser(user.id, { is_active: newStatus });
      toast.success(`User ${newStatus ? 'activated' : 'suspended'}`);
      fetchUsers();
    } catch (err) {
      // Fallback update
      setUsersList(usersList.map(u => u.id === user.id ? { ...u, is_active: newStatus } : u));
      toast.success(`User ${newStatus ? 'activated' : 'suspended'} (Local mode)`);
    }
  };

  return (
    <div className="space-y-6 animate-in fade-in duration-500 max-w-6xl mx-auto">
      <div className="flex flex-col md:flex-row justify-between items-start md:items-center gap-4">
        <div>
          <h1 className="text-3xl font-bold tracking-tight">User Management</h1>
          <p className="text-gray-400 mt-1">Manage platform access and role-based permissions.</p>
        </div>
        <button className="btn btn-primary flex items-center">
          <Plus size={18} className="mr-2" /> Add User
        </button>
      </div>

      <div className="card p-0 border-[var(--border-color)] overflow-hidden">
        <div className="p-4 bg-[#1a1a24] border-b border-[#2a2a3a] flex flex-col sm:flex-row justify-between items-center gap-4">
          <div className="relative w-full sm:w-96">
            <Search className="absolute left-3 top-1/2 -translate-y-1/2 text-gray-500" size={16} />
            <input 
              type="text" 
              placeholder="Search by name, email, or role..." 
              className="input-field pl-9 py-2 text-sm"
              value={searchTerm}
              onChange={(e) => setSearchTerm(e.target.value)}
            />
          </div>
          <div className="flex gap-2 w-full sm:w-auto">
            <select className="input-field py-2 text-sm bg-[#13131a] w-full sm:w-auto">
              <option>All Roles</option>
              <option>Superadmin</option>
              <option>Admin</option>
              <option>Teacher</option>
              <option>Analyst</option>
              <option>User</option>
            </select>
            <select className="input-field py-2 text-sm bg-[#13131a] w-full sm:w-auto">
              <option>All Statuses</option>
              <option>Active</option>
              <option>Suspended</option>
            </select>
          </div>
        </div>

        <div className="overflow-x-auto">
          <table className="w-full text-left border-collapse">
            <thead>
              <tr className="bg-[#13131a] border-b border-[#2a2a3a]">
                <th className="p-4 text-xs font-semibold text-gray-400 uppercase tracking-wider">User</th>
                <th className="p-4 text-xs font-semibold text-gray-400 uppercase tracking-wider">Role & Level</th>
                <th className="p-4 text-xs font-semibold text-gray-400 uppercase tracking-wider">Status</th>
                <th className="p-4 text-xs font-semibold text-gray-400 uppercase tracking-wider">Last Login</th>
                <th className="p-4 text-xs font-semibold text-gray-400 uppercase tracking-wider text-right">Actions</th>
              </tr>
            </thead>
            <tbody className="divide-y divide-[#2a2a3a]">
              {usersList.filter(u => 
                (u.full_name || u.name || '').toLowerCase().includes(searchTerm.toLowerCase()) ||
                u.email.toLowerCase().includes(searchTerm.toLowerCase()) ||
                (u.role || '').toLowerCase().includes(searchTerm.toLowerCase())
              ).map((user) => {
                const isActive = user.is_active !== undefined ? user.is_active : user.status === 'Active';
                const level = user.role_level !== undefined ? user.role_level : user.level;
                const name = user.full_name || user.name;
                const roleName = user.role ? (user.role.charAt(0).toUpperCase() + user.role.slice(1)) : 'User';

                return (
                  <tr key={user.id} className="hover:bg-[#1a1a24] transition-colors">
                    <td className="p-4">
                      <div className="font-bold text-white">{name}</div>
                      <div className="text-xs text-gray-500">{user.email}</div>
                    </td>
                    <td className="p-4">
                      <div className="flex items-center">
                        <Shield size={14} className={`mr-2 ${level >= 50 ? 'text-purple-400' : 'text-gray-500'}`} />
                        <span className="font-medium text-sm">{roleName}</span>
                        <span className="ml-2 text-xs bg-[#1a1a24] border border-[#2a2a3a] px-1 text-gray-400">Lvl {level}</span>
                      </div>
                    </td>
                    <td className="p-4">
                      <span className={`px-2 py-1 text-xs font-bold border ${isActive ? 'bg-green-900/20 text-green-400 border-green-900/50' : 'bg-red-900/20 text-red-400 border-red-900/50'}`}>
                        {isActive ? 'Active' : 'Suspended'}
                      </span>
                    </td>
                    <td className="p-4 text-sm text-gray-400">
                      {user.last_login || user.lastLogin || 'Never'}
                    </td>
                    <td className="p-4 text-right">
                      <div className="flex items-center justify-end space-x-2">
                        <button 
                          onClick={() => handleToggleStatus(user)} 
                          className={`btn p-2 border border-[#2a2a3a] transition-colors ${isActive ? 'hover:bg-red-900/20 text-gray-400 hover:text-red-400 hover:border-red-500/50' : 'hover:bg-green-900/20 text-gray-400 hover:text-green-400 hover:border-green-500/50'}`} 
                          title={isActive ? "Suspend User" : "Activate User"}
                        >
                          {isActive ? <UserX size={16} /> : <UserCheck size={16} />}
                        </button>
                      </div>
                    </td>
                  </tr>
                );
              })}
            </tbody>
          </table>
        </div>
      </div>
    </div>
  );
};

export default Users;

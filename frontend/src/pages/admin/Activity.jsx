import React, { useState, useEffect } from 'react';
import { Search, Filter, Database, LogIn, Edit, Trash2, Clock, AlertTriangle } from 'lucide-react';
import { monitoringApi } from '../../services/api';

const MOCK_LOGS = [
  { id: 1045, user_email: 'admin@example.com', action: 'Modified Password Policy', detail: 'System Settings', ip_address: '192.168.1.10', timestamp: '10 mins ago', type: 'system', days_remaining: 13.5, exodus_expired: false },
  { id: 1044, user_email: 'teacher@example.com', action: 'Created Course', detail: 'Advanced Pentesting (PT303)', ip_address: '10.0.0.45', timestamp: '1 hour ago', type: 'create', days_remaining: 13.4, exodus_expired: false },
  { id: 1043, user_email: 'user@example.com', action: 'Submitted Assignment', detail: 'Memory Dump Analysis', ip_address: '172.16.0.5', timestamp: '2 hours ago', type: 'submit', days_remaining: 13.2, exodus_expired: false },
  { id: 1042, user_email: 'analyst@example.com', action: 'Resolved Incident', detail: 'INC-2026-0811', ip_address: '192.168.1.11', timestamp: '5 hours ago', type: 'update', days_remaining: 12.8, exodus_expired: false },
  { id: 1041, user_email: 'banned@example.com', action: 'Failed Login Attempt', detail: 'Authentication', ip_address: '45.144.225.10', timestamp: '1 day ago', type: 'auth', days_remaining: 12.0, exodus_expired: false },
];

const ExodusTimer = ({ daysRemaining, expired }) => {
  if (expired) {
    return (
      <span className="flex items-center text-xs font-mono text-red-400">
        <AlertTriangle size={12} className="mr-1" />
        EXPIRED
      </span>
    );
  }

  const days = daysRemaining ?? 14;
  const pct = Math.min((days / 14) * 100, 100);

  let barColor = 'bg-green-500';
  let textColor = 'text-green-400';
  if (days <= 3) {
    barColor = 'bg-red-500';
    textColor = 'text-red-400';
  } else if (days <= 7) {
    barColor = 'bg-yellow-500';
    textColor = 'text-yellow-400';
  }

  return (
    <div className="flex items-center gap-2 min-w-[120px]">
      <div className="flex-1 h-1.5 bg-[#1a1a24] border border-[#2a2a3a]">
        <div className={`h-full ${barColor} transition-all duration-500`} style={{ width: `${pct}%` }} />
      </div>
      <span className={`text-xs font-mono whitespace-nowrap ${textColor}`}>
        {days}d
      </span>
    </div>
  );
};

const Activity = () => {
  const [searchTerm, setSearchTerm] = useState('');
  const [logs, setLogs] = useState(MOCK_LOGS);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const fetchLogs = async () => {
      try {
        const res = await monitoringApi.getLogs({ limit: 50 });
        if (res.logs && res.logs.length > 0) {
          setLogs(res.logs);
        }
      } catch (err) {
        console.warn('Monitoring API unreachable, using fallback activity logs');
      } finally {
        setLoading(false);
      }
    };
    fetchLogs();
  }, []);

  const getActionIcon = (actionType) => {
    const act = (actionType || '').toLowerCase();
    if (act.includes('login') || act.includes('auth')) return <LogIn size={16} className="text-red-400" />;
    if (act.includes('create')) return <Edit size={16} className="text-green-400" />;
    if (act.includes('submit')) return <Edit size={16} className="text-cyan-400" />;
    if (act.includes('update')) return <Edit size={16} className="text-yellow-400" />;
    return <Database size={16} className="text-purple-400" />;
  };

  return (
    <div className="space-y-6 animate-in fade-in duration-500 max-w-7xl mx-auto">
      <div className="flex flex-col md:flex-row justify-between items-start md:items-center gap-4">
        <div>
          <h1 className="text-3xl font-bold tracking-tight">System Activity Logs</h1>
          <p className="text-gray-400 mt-1">
            Immutable audit trail of all platform actions. 
            <span className="text-purple-400 font-mono text-xs ml-2">14-day retention policy active</span>
          </p>
        </div>
        <div className="flex items-center space-x-2 w-full md:w-auto">
          <div className="relative flex-1 md:w-64">
            <Search className="absolute left-3 top-1/2 -translate-y-1/2 text-gray-500" size={18} />
            <input 
              type="text" 
              placeholder="Search logs..." 
              className="input-field pl-10" 
              value={searchTerm}
              onChange={(e) => setSearchTerm(e.target.value)}
            />
          </div>
          <button className="btn card hover:bg-[#1a1a24] p-3 border-[var(--border-color)]">
            <Filter size={18} />
          </button>
        </div>
      </div>

      <div className="card p-0 border-[var(--border-color)] overflow-hidden">
        <div className="overflow-x-auto">
          <table className="w-full text-left border-collapse">
            <thead>
              <tr className="bg-[#1a1a24] border-b border-[#2a2a3a]">
                <th className="p-4 text-xs font-semibold text-gray-400 uppercase tracking-wider">Timestamp</th>
                <th className="p-4 text-xs font-semibold text-gray-400 uppercase tracking-wider">User</th>
                <th className="p-4 text-xs font-semibold text-gray-400 uppercase tracking-wider">Action</th>
                <th className="p-4 text-xs font-semibold text-gray-400 uppercase tracking-wider">Detail / Target</th>
                <th className="p-4 text-xs font-semibold text-gray-400 uppercase tracking-wider">
                  <span className="flex items-center"><Clock size={12} className="mr-1.5 text-purple-400" />Exodus Timer</span>
                </th>
                <th className="p-4 text-xs font-semibold text-gray-400 uppercase tracking-wider text-right">IP Address</th>
              </tr>
            </thead>
            <tbody className="divide-y divide-[#2a2a3a]">
              {logs.filter(l => 
                (l.action || '').toLowerCase().includes(searchTerm.toLowerCase()) ||
                (l.user_email || l.user || '').toLowerCase().includes(searchTerm.toLowerCase()) ||
                (l.detail || l.target || '').toLowerCase().includes(searchTerm.toLowerCase())
              ).map((log) => (
                <tr key={log.id} className="hover:bg-[#13131a] transition-colors font-mono text-sm">
                  <td className="p-4 text-gray-400">
                    {log.timestamp || log.time}
                  </td>
                  <td className="p-4">
                    <span className="text-white font-sans font-medium">{log.user_email || log.user || 'System'}</span>
                    {log.role && <span className="ml-2 text-xs text-gray-500 font-sans border border-[#2a2a3a] px-1 bg-[#1a1a24]">{log.role}</span>}
                  </td>
                  <td className="p-4">
                    <div className="flex items-center font-sans font-medium">
                      <span className="w-6 flex justify-center mr-2">{getActionIcon(log.action || log.type)}</span>
                      {log.action}
                    </div>
                  </td>
                  <td className="p-4 text-gray-300">
                    {log.detail || log.target || '-'}
                  </td>
                  <td className="p-4">
                    <ExodusTimer daysRemaining={log.days_remaining} expired={log.exodus_expired} />
                  </td>
                  <td className="p-4 text-right text-gray-500">
                    {log.ip_address || log.ip || '127.0.0.1'}
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
        <div className="p-4 bg-[#13131a] border-t border-[#2a2a3a] flex items-center justify-between text-sm text-gray-500">
          <span>Showing latest 50 records.</span>
          <span className="flex items-center font-mono text-xs">
            <Clock size={12} className="mr-1.5 text-purple-400" />
            Auto-purge: logs expire after 14 days
          </span>
        </div>
      </div>
    </div>
  );
};

export default Activity;

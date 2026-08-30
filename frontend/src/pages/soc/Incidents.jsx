import React, { useState } from 'react';
import { AlertTriangle, Clock, Server, CheckCircle, Search, Filter } from 'lucide-react';

const Incidents = () => {
  const [filter, setFilter] = useState('all');
  
  const incidents = [
    {
      id: 'INC-2026-0814',
      title: 'Multiple Failed SSH Logins',
      severity: 'Medium',
      source: '192.168.1.105',
      target: 'web-prod-01',
      time: '10 mins ago',
      status: 'Open',
      engine: 'Wazuh'
    },
    {
      id: 'INC-2026-0813',
      title: 'Suspicious Powershell Execution',
      severity: 'Critical',
      source: 'DESKTOP-WIN10-HR',
      target: 'Local',
      time: '45 mins ago',
      status: 'Investigating',
      engine: 'Wazuh'
    },
    {
      id: 'INC-2026-0812',
      title: 'Data Exfiltration via DNS',
      severity: 'High',
      source: '10.0.0.52',
      target: 'External (8.8.8.8)',
      time: '2 hours ago',
      status: 'Open',
      engine: 'Malcolm'
    },
    {
      id: 'INC-2026-0811',
      title: 'Port Scan Detected',
      severity: 'Low',
      source: 'Unknown (External)',
      target: 'Firewall-EXT',
      time: '5 hours ago',
      status: 'Resolved',
      engine: 'Malcolm'
    }
  ];

  const getSeverityColor = (severity) => {
    switch (severity) {
      case 'Critical': return 'text-red-400 bg-red-900/20 border-red-500/50';
      case 'High': return 'text-orange-400 bg-orange-900/20 border-orange-500/50';
      case 'Medium': return 'text-yellow-400 bg-yellow-900/20 border-yellow-500/50';
      case 'Low': return 'text-blue-400 bg-blue-900/20 border-blue-500/50';
      default: return 'text-gray-400 bg-gray-900/20 border-gray-500/50';
    }
  };

  return (
    <div className="space-y-6 animate-in fade-in duration-500">
      <div className="flex flex-col md:flex-row justify-between items-start md:items-center gap-4">
        <div>
          <h1 className="text-3xl font-bold tracking-tight">Incident Monitoring</h1>
          <p className="text-gray-400 mt-1">Real-time alerts from Wazuh and Malcolm.</p>
        </div>
        <div className="flex items-center space-x-2 w-full md:w-auto">
          <div className="relative flex-1 md:w-64">
            <Search className="absolute left-3 top-1/2 -translate-y-1/2 text-gray-500" size={18} />
            <input type="text" placeholder="Search incidents..." className="input-field pl-10" />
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
                <th className="p-4 text-xs font-semibold text-gray-400 uppercase tracking-wider">ID & Title</th>
                <th className="p-4 text-xs font-semibold text-gray-400 uppercase tracking-wider">Severity</th>
                <th className="p-4 text-xs font-semibold text-gray-400 uppercase tracking-wider">Source / Target</th>
                <th className="p-4 text-xs font-semibold text-gray-400 uppercase tracking-wider">Engine</th>
                <th className="p-4 text-xs font-semibold text-gray-400 uppercase tracking-wider">Status</th>
                <th className="p-4 text-xs font-semibold text-gray-400 uppercase tracking-wider text-right">Time</th>
              </tr>
            </thead>
            <tbody className="divide-y divide-[#2a2a3a]">
              {incidents.map((incident) => (
                <tr key={incident.id} className="hover:bg-[#13131a] transition-colors cursor-pointer group">
                  <td className="p-4">
                    <div className="font-bold text-white group-hover:text-purple-400 transition-colors">{incident.title}</div>
                    <div className="text-xs text-gray-500 font-mono mt-1">{incident.id}</div>
                  </td>
                  <td className="p-4">
                    <span className={`px-2 py-1 text-xs font-bold border ${getSeverityColor(incident.severity)}`}>
                      {incident.severity}
                    </span>
                  </td>
                  <td className="p-4">
                    <div className="text-sm font-mono text-gray-300">{incident.source}</div>
                    <div className="text-xs font-mono text-gray-500 mt-1 flex items-center">
                      <span className="mx-1">→</span> {incident.target}
                    </div>
                  </td>
                  <td className="p-4">
                    <span className="text-xs px-2 py-1 bg-[#1a1a24] border border-[#2a2a3a] text-gray-300">
                      {incident.engine}
                    </span>
                  </td>
                  <td className="p-4">
                    <div className="flex items-center text-sm">
                      {incident.status === 'Resolved' ? (
                        <CheckCircle size={14} className="text-green-500 mr-2" />
                      ) : incident.status === 'Investigating' ? (
                        <Server size={14} className="text-yellow-500 mr-2" />
                      ) : (
                        <AlertTriangle size={14} className="text-red-500 mr-2" />
                      )}
                      <span className={incident.status === 'Resolved' ? 'text-green-500' : 'text-gray-300'}>{incident.status}</span>
                    </div>
                  </td>
                  <td className="p-4 text-right">
                    <div className="flex items-center justify-end text-sm text-gray-400">
                      <Clock size={14} className="mr-1" /> {incident.time}
                    </div>
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </div>
    </div>
  );
};

export default Incidents;

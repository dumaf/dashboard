import React from 'react';
import { Cpu, CheckCircle, XCircle, Search, Shield } from 'lucide-react';

const Endpoints = () => {
  const agents = [
    { id: '001', name: 'DESKTOP-WIN10-HR', ip: '192.168.1.105', os: 'Windows 10', status: 'Active', version: '4.8.0', alerts: 2 },
    { id: '002', name: 'ubuntu-web-prod', ip: '10.0.0.12', os: 'Ubuntu 22.04', status: 'Active', version: '4.8.0', alerts: 0 },
    { id: '003', name: 'db-server-01', ip: '10.0.0.52', os: 'RHEL 8', status: 'Disconnected', version: '4.7.2', alerts: 0 },
    { id: '004', name: 'macbook-pro-ceo', ip: '192.168.1.20', os: 'macOS 14', status: 'Active', version: '4.8.0', alerts: 0 },
  ];

  return (
    <div className="space-y-6 animate-in fade-in duration-500">
      <div className="flex flex-col md:flex-row justify-between items-start md:items-center gap-4">
        <div>
          <h1 className="text-3xl font-bold tracking-tight">Endpoint EDR</h1>
          <p className="text-gray-400 mt-1">Wazuh agent management and endpoint telemetry.</p>
        </div>
      </div>

      <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
        <div className="card p-4 border-[var(--border-color)]">
          <span className="text-xs uppercase tracking-wider text-gray-500 mb-1 block">Total Agents</span>
          <span className="text-3xl font-bold">142</span>
        </div>
        <div className="card p-4 border-[var(--border-color)] border-l-4 border-l-green-500">
          <span className="text-xs uppercase tracking-wider text-gray-500 mb-1 block">Active</span>
          <span className="text-3xl font-bold text-green-400">138</span>
        </div>
        <div className="card p-4 border-[var(--border-color)] border-l-4 border-l-red-500">
          <span className="text-xs uppercase tracking-wider text-gray-500 mb-1 block">Disconnected</span>
          <span className="text-3xl font-bold text-red-400">4</span>
        </div>
        <div className="card p-4 border-[var(--border-color)] border-l-4 border-l-purple-500">
          <span className="text-xs uppercase tracking-wider text-gray-500 mb-1 block">Outdated</span>
          <span className="text-3xl font-bold text-purple-400">12</span>
        </div>
      </div>

      <div className="card p-0 border-[var(--border-color)] overflow-hidden">
        <div className="p-4 bg-[#1a1a24] border-b border-[#2a2a3a] flex justify-between items-center">
          <h3 className="font-bold text-sm uppercase tracking-wider">Monitored Endpoints</h3>
          <div className="relative w-64">
            <Search className="absolute left-3 top-1/2 -translate-y-1/2 text-gray-500" size={16} />
            <input type="text" placeholder="Search agents..." className="input-field pl-9 py-1.5 text-sm" />
          </div>
        </div>
        <div className="overflow-x-auto">
          <table className="w-full text-left border-collapse">
            <thead>
              <tr className="bg-[#13131a] border-b border-[#2a2a3a]">
                <th className="p-4 text-xs font-semibold text-gray-400 uppercase tracking-wider">Status</th>
                <th className="p-4 text-xs font-semibold text-gray-400 uppercase tracking-wider">Name / IP</th>
                <th className="p-4 text-xs font-semibold text-gray-400 uppercase tracking-wider">OS</th>
                <th className="p-4 text-xs font-semibold text-gray-400 uppercase tracking-wider">Wazuh Version</th>
                <th className="p-4 text-xs font-semibold text-gray-400 uppercase tracking-wider text-center">Alerts</th>
                <th className="p-4 text-xs font-semibold text-gray-400 uppercase tracking-wider text-right">Actions</th>
              </tr>
            </thead>
            <tbody className="divide-y divide-[#2a2a3a]">
              {agents.map((agent) => (
                <tr key={agent.id} className="hover:bg-[#1a1a24] transition-colors">
                  <td className="p-4">
                    {agent.status === 'Active' ? (
                      <span className="flex items-center text-xs text-green-400 bg-green-900/20 px-2 py-1 border border-green-900/50 w-fit">
                        <CheckCircle size={12} className="mr-1" /> Active
                      </span>
                    ) : (
                      <span className="flex items-center text-xs text-red-400 bg-red-900/20 px-2 py-1 border border-red-900/50 w-fit">
                        <XCircle size={12} className="mr-1" /> Disconnected
                      </span>
                    )}
                  </td>
                  <td className="p-4">
                    <div className="font-bold flex items-center"><Cpu size={14} className="mr-2 text-gray-500"/> {agent.name}</div>
                    <div className="text-xs text-gray-500 font-mono mt-1">{agent.ip}</div>
                  </td>
                  <td className="p-4 text-sm text-gray-300">{agent.os}</td>
                  <td className="p-4 text-sm font-mono text-gray-400">v{agent.version}</td>
                  <td className="p-4 text-center">
                    {agent.alerts > 0 ? (
                      <span className="bg-orange-900/50 text-orange-400 px-2 py-1 text-xs font-bold border border-orange-500/50">{agent.alerts}</span>
                    ) : (
                      <span className="text-gray-600">-</span>
                    )}
                  </td>
                  <td className="p-4 text-right">
                    <button className="btn p-2 border border-[#2a2a3a] hover:bg-[#2a2a3a] text-purple-400 hover:text-purple-300 text-xs">
                      View Details
                    </button>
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

export default Endpoints;

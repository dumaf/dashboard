import React from 'react';
import { Server, Activity, ArrowRight, ArrowDown, ArrowUp } from 'lucide-react';
import { AreaChart, Area, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer } from 'recharts';

const Networking = () => {
  const trafficData = [
    { time: '10:00', ingress: 240, egress: 180 },
    { time: '10:05', ingress: 310, egress: 210 },
    { time: '10:10', ingress: 850, egress: 420 }, // Spike
    { time: '10:15', ingress: 280, egress: 190 },
    { time: '10:20', ingress: 220, egress: 170 },
  ];

  const connections = [
    { src: '192.168.1.50', dest: '10.0.0.12', port: 443, proto: 'TCP', bytes: '1.2 MB', state: 'ESTABLISHED' },
    { src: '192.168.1.105', dest: '8.8.8.8', port: 53, proto: 'UDP', bytes: '840 B', state: 'ACTIVE' },
    { src: '10.0.0.52', dest: '185.150.117.200', port: 4444, proto: 'TCP', bytes: '45 KB', state: 'SYN_SENT', alert: true },
  ];

  return (
    <div className="space-y-6 animate-in fade-in duration-500">
      <div>
        <h1 className="text-3xl font-bold tracking-tight">Network Analytics</h1>
        <p className="text-gray-400 mt-1">Deep packet inspection and traffic flow from Malcolm.</p>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
        <div className="card p-6 border-[var(--border-color)]">
          <div className="flex items-center justify-between mb-4">
            <h3 className="text-gray-400 text-sm uppercase tracking-wider">Total Bandwidth</h3>
            <Activity size={20} className="text-purple-400" />
          </div>
          <div className="text-3xl font-bold">4.2 GB/s</div>
          <div className="mt-4 flex gap-4 text-sm">
            <div className="flex items-center text-green-400"><ArrowDown size={14} className="mr-1"/> 3.1 GB/s In</div>
            <div className="flex items-center text-cyan-400"><ArrowUp size={14} className="mr-1"/> 1.1 GB/s Out</div>
          </div>
        </div>
        <div className="card p-6 border-[var(--border-color)]">
          <div className="flex items-center justify-between mb-4">
            <h3 className="text-gray-400 text-sm uppercase tracking-wider">Active Sessions</h3>
            <Server size={20} className="text-cyan-400" />
          </div>
          <div className="text-3xl font-bold">12,450</div>
          <div className="mt-4 text-sm text-gray-500">TCP: 8,200 | UDP: 4,100 | ICMP: 150</div>
        </div>
        <div className="card p-6 border-[var(--border-color)] border-t-4 border-t-red-500">
          <div className="flex items-center justify-between mb-4">
            <h3 className="text-gray-400 text-sm uppercase tracking-wider">Blocked Connections</h3>
            <Activity size={20} className="text-red-400" />
          </div>
          <div className="text-3xl font-bold text-red-400">342</div>
          <div className="mt-4 text-sm text-gray-500">Last 1 hour</div>
        </div>
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
        <div className="card lg:col-span-2 border-[var(--border-color)]">
          <h3 className="font-bold mb-6 uppercase tracking-wider text-sm">Real-time Traffic Flow</h3>
          <div className="h-72">
            <ResponsiveContainer width="100%" height="100%">
              <AreaChart data={trafficData} margin={{ top: 5, right: 0, left: -20, bottom: 0 }}>
                <defs>
                  <linearGradient id="colorIngress" x1="0" y1="0" x2="0" y2="1">
                    <stop offset="5%" stopColor="#4ade80" stopOpacity={0.3}/>
                    <stop offset="95%" stopColor="#4ade80" stopOpacity={0}/>
                  </linearGradient>
                  <linearGradient id="colorEgress" x1="0" y1="0" x2="0" y2="1">
                    <stop offset="5%" stopColor="#22d3ee" stopOpacity={0.3}/>
                    <stop offset="95%" stopColor="#22d3ee" stopOpacity={0}/>
                  </linearGradient>
                </defs>
                <CartesianGrid strokeDasharray="3 3" stroke="#2a2a3a" vertical={false} />
                <XAxis dataKey="time" stroke="#6b7280" tick={{ fill: '#6b7280' }} axisLine={false} tickLine={false} />
                <YAxis stroke="#6b7280" tick={{ fill: '#6b7280' }} axisLine={false} tickLine={false} />
                <Tooltip contentStyle={{ backgroundColor: '#13131a', border: '1px solid #2a2a3a', borderRadius: 0 }} />
                <Area type="monotone" dataKey="ingress" stroke="#4ade80" fillOpacity={1} fill="url(#colorIngress)" />
                <Area type="monotone" dataKey="egress" stroke="#22d3ee" fillOpacity={1} fill="url(#colorEgress)" />
              </AreaChart>
            </ResponsiveContainer>
          </div>
        </div>

        <div className="card border-[var(--border-color)] overflow-hidden flex flex-col">
          <h3 className="font-bold mb-4 uppercase tracking-wider text-sm">Active Connections</h3>
          <div className="overflow-y-auto flex-1 -mx-6 -mb-6">
            <table className="w-full text-left text-sm">
              <thead className="bg-[#1a1a24] text-gray-500 uppercase text-xs sticky top-0">
                <tr>
                  <th className="px-6 py-3 font-semibold">Flow</th>
                  <th className="px-6 py-3 font-semibold text-right">Bytes</th>
                </tr>
              </thead>
              <tbody className="divide-y divide-[#2a2a3a]">
                {connections.map((conn, idx) => (
                  <tr key={idx} className={`hover:bg-[#13131a] ${conn.alert ? 'bg-red-900/10' : ''}`}>
                    <td className="px-6 py-4">
                      <div className="font-mono text-gray-300">{conn.src}</div>
                      <div className="text-gray-500 flex items-center my-1">
                        <ArrowRight size={12} className="mx-1" /> <span className="text-xs bg-[#1a1a24] border border-[#2a2a3a] px-1">{conn.proto}:{conn.port}</span>
                      </div>
                      <div className={`font-mono ${conn.alert ? 'text-red-400 font-bold' : 'text-gray-300'}`}>{conn.dest}</div>
                    </td>
                    <td className="px-6 py-4 text-right text-gray-400">
                      <div>{conn.bytes}</div>
                      <div className="text-xs mt-1">{conn.state}</div>
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </div>
      </div>
    </div>
  );
};

export default Networking;

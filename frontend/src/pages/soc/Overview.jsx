import React from 'react';
import { ShieldAlert, ShieldCheck, Activity, Cpu, AlertTriangle } from 'lucide-react';
import { 
  AreaChart, Area, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer,
  BarChart, Bar
} from 'recharts';

const Overview = () => {
  const activityData = [
    { time: '00:00', events: 1200 },
    { time: '04:00', events: 800 },
    { time: '08:00', events: 3400 },
    { time: '12:00', events: 4200 },
    { time: '16:00', events: 3800 },
    { time: '20:00', events: 2100 },
    { time: '24:00', events: 1500 },
  ];

  const severityData = [
    { level: 'Critical', count: 3, fill: '#ef4444' },
    { level: 'High', count: 12, fill: '#f97316' },
    { level: 'Medium', count: 45, fill: '#eab308' },
    { level: 'Low', count: 128, fill: '#3b82f6' },
  ];

  return (
    <div className="space-y-6 animate-in fade-in duration-500">
      <div className="flex flex-col md:flex-row justify-between items-start md:items-center gap-4">
        <div>
          <h1 className="text-3xl font-bold tracking-tight">SOC Overview</h1>
          <p className="text-gray-400 mt-1">High-level security metrics and system status.</p>
        </div>
        <div className="flex space-x-2">
          <span className="flex items-center text-xs font-bold bg-green-900/20 text-green-400 border border-green-900/50 px-3 py-1.5">
            <div className="w-2 h-2 rounded-full bg-green-500 mr-2 animate-pulse"></div> SYSTEM NORMAL
          </span>
        </div>
      </div>

      <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
        <div className="card p-4 border-l-4 border-l-red-500 flex flex-col">
          <span className="text-xs uppercase tracking-wider text-gray-500 mb-1">Active Critical</span>
          <div className="flex items-end justify-between">
            <span className="text-3xl font-bold text-red-400">3</span>
            <AlertTriangle size={24} className="text-red-500 opacity-50" />
          </div>
        </div>
        <div className="card p-4 border-l-4 border-l-purple-500 flex flex-col">
          <span className="text-xs uppercase tracking-wider text-gray-500 mb-1">Monitored Endpoints</span>
          <div className="flex items-end justify-between">
            <span className="text-3xl font-bold text-purple-400">142</span>
            <Cpu size={24} className="text-purple-500 opacity-50" />
          </div>
        </div>
        <div className="card p-4 border-l-4 border-l-cyan-500 flex flex-col">
          <span className="text-xs uppercase tracking-wider text-gray-500 mb-1">Events (24h)</span>
          <div className="flex items-end justify-between">
            <span className="text-3xl font-bold text-cyan-400">1.2M</span>
            <Activity size={24} className="text-cyan-500 opacity-50" />
          </div>
        </div>
        <div className="card p-4 border-l-4 border-l-green-500 flex flex-col">
          <span className="text-xs uppercase tracking-wider text-gray-500 mb-1">Resolved (24h)</span>
          <div className="flex items-end justify-between">
            <span className="text-3xl font-bold text-green-400">98%</span>
            <ShieldCheck size={24} className="text-green-500 opacity-50" />
          </div>
        </div>
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
        <div className="card lg:col-span-2 border-[var(--border-color)]">
          <h3 className="font-bold mb-6 uppercase tracking-wider text-sm flex items-center">
            <Activity size={16} className="mr-2 text-purple-400" /> Event Activity Trend
          </h3>
          <div className="h-72">
            <ResponsiveContainer width="100%" height="100%">
              <AreaChart data={activityData} margin={{ top: 5, right: 0, left: -20, bottom: 0 }}>
                <defs>
                  <linearGradient id="colorEvents" x1="0" y1="0" x2="0" y2="1">
                    <stop offset="5%" stopColor="#7c3aed" stopOpacity={0.3}/>
                    <stop offset="95%" stopColor="#7c3aed" stopOpacity={0}/>
                  </linearGradient>
                </defs>
                <CartesianGrid strokeDasharray="3 3" stroke="#2a2a3a" vertical={false} />
                <XAxis dataKey="time" stroke="#6b7280" tick={{ fill: '#6b7280', fontSize: 12 }} axisLine={false} tickLine={false} />
                <YAxis stroke="#6b7280" tick={{ fill: '#6b7280', fontSize: 12 }} axisLine={false} tickLine={false} />
                <Tooltip 
                  contentStyle={{ backgroundColor: '#13131a', border: '1px solid #2a2a3a', borderRadius: 0 }}
                  itemStyle={{ color: '#c084fc' }}
                />
                <Area type="monotone" dataKey="events" stroke="#9333ea" strokeWidth={2} fillOpacity={1} fill="url(#colorEvents)" />
              </AreaChart>
            </ResponsiveContainer>
          </div>
        </div>

        <div className="card border-[var(--border-color)] flex flex-col">
          <h3 className="font-bold mb-6 uppercase tracking-wider text-sm flex items-center">
            <ShieldAlert size={16} className="mr-2 text-red-400" /> Incidents by Severity
          </h3>
          <div className="h-72 flex-1">
            <ResponsiveContainer width="100%" height="100%">
              <BarChart data={severityData} layout="vertical" margin={{ top: 5, right: 20, left: 20, bottom: 5 }}>
                <CartesianGrid strokeDasharray="3 3" stroke="#2a2a3a" horizontal={true} vertical={false} />
                <XAxis type="number" hide />
                <YAxis dataKey="level" type="category" stroke="#6b7280" tick={{ fill: '#94a3b8', fontSize: 12 }} axisLine={false} tickLine={false} />
                <Tooltip cursor={{fill: '#1a1a24'}} contentStyle={{ backgroundColor: '#13131a', border: '1px solid #2a2a3a', borderRadius: 0 }} />
                <Bar dataKey="count" radius={[0, 4, 4, 0]} barSize={20}>
                </Bar>
              </BarChart>
            </ResponsiveContainer>
          </div>
        </div>
      </div>
    </div>
  );
};

export default Overview;

import React from 'react';
import { useAuth } from '../../contexts/AuthContext';
import { useNavigate } from 'react-router-dom';
import { 
  ShieldAlert, Activity, AlertTriangle, Clock, 
  Layers, Server, Eye, Cpu, BarChart2, Shield,
  TrendingUp, ArrowRight
} from 'lucide-react';

const Widget = ({ title, value, icon, colorClass, trend }) => (
  <div className="card p-6 flex items-center justify-between group hover:border-purple-500/30 transition-all duration-300">
    <div>
      <p className="text-xs text-gray-500 font-semibold tracking-widest uppercase mb-1.5">{title}</p>
      <h3 className="text-3xl font-bold tracking-tight">{value}</h3>
      {trend && (
        <p className={`text-xs mt-1.5 flex items-center font-mono ${trend.up ? 'text-red-400' : 'text-green-400'}`}>
          <TrendingUp size={12} className={`mr-1 ${!trend.up && 'rotate-180'}`} />
          {trend.label}
        </p>
      )}
    </div>
    <div className={`p-3.5 bg-[var(--bg-color)] border border-[var(--border-color)] ${colorClass}`}>
      {icon}
    </div>
  </div>
);

const ThreatFeedItem = ({ severity, title, source, time }) => {
  const sevColors = {
    critical: 'bg-red-500/20 text-red-400 border-red-500/30',
    high: 'bg-orange-500/20 text-orange-400 border-orange-500/30',
    medium: 'bg-yellow-500/20 text-yellow-400 border-yellow-500/30',
    low: 'bg-blue-500/20 text-blue-400 border-blue-500/30',
  };

  return (
    <div className="flex items-start gap-3 py-3 border-b border-[#2a2a3a] last:border-0 group">
      <span className={`text-[10px] font-bold uppercase px-1.5 py-0.5 border mt-0.5 shrink-0 ${sevColors[severity] || sevColors.low}`}>
        {severity}
      </span>
      <div className="flex-1 min-w-0">
        <p className="text-sm text-white font-medium truncate">{title}</p>
        <p className="text-xs text-gray-500 font-mono mt-0.5">{source} · {time}</p>
      </div>
    </div>
  );
};

const QuickNavCard = ({ icon, title, desc, path, accentColor }) => {
  const navigate = useNavigate();
  return (
    <button 
      onClick={() => navigate(path)}
      className="card p-5 text-left hover:border-purple-500/40 transition-all duration-300 group flex flex-col justify-between"
    >
      <div>
        <div className={`w-10 h-10 flex items-center justify-center border border-[#2a2a3a] mb-3 ${accentColor}`}>
          {icon}
        </div>
        <h3 className="font-bold text-white text-sm">{title}</h3>
        <p className="text-xs text-gray-500 mt-1">{desc}</p>
      </div>
      <div className="flex justify-end mt-4">
        <ArrowRight size={14} className="text-gray-600 group-hover:text-purple-400 transition-colors" />
      </div>
    </button>
  );
};

const SocHome = () => {
  const { user } = useAuth();
  const isAdmin = user?.role_level >= 50;

  return (
    <div className="space-y-8 animate-in fade-in duration-500">
      {/* Header */}
      <div>
        <h1 className="text-3xl font-bold tracking-tight">Welcome back, {user?.full_name}</h1>
        <p className="text-gray-400 mt-2">
          {isAdmin 
            ? 'System overview and administrative controls.' 
            : 'SOC monitoring is active. Review your incident queue below.'}
        </p>
      </div>

      {/* KPI Widgets */}
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
        <Widget 
          title="ACTIVE INCIDENTS" 
          value="7" 
          icon={<ShieldAlert size={24} />} 
          colorClass="text-red-400" 
          trend={{ up: true, label: '+2 from yesterday' }}
        />
        <Widget 
          title="CRITICAL ALERTS" 
          value="3" 
          icon={<AlertTriangle size={24} />} 
          colorClass="text-red-500" 
          trend={{ up: true, label: '+1 in last 4h' }}
        />
        <Widget 
          title="MEAN TIME TO DETECT" 
          value="2m 14s" 
          icon={<Clock size={24} />} 
          colorClass="text-cyan-400" 
          trend={{ up: false, label: '-18s improvement' }}
        />
        <Widget 
          title="MONITORED AGENTS" 
          value="48" 
          icon={<Activity size={24} />} 
          colorClass="text-green-400" 
          trend={{ up: false, label: 'All healthy' }}
        />
        {isAdmin && (
          <>
            <Widget 
              title="TOTAL USERS" 
              value="1,248" 
              icon={<Eye size={24} />} 
              colorClass="text-purple-400" 
            />
            <Widget 
              title="SYSTEM UPTIME" 
              value="99.97%" 
              icon={<Server size={24} />} 
              colorClass="text-green-400" 
            />
          </>
        )}
      </div>

      {/* Main Content Grid */}
      <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
        {/* Threat Intelligence Feed */}
        <div className="lg:col-span-2 card p-6 border-[var(--border-color)]">
          <div className="flex justify-between items-center mb-4">
            <h2 className="font-bold text-lg flex items-center">
              <Shield size={18} className="mr-2 text-purple-400" />
              Live Threat Intelligence Feed
            </h2>
            <span className="text-xs font-mono text-gray-500">Last 24h</span>
          </div>
          <div className="space-y-0">
            <ThreatFeedItem 
              severity="critical" 
              title="ET MALWARE Cobalt Strike Beacon C2 Communication Detected" 
              source="Suricata IDS" 
              time="12 min ago" 
            />
            <ThreatFeedItem 
              severity="high" 
              title="Brute Force SSH Login Attempts from 45.144.225.10" 
              source="Zeek conn.log" 
              time="34 min ago" 
            />
            <ThreatFeedItem 
              severity="high" 
              title="DNS Exfiltration Pattern Detected to Suspicious TLD" 
              source="Zeek dns.log" 
              time="1h ago" 
            />
            <ThreatFeedItem 
              severity="medium" 
              title="Anomalous Outbound Data Volume on Port 8443" 
              source="Arkime Sessions" 
              time="2h ago" 
            />
            <ThreatFeedItem 
              severity="medium" 
              title="Nmap OS Fingerprint Scan from Internal Subnet" 
              source="Suricata IDS" 
              time="3h ago" 
            />
            <ThreatFeedItem 
              severity="low" 
              title="ICMP Sweep Detected Across 10.0.0.0/24 Range" 
              source="Zeek conn.log" 
              time="5h ago" 
            />
          </div>
        </div>

        {/* Quick Navigation */}
        <div className="space-y-4">
          <h2 className="font-bold text-lg flex items-center px-1">
            <Layers size={18} className="mr-2 text-purple-400" />
            Quick Navigation
          </h2>
          <QuickNavCard 
            icon={<BarChart2 size={20} />} 
            title="DQL Console" 
            desc="Query OpenSearch datastreams with DQL" 
            path="/analytics-dashboard"
            accentColor="text-purple-400"
          />
          <QuickNavCard 
            icon={<ShieldAlert size={20} />} 
            title="Incidents" 
            desc="View and manage active security incidents" 
            path="/soc/incidents"
            accentColor="text-red-400"
          />
          <QuickNavCard 
            icon={<Cpu size={20} />} 
            title="Endpoints" 
            desc="Monitor connected agents and host telemetry" 
            path="/soc/endpoints"
            accentColor="text-cyan-400"
          />
          {isAdmin && (
            <QuickNavCard 
              icon={<Activity size={20} />} 
              title="Activity Logs" 
              desc="Audit trail of all platform actions" 
              path="/admin/activity"
              accentColor="text-yellow-400"
            />
          )}
        </div>
      </div>
    </div>
  );
};

export default SocHome;

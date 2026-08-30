import React from 'react';
import { Target, Globe, Shield, Activity, Zap } from 'lucide-react';

const Threats = () => {
  const iocs = [
    { type: 'IP Address', value: '185.150.117.200', threat: 'Mirai Botnet', source: 'AlienVault OTX' },
    { type: 'Domain', value: 'evil-c2-domain.com', threat: 'Cobalt Strike', source: 'Wazuh Threat Intel' },
    { type: 'File Hash', value: '8a2b5e...', threat: 'Ransomware.LockBit', source: 'MISP' },
    { type: 'IP Address', value: '45.144.225.10', threat: 'Scanner', source: 'Local Detection' },
  ];

  return (
    <div className="space-y-6 animate-in fade-in duration-500">
      <div>
        <h1 className="text-3xl font-bold tracking-tight">Threat Intelligence</h1>
        <p className="text-gray-400 mt-1">Global indicators of compromise and threat actor tracking.</p>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
        <div className="card p-6 border-[var(--border-color)] flex items-center bg-gradient-to-br from-[#13131a] to-purple-900/20">
          <div className="p-4 bg-purple-900/30 border border-purple-500/50 mr-4">
            <Globe size={28} className="text-purple-400" />
          </div>
          <div>
            <h3 className="text-gray-400 text-sm uppercase tracking-wider mb-1">Active Feeds</h3>
            <span className="text-3xl font-bold">4</span>
          </div>
        </div>
        <div className="card p-6 border-[var(--border-color)] flex items-center bg-gradient-to-br from-[#13131a] to-red-900/20">
          <div className="p-4 bg-red-900/30 border border-red-500/50 mr-4">
            <Target size={28} className="text-red-400" />
          </div>
          <div>
            <h3 className="text-gray-400 text-sm uppercase tracking-wider mb-1">Known IOCs</h3>
            <span className="text-3xl font-bold">12,405</span>
          </div>
        </div>
        <div className="card p-6 border-[var(--border-color)] flex items-center bg-gradient-to-br from-[#13131a] to-cyan-900/20">
          <div className="p-4 bg-cyan-900/30 border border-cyan-500/50 mr-4">
            <Zap size={28} className="text-cyan-400" />
          </div>
          <div>
            <h3 className="text-gray-400 text-sm uppercase tracking-wider mb-1">Recent Hits</h3>
            <span className="text-3xl font-bold">24</span>
          </div>
        </div>
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        <div className="card border-[var(--border-color)]">
          <h2 className="font-bold uppercase tracking-wider text-sm mb-4">Latest Indicators of Compromise</h2>
          <div className="space-y-3">
            {iocs.map((ioc, idx) => (
              <div key={idx} className="p-4 bg-[#1a1a24] border border-[#2a2a3a] flex justify-between items-center">
                <div>
                  <div className="flex items-center space-x-2 mb-1">
                    <span className="text-xs uppercase tracking-wider text-gray-500">{ioc.type}</span>
                    <span className="text-xs font-bold bg-purple-900/20 text-purple-400 px-2 py-0.5 border border-purple-500/30">{ioc.threat}</span>
                  </div>
                  <div className="font-mono text-white">{ioc.value}</div>
                </div>
                <div className="text-xs text-gray-500 bg-[#13131a] px-2 py-1 border border-[#2a2a3a]">
                  {ioc.source}
                </div>
              </div>
            ))}
          </div>
        </div>

        <div className="card border-[var(--border-color)] flex flex-col items-center justify-center min-h-[300px]">
          <Shield size={64} className="text-gray-700 mb-4" />
          <h3 className="text-lg font-bold text-gray-400">Threat Map Visualization</h3>
          <p className="text-sm text-gray-500 mt-2 text-center max-w-sm">Geographic mapping of origin IPs will be displayed here using React Leaflet.</p>
        </div>
      </div>
    </div>
  );
};

export default Threats;

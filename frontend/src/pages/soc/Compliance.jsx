import React from 'react';
import { Lock, FileCheck, AlertOctagon } from 'lucide-react';
import { PieChart, Pie, Cell, ResponsiveContainer, Tooltip } from 'recharts';

const Compliance = () => {
  const complianceData = [
    { name: 'Passed', value: 85, color: '#4ade80' },
    { name: 'Failed', value: 10, color: '#ef4444' },
    { name: 'Not Applicable', value: 5, color: '#6b7280' },
  ];

  const frameworks = [
    { id: 'cis', name: 'CIS Benchmark', score: 85, status: 'Good' },
    { id: 'pci', name: 'PCI DSS', score: 92, status: 'Excellent' },
    { id: 'hipaa', name: 'HIPAA', score: 64, status: 'Warning' },
    { id: 'nist', name: 'NIST 800-53', score: 78, status: 'Fair' },
  ];

  return (
    <div className="space-y-6 animate-in fade-in duration-500">
      <div>
        <h1 className="text-3xl font-bold tracking-tight">Compliance & Audit</h1>
        <p className="text-gray-400 mt-1">Regulatory compliance tracking via Wazuh SCA.</p>
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
        <div className="card lg:col-span-1 border-[var(--border-color)] flex flex-col items-center">
          <h3 className="font-bold mb-4 uppercase tracking-wider text-sm self-start">Global Posture</h3>
          <div className="h-64 w-full relative">
            <ResponsiveContainer width="100%" height="100%">
              <PieChart>
                <Pie
                  data={complianceData}
                  cx="50%"
                  cy="50%"
                  innerRadius={60}
                  outerRadius={80}
                  paddingAngle={5}
                  dataKey="value"
                  stroke="none"
                >
                  {complianceData.map((entry, index) => (
                    <Cell key={`cell-${index}`} fill={entry.color} />
                  ))}
                </Pie>
                <Tooltip contentStyle={{ backgroundColor: '#13131a', border: '1px solid #2a2a3a', borderRadius: 0 }} />
              </PieChart>
            </ResponsiveContainer>
            <div className="absolute inset-0 flex flex-col items-center justify-center pointer-events-none">
              <span className="text-4xl font-bold text-white">85%</span>
              <span className="text-xs text-gray-500">PASSED</span>
            </div>
          </div>
          <div className="w-full mt-4 space-y-2">
            {complianceData.map(d => (
              <div key={d.name} className="flex justify-between text-sm">
                <span className="flex items-center text-gray-400">
                  <div className="w-3 h-3 mr-2" style={{ backgroundColor: d.color }}></div>
                  {d.name}
                </span>
                <span className="font-bold">{d.value}%</span>
              </div>
            ))}
          </div>
        </div>

        <div className="lg:col-span-2 space-y-6">
          <div className="card p-0 border-[var(--border-color)] overflow-hidden">
            <div className="p-4 bg-[#1a1a24] border-b border-[#2a2a3a]">
              <h3 className="font-bold text-sm uppercase tracking-wider">Framework Scores</h3>
            </div>
            <div className="divide-y divide-[#2a2a3a]">
              {frameworks.map(fw => (
                <div key={fw.id} className="p-5 flex items-center justify-between hover:bg-[#13131a] transition-colors">
                  <div className="flex items-center">
                    <div className="w-10 h-10 bg-purple-900/20 flex items-center justify-center mr-4 border border-purple-500/30 text-purple-400">
                      <FileCheck size={20} />
                    </div>
                    <div>
                      <h4 className="font-bold text-lg">{fw.name}</h4>
                      <p className="text-sm text-gray-500">Security Configuration Assessment</p>
                    </div>
                  </div>
                  <div className="flex flex-col items-end">
                    <div className="flex items-center space-x-4">
                      <div className="w-32 h-2 bg-[#1a1a24]">
                        <div 
                          className={`h-full ${fw.score >= 80 ? 'bg-green-500' : fw.score >= 70 ? 'bg-yellow-500' : 'bg-red-500'}`} 
                          style={{ width: `${fw.score}%` }}
                        ></div>
                      </div>
                      <span className="text-xl font-bold w-12 text-right">{fw.score}%</span>
                    </div>
                  </div>
                </div>
              ))}
            </div>
          </div>
        </div>
      </div>
    </div>
  );
};

export default Compliance;

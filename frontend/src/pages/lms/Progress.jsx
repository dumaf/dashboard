import React from 'react';
import { 
  BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer,
  RadarChart, PolarGrid, PolarAngleAxis, PolarRadiusAxis, Radar
} from 'recharts';
import { Award, BookOpen, Clock, Target } from 'lucide-react';

const Progress = () => {
  const courseStats = [
    { name: 'CS101', progress: 45, average: 72 },
    { name: 'DF202', progress: 12, average: 65 },
    { name: 'PY101', progress: 100, average: 95 },
  ];

  const skillRadar = [
    { subject: 'Networking', A: 85, fullMark: 100 },
    { subject: 'Forensics', A: 40, fullMark: 100 },
    { subject: 'Programming', A: 95, fullMark: 100 },
    { subject: 'Offensive', A: 20, fullMark: 100 },
    { subject: 'Compliance', A: 60, fullMark: 100 },
  ];

  return (
    <div className="space-y-6 animate-in fade-in duration-500">
      <div>
        <h1 className="text-3xl font-bold tracking-tight">Progress Analytics</h1>
        <p className="text-gray-400 mt-1">Track your learning journey and performance.</p>
      </div>

      <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
        <div className="card p-4 flex flex-col border-[var(--border-color)]">
          <span className="text-xs text-gray-400 uppercase tracking-wider mb-2">Total Enrolled</span>
          <div className="flex items-end justify-between">
            <span className="text-3xl font-bold">3</span>
            <BookOpen size={24} className="text-purple-500 opacity-50" />
          </div>
        </div>
        <div className="card p-4 flex flex-col border-[var(--border-color)]">
          <span className="text-xs text-gray-400 uppercase tracking-wider mb-2">Completed</span>
          <div className="flex items-end justify-between">
            <span className="text-3xl font-bold">1</span>
            <Award size={24} className="text-green-500 opacity-50" />
          </div>
        </div>
        <div className="card p-4 flex flex-col border-[var(--border-color)]">
          <span className="text-xs text-gray-400 uppercase tracking-wider mb-2">Avg Grade</span>
          <div className="flex items-end justify-between">
            <span className="text-3xl font-bold text-cyan-400">84%</span>
            <Target size={24} className="text-cyan-500 opacity-50" />
          </div>
        </div>
        <div className="card p-4 flex flex-col border-[var(--border-color)]">
          <span className="text-xs text-gray-400 uppercase tracking-wider mb-2">Study Hours</span>
          <div className="flex items-end justify-between">
            <span className="text-3xl font-bold">42h</span>
            <Clock size={24} className="text-orange-500 opacity-50" />
          </div>
        </div>
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        <div className="card border-[var(--border-color)]">
          <h3 className="font-bold mb-6 uppercase tracking-wider text-sm">Course Completion</h3>
          <div className="h-64">
            <ResponsiveContainer width="100%" height="100%">
              <BarChart data={courseStats} margin={{ top: 5, right: 20, left: -20, bottom: 5 }}>
                <CartesianGrid strokeDasharray="3 3" stroke="#2a2a3a" vertical={false} />
                <XAxis dataKey="name" stroke="#6b7280" tick={{ fill: '#6b7280' }} axisLine={false} tickLine={false} />
                <YAxis stroke="#6b7280" tick={{ fill: '#6b7280' }} axisLine={false} tickLine={false} />
                <Tooltip 
                  cursor={{ fill: '#1a1a24' }} 
                  contentStyle={{ backgroundColor: '#13131a', border: '1px solid #2a2a3a', borderRadius: 0 }}
                />
                <Bar dataKey="progress" fill="#7c3aed" radius={[0, 0, 0, 0]} barSize={40} />
              </BarChart>
            </ResponsiveContainer>
          </div>
        </div>

        <div className="card border-[var(--border-color)]">
          <h3 className="font-bold mb-6 uppercase tracking-wider text-sm">Skill Distribution</h3>
          <div className="h-64">
            <ResponsiveContainer width="100%" height="100%">
              <RadarChart cx="50%" cy="50%" outerRadius="80%" data={skillRadar}>
                <PolarGrid stroke="#2a2a3a" />
                <PolarAngleAxis dataKey="subject" tick={{ fill: '#94a3b8', fontSize: 12 }} />
                <PolarRadiusAxis angle={30} domain={[0, 100]} tick={false} axisLine={false} />
                <Radar name="Student" dataKey="A" stroke="#22d3ee" fill="#22d3ee" fillOpacity={0.3} />
                <Tooltip contentStyle={{ backgroundColor: '#13131a', border: '1px solid #2a2a3a', borderRadius: 0 }} />
              </RadarChart>
            </ResponsiveContainer>
          </div>
        </div>
      </div>
    </div>
  );
};

export default Progress;

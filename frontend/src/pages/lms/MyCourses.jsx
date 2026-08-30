import React, { useState } from 'react';
import { Link } from 'react-router-dom';
import { Play, CheckCircle } from 'lucide-react';

const MyCourses = () => {
  const [activeTab, setActiveTab] = useState('ongoing');

  const ongoingCourses = [
    {
      id: 'cs101',
      title: 'Introduction to Cybersecurity',
      code: 'CS101',
      progress: 45,
      lastAccessed: '2 hours ago'
    },
    {
      id: 'df202',
      title: 'Digital Forensics Fundamentals',
      code: 'DF202',
      progress: 12,
      lastAccessed: '1 day ago'
    }
  ];

  const completedCourses = [
    {
      id: 'py101',
      title: 'Python for Security Professionals',
      code: 'PY101',
      progress: 100,
      completedDate: '2026-07-15'
    }
  ];

  return (
    <div className="space-y-6 animate-in fade-in duration-500">
      <div>
        <h1 className="text-3xl font-bold tracking-tight">My Courses</h1>
        <p className="text-gray-400 mt-1">Track your progress and resume learning.</p>
      </div>

      <div className="flex border-b border-[#2a2a3a]">
        <button 
          onClick={() => setActiveTab('ongoing')}
          className={`px-6 py-3 font-medium text-sm transition-colors relative ${activeTab === 'ongoing' ? 'text-white' : 'text-gray-400 hover:text-gray-200'}`}
        >
          Ongoing ({ongoingCourses.length})
          {activeTab === 'ongoing' && <div className="absolute bottom-[-1px] left-0 w-full h-[2px] bg-purple-500"></div>}
        </button>
        <button 
          onClick={() => setActiveTab('completed')}
          className={`px-6 py-3 font-medium text-sm transition-colors relative ${activeTab === 'completed' ? 'text-white' : 'text-gray-400 hover:text-gray-200'}`}
        >
          Completed ({completedCourses.length})
          {activeTab === 'completed' && <div className="absolute bottom-[-1px] left-0 w-full h-[2px] bg-purple-500"></div>}
        </button>
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6 pt-4">
        {activeTab === 'ongoing' && ongoingCourses.map(course => (
          <div key={course.id} className="card p-0 flex border-[var(--border-color)] overflow-hidden">
            <div className="w-1/3 bg-[#1a1a24] flex items-center justify-center border-r border-[#2a2a3a]">
              <span className="text-xl font-bold text-gray-500 tracking-widest">{course.code}</span>
            </div>
            <div className="w-2/3 p-5 flex flex-col">
              <h3 className="font-bold text-lg mb-4">{course.title}</h3>
              
              <div className="mt-auto">
                <div className="flex justify-between items-end mb-2">
                  <span className="text-xs text-gray-400">Progress</span>
                  <span className="text-sm font-bold text-purple-400">{course.progress}%</span>
                </div>
                <div className="h-1.5 w-full bg-[#1a1a24] mb-4">
                  <div className="h-full bg-purple-500" style={{ width: `${course.progress}%` }}></div>
                </div>
                
                <div className="flex justify-between items-center">
                  <span className="text-xs text-gray-500">Last: {course.lastAccessed}</span>
                  <Link to={`/courses/${course.id}`} className="btn btn-primary py-1.5 px-4 text-xs font-bold uppercase">
                    <Play size={14} className="mr-1" /> Resume
                  </Link>
                </div>
              </div>
            </div>
          </div>
        ))}

        {activeTab === 'completed' && completedCourses.map(course => (
          <div key={course.id} className="card p-0 flex border-[var(--border-color)] overflow-hidden bg-[#0d0d12]">
            <div className="w-1/3 bg-[#13131a] flex flex-col items-center justify-center border-r border-[#2a2a3a] text-green-500">
              <CheckCircle size={32} className="mb-2" />
              <span className="text-sm font-bold">{course.code}</span>
            </div>
            <div className="w-2/3 p-5 flex flex-col">
              <h3 className="font-bold text-lg mb-2">{course.title}</h3>
              <p className="text-sm text-gray-400 mb-4">Completed on {course.completedDate}</p>
              
              <div className="mt-auto flex gap-3">
                <Link to={`/courses/${course.id}`} className="btn border border-[#2a2a3a] hover:bg-[#1a1a24] flex-1 text-sm py-1.5">
                  Review
                </Link>
                <Link to="/certificates" className="btn bg-green-900/20 text-green-400 border border-green-900/50 hover:bg-green-900/40 flex-1 text-sm py-1.5">
                  Certificate
                </Link>
              </div>
            </div>
          </div>
        ))}
      </div>
    </div>
  );
};

export default MyCourses;

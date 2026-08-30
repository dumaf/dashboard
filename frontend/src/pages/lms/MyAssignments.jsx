import React, { useState } from 'react';
import { Clock, FileText, CheckCircle, AlertTriangle } from 'lucide-react';
import { Link } from 'react-router-dom';

const MyAssignments = () => {
  const [activeTab, setActiveTab] = useState('pending');

  const assignments = [
    {
      id: 'ass1',
      courseId: 'cs101',
      courseCode: 'CS101',
      title: 'Final Network Setup Lab',
      dueDate: '2026-08-30',
      status: 'pending',
      maxScore: 100
    },
    {
      id: 'ass2',
      courseId: 'df202',
      courseCode: 'DF202',
      title: 'Memory Dump Analysis',
      dueDate: '2026-08-15',
      status: 'submitted',
      submittedDate: '2026-08-14',
      maxScore: 50
    },
    {
      id: 'ass3',
      courseId: 'py101',
      courseCode: 'PY101',
      title: 'Port Scanner Script',
      dueDate: '2026-07-10',
      status: 'graded',
      submittedDate: '2026-07-09',
      score: 95,
      maxScore: 100,
      feedback: 'Excellent work. Well documented.'
    }
  ];

  const pending = assignments.filter(a => a.status === 'pending');
  const submitted = assignments.filter(a => a.status === 'submitted');
  const graded = assignments.filter(a => a.status === 'graded');

  return (
    <div className="space-y-6 animate-in fade-in duration-500">
      <div>
        <h1 className="text-3xl font-bold tracking-tight">My Assignments</h1>
        <p className="text-gray-400 mt-1">Manage your coursework and submissions.</p>
      </div>

      <div className="flex border-b border-[#2a2a3a]">
        <button 
          onClick={() => setActiveTab('pending')}
          className={`px-6 py-3 font-medium text-sm transition-colors relative ${activeTab === 'pending' ? 'text-white' : 'text-gray-400 hover:text-gray-200'}`}
        >
          Pending ({pending.length})
          {activeTab === 'pending' && <div className="absolute bottom-[-1px] left-0 w-full h-[2px] bg-purple-500"></div>}
        </button>
        <button 
          onClick={() => setActiveTab('submitted')}
          className={`px-6 py-3 font-medium text-sm transition-colors relative ${activeTab === 'submitted' ? 'text-white' : 'text-gray-400 hover:text-gray-200'}`}
        >
          Submitted ({submitted.length})
          {activeTab === 'submitted' && <div className="absolute bottom-[-1px] left-0 w-full h-[2px] bg-purple-500"></div>}
        </button>
        <button 
          onClick={() => setActiveTab('graded')}
          className={`px-6 py-3 font-medium text-sm transition-colors relative ${activeTab === 'graded' ? 'text-white' : 'text-gray-400 hover:text-gray-200'}`}
        >
          Graded ({graded.length})
          {activeTab === 'graded' && <div className="absolute bottom-[-1px] left-0 w-full h-[2px] bg-purple-500"></div>}
        </button>
      </div>

      <div className="grid grid-cols-1 gap-4 pt-4">
        {activeTab === 'pending' && pending.map(assignment => (
          <div key={assignment.id} className="card p-5 flex flex-col md:flex-row items-start md:items-center justify-between border-[var(--border-color)] hover:border-purple-500 transition-colors">
            <div className="flex items-start mb-4 md:mb-0">
              <div className="w-12 h-12 bg-purple-900/20 text-purple-400 flex items-center justify-center mr-4 shrink-0 border border-purple-500/30">
                <FileText size={24} />
              </div>
              <div>
                <div className="flex items-center space-x-2 mb-1">
                  <span className="text-xs font-bold bg-[#1a1a24] border border-[#2a2a3a] px-2 py-0.5">{assignment.courseCode}</span>
                  <span className="text-xs font-medium text-red-400 flex items-center"><AlertTriangle size={12} className="mr-1" /> Due: {assignment.dueDate}</span>
                </div>
                <h3 className="font-bold text-lg">{assignment.title}</h3>
                <p className="text-sm text-gray-400">Max Score: {assignment.maxScore}</p>
              </div>
            </div>
            <Link to={`/courses/${assignment.courseId}/assignments/${assignment.id}`} className="btn btn-primary w-full md:w-auto">
              Start Assignment
            </Link>
          </div>
        ))}

        {activeTab === 'submitted' && submitted.map(assignment => (
          <div key={assignment.id} className="card p-5 flex flex-col md:flex-row items-start md:items-center justify-between border-[var(--border-color)]">
            <div className="flex items-start mb-4 md:mb-0">
              <div className="w-12 h-12 bg-cyan-900/20 text-cyan-400 flex items-center justify-center mr-4 shrink-0 border border-cyan-500/30">
                <Clock size={24} />
              </div>
              <div>
                <div className="flex items-center space-x-2 mb-1">
                  <span className="text-xs font-bold bg-[#1a1a24] border border-[#2a2a3a] px-2 py-0.5">{assignment.courseCode}</span>
                  <span className="text-xs font-medium text-cyan-400">Awaiting Grade</span>
                </div>
                <h3 className="font-bold text-lg">{assignment.title}</h3>
                <p className="text-sm text-gray-400">Submitted: {assignment.submittedDate}</p>
              </div>
            </div>
            <Link to={`/courses/${assignment.courseId}/assignments/${assignment.id}`} className="btn border border-[#2a2a3a] w-full md:w-auto hover:bg-[#1a1a24]">
              View Submission
            </Link>
          </div>
        ))}

        {activeTab === 'graded' && graded.map(assignment => (
          <div key={assignment.id} className="card p-0 flex flex-col md:flex-row border-[var(--border-color)] overflow-hidden">
            <div className="p-5 flex-1 flex items-start">
              <div className="w-12 h-12 bg-green-900/20 text-green-400 flex items-center justify-center mr-4 shrink-0 border border-green-500/30">
                <CheckCircle size={24} />
              </div>
              <div>
                <div className="flex items-center space-x-2 mb-1">
                  <span className="text-xs font-bold bg-[#1a1a24] border border-[#2a2a3a] px-2 py-0.5">{assignment.courseCode}</span>
                </div>
                <h3 className="font-bold text-lg">{assignment.title}</h3>
                <p className="text-sm text-gray-400 mt-2 p-3 bg-[#1a1a24] border-l-2 border-green-500">{assignment.feedback}</p>
              </div>
            </div>
            <div className="bg-[#1a1a24] p-6 flex flex-col items-center justify-center border-t md:border-t-0 md:border-l border-[#2a2a3a] min-w-[150px]">
              <span className="text-xs uppercase tracking-wider text-gray-500 mb-1">Final Score</span>
              <span className="text-3xl font-bold text-white">{assignment.score} <span className="text-lg text-gray-500">/ {assignment.maxScore}</span></span>
            </div>
          </div>
        ))}

        {((activeTab === 'pending' && pending.length === 0) || 
          (activeTab === 'submitted' && submitted.length === 0) || 
          (activeTab === 'graded' && graded.length === 0)) && (
          <div className="card p-12 flex flex-col items-center justify-center text-gray-500 border-dashed">
            <CheckCircle size={48} className="mb-4 opacity-20" />
            <p>No assignments found in this category.</p>
          </div>
        )}
      </div>
    </div>
  );
};

export default MyAssignments;

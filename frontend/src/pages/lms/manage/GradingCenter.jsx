import React, { useState } from 'react';
import { Link } from 'react-router-dom';
import { CheckSquare, User, Clock, FileText, CheckCircle, Search } from 'lucide-react';
import toast from 'react-hot-toast';

const GradingCenter = () => {
  const [searchTerm, setSearchTerm] = useState('');

  const submissions = [
    {
      id: 'sub1',
      studentName: 'Alice Johnson',
      courseCode: 'CS101',
      assignmentTitle: 'Final Network Setup Lab',
      submittedDate: '2 hours ago',
      status: 'pending'
    },
    {
      id: 'sub2',
      studentName: 'Bob Smith',
      courseCode: 'CS101',
      assignmentTitle: 'Final Network Setup Lab',
      submittedDate: '1 day ago',
      status: 'pending'
    },
    {
      id: 'sub3',
      studentName: 'Charlie Davis',
      courseCode: 'DF202',
      assignmentTitle: 'Memory Dump Analysis',
      submittedDate: '2 days ago',
      status: 'graded',
      score: 92
    }
  ];

  const handleGradeSubmit = (e) => {
    e.preventDefault();
    toast.success('Grade submitted successfully!');
  };

  return (
    <div className="space-y-6 animate-in fade-in duration-500 max-w-6xl mx-auto">
      <div className="flex flex-col md:flex-row justify-between items-start md:items-center gap-4">
        <div>
          <h1 className="text-3xl font-bold tracking-tight">Grading Center</h1>
          <p className="text-gray-400 mt-1">Review student submissions and assign grades.</p>
        </div>
        <div className="relative w-full md:w-64">
          <Search className="absolute left-3 top-1/2 -translate-y-1/2 text-gray-500" size={18} />
          <input 
            type="text" 
            placeholder="Search students..." 
            className="input-field pl-10"
            value={searchTerm}
            onChange={(e) => setSearchTerm(e.target.value)}
          />
        </div>
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
        <div className="lg:col-span-1 space-y-4">
          <h3 className="font-bold text-sm uppercase tracking-wider text-gray-400">Needs Grading (2)</h3>
          
          <div className="space-y-3">
            {submissions.filter(s => s.status === 'pending').map((sub, index) => (
              <div key={sub.id} className={`card p-4 cursor-pointer border-[var(--border-color)] transition-colors ${index === 0 ? 'border-purple-500 bg-[#13131a]' : 'hover:border-purple-500/50'}`}>
                <div className="flex justify-between items-start mb-2">
                  <span className="text-xs font-bold bg-[#1a1a24] border border-[#2a2a3a] px-2 py-0.5">{sub.courseCode}</span>
                  <span className="text-xs text-orange-400 flex items-center"><Clock size={12} className="mr-1"/> {sub.submittedDate}</span>
                </div>
                <h4 className="font-bold text-sm mb-1">{sub.assignmentTitle}</h4>
                <div className="flex items-center text-sm text-gray-400">
                  <User size={14} className="mr-1" /> {sub.studentName}
                </div>
              </div>
            ))}
          </div>

          <h3 className="font-bold text-sm uppercase tracking-wider text-gray-400 mt-8 mb-4">Recently Graded</h3>
          <div className="space-y-3 opacity-70">
            {submissions.filter(s => s.status === 'graded').map(sub => (
              <div key={sub.id} className="card p-4 border-[var(--border-color)]">
                <div className="flex justify-between items-start mb-2">
                  <span className="text-xs font-bold bg-[#1a1a24] border border-[#2a2a3a] px-2 py-0.5">{sub.courseCode}</span>
                  <span className="text-xs font-bold text-green-400">{sub.score} / 100</span>
                </div>
                <h4 className="font-bold text-sm mb-1">{sub.assignmentTitle}</h4>
                <div className="flex items-center text-sm text-gray-400">
                  <User size={14} className="mr-1" /> {sub.studentName}
                </div>
              </div>
            ))}
          </div>
        </div>

        <div className="lg:col-span-2">
          <div className="card border-[var(--border-color)] sticky top-24">
            <div className="border-b border-[#2a2a3a] pb-4 mb-6">
              <div className="flex items-center justify-between mb-4">
                <div className="flex items-center space-x-3">
                  <div className="w-10 h-10 bg-purple-900/30 border border-purple-500/50 flex items-center justify-center font-bold text-purple-400">
                    AJ
                  </div>
                  <div>
                    <h2 className="text-xl font-bold">Alice Johnson</h2>
                    <p className="text-sm text-gray-400">alice@example.com</p>
                  </div>
                </div>
                <div className="text-right">
                  <div className="text-sm text-gray-400">Submitted</div>
                  <div className="font-medium">2 hours ago</div>
                </div>
              </div>

              <h3 className="font-bold text-lg">CS101: Final Network Setup Lab</h3>
            </div>

            <div className="mb-6 space-y-4">
              <h4 className="font-bold text-sm uppercase tracking-wider text-gray-500">Submission Files</h4>
              <div className="flex items-center justify-between p-4 bg-[#1a1a24] border border-[#2a2a3a]">
                <div className="flex items-center text-gray-300">
                  <FileText size={20} className="mr-3 text-purple-400" />
                  <span className="font-medium">alice_johnson_lab_capture.pcap</span>
                </div>
                <button className="text-sm text-purple-400 hover:text-purple-300">Download</button>
              </div>
              <div className="flex items-center justify-between p-4 bg-[#1a1a24] border border-[#2a2a3a]">
                <div className="flex items-center text-gray-300">
                  <FileText size={20} className="mr-3 text-cyan-400" />
                  <span className="font-medium">lab_summary_report.pdf</span>
                </div>
                <button className="text-sm text-purple-400 hover:text-purple-300">Download</button>
              </div>
            </div>

            <div className="mb-6 space-y-4">
              <h4 className="font-bold text-sm uppercase tracking-wider text-gray-500">Student Notes</h4>
              <div className="p-4 bg-[#13131a] border border-[#2a2a3a] text-gray-300 text-sm italic">
                "I had some trouble capturing the specific handshake in step 4, but I managed to isolate the traffic using the display filters mentioned in the lecture. Attached is my PCAP and the PDF summary."
              </div>
            </div>

            <form onSubmit={handleGradeSubmit} className="space-y-6 border-t border-[#2a2a3a] pt-6">
              <div className="grid grid-cols-1 md:grid-cols-4 gap-6">
                <div className="md:col-span-3">
                  <label className="block text-sm font-medium text-gray-400 mb-2">Instructor Feedback</label>
                  <textarea 
                    className="input-field min-h-[120px]"
                    placeholder="Provide constructive feedback for the student..."
                  />
                </div>
                <div>
                  <label className="block text-sm font-medium text-gray-400 mb-2">Final Score</label>
                  <div className="flex items-center space-x-2">
                    <input type="number" className="input-field text-2xl font-bold text-center h-16" placeholder="0" max="100" />
                    <span className="text-gray-500 font-bold text-xl">/ 100</span>
                  </div>
                </div>
              </div>

              <div className="flex justify-end">
                <button type="submit" className="btn btn-primary px-8 flex items-center">
                  <CheckCircle size={18} className="mr-2" /> Submit Grade
                </button>
              </div>
            </form>
          </div>
        </div>
      </div>
    </div>
  );
};

export default GradingCenter;

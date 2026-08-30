import React from 'react';
import { Link } from 'react-router-dom';
import { Plus, Edit2, Users, FileText, CheckSquare, Settings } from 'lucide-react';

const CourseManager = () => {
  const myCourses = [
    {
      id: 'cs101',
      title: 'Introduction to Cybersecurity',
      code: 'CS101',
      status: 'Published',
      students: 142,
      pendingGrading: 12
    },
    {
      id: 'df202',
      title: 'Digital Forensics Fundamentals',
      code: 'DF202',
      status: 'Draft',
      students: 0,
      pendingGrading: 0
    }
  ];

  return (
    <div className="space-y-6 animate-in fade-in duration-500 max-w-6xl mx-auto">
      <div className="flex flex-col md:flex-row justify-between items-start md:items-center gap-4">
        <div>
          <h1 className="text-3xl font-bold tracking-tight">Course Manager</h1>
          <p className="text-gray-400 mt-1">Create and manage your educational content.</p>
        </div>
        <Link to="/manage/courses/new" className="btn btn-primary flex items-center">
          <Plus size={18} className="mr-2" /> Create New Course
        </Link>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4 mb-8">
        <div className="card p-4 border-[var(--border-color)]">
          <span className="text-xs uppercase tracking-wider text-gray-500 mb-1 block">Total Courses</span>
          <span className="text-3xl font-bold">{myCourses.length}</span>
        </div>
        <div className="card p-4 border-[var(--border-color)]">
          <span className="text-xs uppercase tracking-wider text-gray-500 mb-1 block">Active Students</span>
          <span className="text-3xl font-bold text-cyan-400">142</span>
        </div>
        <div className="card p-4 border-[var(--border-color)]">
          <span className="text-xs uppercase tracking-wider text-gray-500 mb-1 block">Pending Grading</span>
          <span className="text-3xl font-bold text-red-400">12</span>
        </div>
      </div>

      <div className="card p-0 border-[var(--border-color)] overflow-hidden">
        <div className="overflow-x-auto">
          <table className="w-full text-left border-collapse">
            <thead>
              <tr className="bg-[#1a1a24] border-b border-[#2a2a3a]">
                <th className="p-4 text-xs font-semibold text-gray-400 uppercase tracking-wider">Course</th>
                <th className="p-4 text-xs font-semibold text-gray-400 uppercase tracking-wider">Status</th>
                <th className="p-4 text-xs font-semibold text-gray-400 uppercase tracking-wider text-center">Students</th>
                <th className="p-4 text-xs font-semibold text-gray-400 uppercase tracking-wider text-center">To Grade</th>
                <th className="p-4 text-xs font-semibold text-gray-400 uppercase tracking-wider text-right">Actions</th>
              </tr>
            </thead>
            <tbody className="divide-y divide-[#2a2a3a]">
              {myCourses.map((course) => (
                <tr key={course.id} className="hover:bg-[#13131a] transition-colors">
                  <td className="p-4">
                    <div className="font-bold">{course.title}</div>
                    <div className="text-xs text-gray-500">{course.code}</div>
                  </td>
                  <td className="p-4">
                    <span className={`px-2 py-1 text-xs font-bold border ${course.status === 'Published' ? 'bg-green-900/20 text-green-400 border-green-900' : 'bg-gray-800 text-gray-400 border-gray-700'}`}>
                      {course.status}
                    </span>
                  </td>
                  <td className="p-4 text-center">
                    <div className="flex items-center justify-center text-gray-300">
                      <Users size={14} className="mr-1 text-gray-500" /> {course.students}
                    </div>
                  </td>
                  <td className="p-4 text-center">
                    {course.pendingGrading > 0 ? (
                      <Link to="/manage/submissions" className="inline-flex items-center justify-center text-red-400 hover:text-red-300 bg-red-900/20 px-2 py-1 border border-red-900/50 rounded-sm">
                        <CheckSquare size={14} className="mr-1" /> {course.pendingGrading}
                      </Link>
                    ) : (
                      <span className="text-gray-600">0</span>
                    )}
                  </td>
                  <td className="p-4 text-right">
                    <div className="flex items-center justify-end space-x-2">
                      <Link to={`/manage/courses/${course.id}/edit`} className="btn p-2 border border-[#2a2a3a] hover:bg-[#1a1a24] text-gray-400 hover:text-white" title="Edit Course">
                        <Edit2 size={16} />
                      </Link>
                      <button className="btn p-2 border border-[#2a2a3a] hover:bg-[#1a1a24] text-gray-400 hover:text-white" title="Settings">
                        <Settings size={16} />
                      </button>
                    </div>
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

export default CourseManager;

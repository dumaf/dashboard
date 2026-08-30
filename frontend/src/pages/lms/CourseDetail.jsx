import React from 'react';
import { useParams, Link } from 'react-router-dom';
import { Clock, BarChart, ArrowLeft, PlayCircle, FileText, CheckCircle, ChevronRight } from 'lucide-react';

const CourseDetail = () => {
  const { courseId } = useParams();

  // Mock course logic
  const isEnrolled = true;
  
  const course = {
    title: 'Introduction to Cybersecurity',
    code: 'CS101',
    description: 'Learn the fundamental concepts of information security, common threats, vulnerabilities, and the basic defensive strategies used in modern SOC environments.',
    progress: 45,
    modules: [
      {
        id: 'mod1', title: 'Module 1: Threat Landscape',
        materials: [
          { id: 'mat1', title: 'Cybersecurity Fundamentals (PDF)', type: 'document', completed: true },
          { id: 'mat2', title: 'Common Attack Vectors', type: 'video', completed: true },
        ],
        quiz: { id: 'q1', title: 'Module 1 Knowledge Check', status: 'completed', score: 95 }
      },
      {
        id: 'mod2', title: 'Module 2: Defensive Strategies',
        materials: [
          { id: 'mat3', title: 'Defense in Depth architecture', type: 'document', completed: false },
          { id: 'mat4', title: 'Firewall configurations', type: 'document', completed: false },
        ],
        quiz: null
      }
    ],
    assignment: { id: 'ass1', title: 'Final Network Setup Lab', status: 'pending', due: '2026-08-30' }
  };

  return (
    <div className="space-y-6 animate-in fade-in duration-500 max-w-5xl mx-auto">
      <Link to="/courses" className="inline-flex items-center text-sm text-gray-400 hover:text-white transition-colors">
        <ArrowLeft size={16} className="mr-1" /> Back to Catalog
      </Link>

      {/* Header Section */}
      <div className="card border-l-4 border-l-purple-500 bg-gradient-to-r from-purple-900/10 to-transparent">
        <div className="flex flex-col md:flex-row justify-between md:items-end gap-4">
          <div>
            <div className="flex items-center space-x-3 mb-2">
              <span className="px-2 py-1 text-xs font-bold bg-[#1a1a24] text-white border border-[#2a2a3a]">
                {course.code}
              </span>
              <span className="text-sm font-medium text-purple-400">Security</span>
            </div>
            <h1 className="text-3xl font-bold">{course.title}</h1>
            <p className="text-gray-400 mt-2 max-w-2xl">{course.description}</p>
          </div>
          
          <div className="flex space-x-6 text-sm text-gray-400 bg-[#1a1a24] p-4 border border-[#2a2a3a]">
            <div className="flex flex-col">
              <span className="text-xs uppercase tracking-wider mb-1">Level</span>
              <span className="text-white font-medium flex items-center"><BarChart size={14} className="mr-1 text-purple-400"/> Beginner</span>
            </div>
            <div className="w-px bg-[#2a2a3a]"></div>
            <div className="flex flex-col">
              <span className="text-xs uppercase tracking-wider mb-1">Duration</span>
              <span className="text-white font-medium flex items-center"><Clock size={14} className="mr-1 text-purple-400"/> 4 Weeks</span>
            </div>
          </div>
        </div>

        {/* Progress Bar */}
        {isEnrolled && (
          <div className="mt-8 pt-6 border-t border-[#2a2a3a]">
            <div className="flex justify-between items-end mb-2">
              <span className="text-sm font-semibold uppercase tracking-wider">Your Progress</span>
              <span className="text-xl font-bold text-purple-400">{course.progress}%</span>
            </div>
            <div className="h-2 w-full bg-[#1a1a24] overflow-hidden">
              <div 
                className="h-full bg-gradient-to-r from-purple-600 to-purple-400 transition-all duration-1000 ease-out"
                style={{ width: `${course.progress}%` }}
              ></div>
            </div>
          </div>
        )}
      </div>

      {/* Content Grid */}
      <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
        <div className="lg:col-span-2 space-y-6">
          <h2 className="text-xl font-bold border-b border-[#2a2a3a] pb-2">Course Modules</h2>
          
          {course.modules.map((mod, index) => (
            <div key={mod.id} className="card p-0 overflow-hidden border-[var(--border-color)]">
              <div className="bg-[#1a1a24] p-4 border-b border-[#2a2a3a] flex items-center justify-between">
                <h3 className="font-bold">{mod.title}</h3>
              </div>
              <div className="divide-y divide-[#2a2a3a]">
                {mod.materials.map(mat => (
                  <Link 
                    to={`/courses/${courseId}/materials/${mat.id}`}
                    key={mat.id} 
                    className="flex items-center justify-between p-4 hover:bg-[#1a1a24] transition-colors group"
                  >
                    <div className="flex items-center">
                      <div className={`mr-4 ${mat.completed ? 'text-green-500' : 'text-gray-500'}`}>
                        {mat.completed ? <CheckCircle size={20} /> : (mat.type === 'video' ? <PlayCircle size={20} /> : <FileText size={20} />)}
                      </div>
                      <span className={`font-medium ${mat.completed ? 'text-gray-300' : 'text-white'}`}>{mat.title}</span>
                    </div>
                    <ChevronRight size={18} className="text-gray-600 group-hover:text-purple-400 transition-colors" />
                  </Link>
                ))}
                
                {mod.quiz && (
                  <Link 
                    to={`/courses/${courseId}/quizzes/${mod.quiz.id}/attempt`}
                    className="flex items-center justify-between p-4 bg-purple-900/10 hover:bg-purple-900/20 transition-colors group"
                  >
                    <div className="flex items-center">
                      <div className={`mr-4 ${mod.quiz.status === 'completed' ? 'text-green-500' : 'text-purple-500'}`}>
                        {mod.quiz.status === 'completed' ? <CheckCircle size={20} /> : <FileText size={20} />}
                      </div>
                      <span className="font-bold text-purple-100">{mod.quiz.title}</span>
                      {mod.quiz.status === 'completed' && (
                        <span className="ml-3 text-xs bg-green-900/50 text-green-400 px-2 py-1 border border-green-800">
                          Score: {mod.quiz.score}%
                        </span>
                      )}
                    </div>
                    <button className="btn btn-primary text-xs py-1 px-3">
                      {mod.quiz.status === 'completed' ? 'View Results' : 'Take Quiz'}
                    </button>
                  </Link>
                )}
              </div>
            </div>
          ))}
        </div>

        <div className="space-y-6">
          <div className="card border-[var(--border-color)]">
            <h2 className="text-lg font-bold mb-4 uppercase tracking-wider text-xs">Assignments</h2>
            {course.assignment ? (
              <div className="p-4 border border-[#2a2a3a] bg-[#1a1a24]">
                <h4 className="font-bold mb-2">{course.assignment.title}</h4>
                <div className="flex items-center text-sm text-gray-400 mb-4">
                  <Clock size={14} className="mr-1" /> Due: {course.assignment.due}
                </div>
                <Link to={`/courses/${courseId}/assignments/${course.assignment.id}`} className="btn w-full bg-purple-600 hover:bg-purple-500 text-white font-medium">
                  Submit Assignment
                </Link>
              </div>
            ) : (
              <p className="text-gray-400 text-sm">No pending assignments.</p>
            )}
          </div>
        </div>
      </div>
    </div>
  );
};

export default CourseDetail;

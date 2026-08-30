import React, { useState, useEffect } from 'react';
import { Link } from 'react-router-dom';
import { Search, Filter, Clock, BarChart, Tag } from 'lucide-react';
import toast from 'react-hot-toast';
import { coursesApi } from '../../services/api';

const MOCK_COURSES = [
  {
    id: 'cs101',
    title: 'Introduction to Cybersecurity',
    code: 'CS101',
    category: 'Security',
    difficulty: 'Beginner',
    duration: '4 Weeks',
    tags: ['Fundamentals', 'Networking'],
    thumbnail: 'https://images.unsplash.com/photo-1550751827-4bd374c3f58b?auto=format&fit=crop&w=600&q=80',
    enrolled: false
  },
  {
    id: 'df202',
    title: 'Digital Forensics Fundamentals',
    code: 'DF202',
    category: 'Forensics',
    difficulty: 'Intermediate',
    duration: '6 Weeks',
    tags: ['Incident Response', 'Disk Analysis'],
    thumbnail: 'https://images.unsplash.com/photo-1614064641913-9d2f2d90b4a0?auto=format&fit=crop&w=600&q=80',
    enrolled: true
  },
  {
    id: 'pt303',
    title: 'Advanced Penetration Testing',
    code: 'PT303',
    category: 'Offensive',
    difficulty: 'Advanced',
    duration: '8 Weeks',
    tags: ['Red Team', 'Web Exploitation'],
    thumbnail: 'https://images.unsplash.com/photo-1526374965328-7f61d4dc18c5?auto=format&fit=crop&w=600&q=80',
    enrolled: false
  }
];

const CourseCatalog = () => {
  const [searchTerm, setSearchTerm] = useState('');
  const [courses, setCourses] = useState(MOCK_COURSES);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const fetchCourses = async () => {
      try {
        const res = await coursesApi.listCourses();
        if (res.courses && res.courses.length > 0) {
          setCourses(res.courses);
        }
      } catch (err) {
        console.warn('Backend unavailable, using catalog fallback data');
      } finally {
        setLoading(false);
      }
    };
    fetchCourses();
  }, []);

  const handleEnroll = async (e, courseId) => {
    e.preventDefault();
    try {
      await coursesApi.enroll(courseId);
      setCourses(courses.map(c => c.id === courseId ? { ...c, enrolled: true } : c));
      toast.success('Successfully enrolled in course!');
    } catch (err) {
      if (err.response?.status === 409) {
        toast.error('You are already enrolled in this course');
      } else {
        // Fallback for mock state
        setCourses(courses.map(c => c.id === courseId ? { ...c, enrolled: true } : c));
        toast.success('Enrolled in course (Local mode)');
      }
    }
  };

  const filteredCourses = courses.filter(c => 
    c.title.toLowerCase().includes(searchTerm.toLowerCase()) || 
    c.code.toLowerCase().includes(searchTerm.toLowerCase())
  );

  return (
    <div className="space-y-6 animate-in fade-in duration-500">
      <div className="flex flex-col md:flex-row justify-between items-start md:items-center gap-4">
        <div>
          <h1 className="text-3xl font-bold tracking-tight">Course Catalog</h1>
          <p className="text-gray-400 mt-1">Browse and enroll in available cybersecurity courses.</p>
        </div>
        <div className="flex items-center space-x-2 w-full md:w-auto">
          <div className="relative flex-1 md:w-64">
            <Search className="absolute left-3 top-1/2 -translate-y-1/2 text-gray-500" size={18} />
            <input 
              type="text" 
              placeholder="Search courses..." 
              className="input-field pl-10"
              value={searchTerm}
              onChange={(e) => setSearchTerm(e.target.value)}
            />
          </div>
          <button className="btn card hover:bg-[#1a1a24] p-3 border-[var(--border-color)]">
            <Filter size={18} />
          </button>
        </div>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-2 xl:grid-cols-3 gap-6">
        {filteredCourses.map((course) => (
          <Link to={`/courses/${course.id}`} key={course.id} className="group block">
            <div className="card h-full p-0 flex flex-col border-[var(--border-color)] overflow-hidden hover:border-purple-500 transition-colors">
              {/* Thumbnail */}
              <div className="h-48 w-full relative overflow-hidden bg-[#1a1a24]">
                {course.thumbnail ? (
                  <img src={course.thumbnail} alt={course.title} className="w-full h-full object-cover opacity-80 group-hover:opacity-100 group-hover:scale-105 transition-all duration-500" />
                ) : (
                  <div className="absolute inset-0 flex items-center justify-center text-gray-600">
                    <BookOpen size={48} />
                  </div>
                )}
                <div className="absolute top-3 left-3 flex gap-2">
                  <span className="px-2 py-1 text-xs font-bold bg-black/60 backdrop-blur text-white border border-[#2a2a3a]">
                    {course.code}
                  </span>
                  {course.enrolled && (
                    <span className="px-2 py-1 text-xs font-bold bg-purple-600/80 backdrop-blur text-white border border-purple-400">
                      ENROLLED
                    </span>
                  )}
                </div>
              </div>
              
              {/* Content */}
              <div className="p-5 flex-1 flex flex-col">
                <div className="flex justify-between items-start mb-2">
                  <span className="text-xs font-semibold text-purple-400 uppercase tracking-wider">{course.category}</span>
                </div>
                <h3 className="text-xl font-bold mb-3 group-hover:text-purple-400 transition-colors">{course.title}</h3>
                
                <div className="flex items-center space-x-4 text-sm text-gray-400 mb-4">
                  <div className="flex items-center">
                    <BarChart size={14} className="mr-1" />
                    {course.difficulty}
                  </div>
                  <div className="flex items-center">
                    <Clock size={14} className="mr-1" />
                    {course.duration}
                  </div>
                </div>

                <div className="flex flex-wrap gap-2 mb-6">
                  {course.tags.map(tag => (
                    <span key={tag} className="text-xs bg-[#1a1a24] text-gray-300 px-2 py-1 flex items-center border border-[#2a2a3a]">
                      <Tag size={10} className="mr-1" /> {tag}
                    </span>
                  ))}
                </div>

                <div className="mt-auto pt-4 border-t border-[#2a2a3a]">
                  {course.enrolled ? (
                    <button className="btn w-full bg-[#1a1a24] text-white border border-[#2a2a3a] hover:bg-[#2a2a3a]">
                      Go to Course
                    </button>
                  ) : (
                    <button 
                      onClick={(e) => handleEnroll(e, course.id)}
                      className="btn btn-primary w-full text-white"
                    >
                      Enroll Now
                    </button>
                  )}
                </div>
              </div>
            </div>
          </Link>
        ))}
      </div>
    </div>
  );
};

export default CourseCatalog;

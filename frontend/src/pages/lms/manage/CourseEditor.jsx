import React, { useState } from 'react';
import { useParams, Link } from 'react-router-dom';
import { ArrowLeft, Save, Upload, Award, FileText, CheckCircle, HelpCircle } from 'lucide-react';
import toast from 'react-hot-toast';

const CourseEditor = () => {
  const { id } = useParams();
  const isNew = !id;
  
  const [activeTab, setActiveTab] = useState('basic');
  const [issueCertificate, setIssueCertificate] = useState(false);

  const handleSave = () => {
    toast.success('Course saved successfully!');
  };

  return (
    <div className="space-y-6 animate-in fade-in duration-500 max-w-5xl mx-auto">
      <div className="flex items-center justify-between">
        <Link to="/manage/courses" className="inline-flex items-center text-sm text-gray-400 hover:text-white transition-colors">
          <ArrowLeft size={16} className="mr-1" /> Back to Course Manager
        </Link>
        <button onClick={handleSave} className="btn btn-primary flex items-center px-6">
          <Save size={16} className="mr-2" /> Save Changes
        </button>
      </div>

      <div className="flex items-center justify-between border-b border-[#2a2a3a] pb-4">
        <div>
          <h1 className="text-3xl font-bold tracking-tight">{isNew ? 'Create New Course' : 'Edit Course'}</h1>
          <p className="text-gray-400 mt-1">{isNew ? 'Setup the foundation for your new curriculum.' : 'CS101 - Introduction to Cybersecurity'}</p>
        </div>
      </div>

      <div className="flex border-b border-[#2a2a3a]">
        <button 
          onClick={() => setActiveTab('basic')}
          className={`px-6 py-3 font-medium text-sm transition-colors relative flex items-center ${activeTab === 'basic' ? 'text-white' : 'text-gray-400 hover:text-gray-200'}`}
        >
          <FileText size={16} className="mr-2" /> Basic Info
          {activeTab === 'basic' && <div className="absolute bottom-[-1px] left-0 w-full h-[2px] bg-purple-500"></div>}
        </button>
        <button 
          onClick={() => setActiveTab('curriculum')}
          className={`px-6 py-3 font-medium text-sm transition-colors relative flex items-center ${activeTab === 'curriculum' ? 'text-white' : 'text-gray-400 hover:text-gray-200'}`}
        >
          <CheckCircle size={16} className="mr-2" /> Curriculum Builder
          {activeTab === 'curriculum' && <div className="absolute bottom-[-1px] left-0 w-full h-[2px] bg-purple-500"></div>}
        </button>
        <button 
          onClick={() => setActiveTab('certificate')}
          className={`px-6 py-3 font-medium text-sm transition-colors relative flex items-center ${activeTab === 'certificate' ? 'text-white' : 'text-gray-400 hover:text-gray-200'}`}
        >
          <Award size={16} className="mr-2" /> Certificate Settings
          {activeTab === 'certificate' && <div className="absolute bottom-[-1px] left-0 w-full h-[2px] bg-purple-500"></div>}
        </button>
      </div>

      <div className="pt-4">
        {activeTab === 'basic' && (
          <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
            <div className="md:col-span-2 space-y-6">
              <div className="card border-[var(--border-color)]">
                <h3 className="font-bold mb-4">Course Details</h3>
                <div className="space-y-4">
                  <div>
                    <label className="block text-sm font-medium text-gray-400 mb-1">Course Title</label>
                    <input type="text" className="input-field" placeholder="e.g. Advanced Penetration Testing" />
                  </div>
                  <div className="grid grid-cols-2 gap-4">
                    <div>
                      <label className="block text-sm font-medium text-gray-400 mb-1">Course Code</label>
                      <input type="text" className="input-field uppercase" placeholder="e.g. PT303" />
                    </div>
                    <div>
                      <label className="block text-sm font-medium text-gray-400 mb-1">Category</label>
                      <select className="input-field">
                        <option>Security</option>
                        <option>Forensics</option>
                        <option>Offensive</option>
                        <option>Compliance</option>
                      </select>
                    </div>
                  </div>
                  <div>
                    <label className="block text-sm font-medium text-gray-400 mb-1">Description</label>
                    <textarea className="input-field min-h-[150px]" placeholder="Detailed description of what the course covers..."></textarea>
                  </div>
                </div>
              </div>
            </div>
            
            <div className="space-y-6">
              <div className="card border-[var(--border-color)]">
                <h3 className="font-bold mb-4">Course Thumbnail</h3>
                <div className="border-2 border-dashed border-[#2a2a3a] hover:border-purple-500 transition-colors p-6 flex flex-col items-center justify-center text-center cursor-pointer bg-[#13131a] aspect-video">
                  <Upload size={24} className="text-gray-500 mb-2" />
                  <p className="text-sm font-medium">Upload Image</p>
                  <p className="text-xs text-gray-500 mt-1">1920x1080 recommended</p>
                </div>
              </div>

              <div className="card border-[var(--border-color)]">
                <h3 className="font-bold mb-4">Publishing</h3>
                <div className="space-y-4">
                  <div className="flex items-center justify-between">
                    <span className="text-sm text-gray-400">Status</span>
                    <select className="input-field w-32 py-1 text-sm bg-[#1a1a24]">
                      <option>Draft</option>
                      <option>Published</option>
                      <option>Archived</option>
                    </select>
                  </div>
                </div>
              </div>
            </div>
          </div>
        )}

        {activeTab === 'curriculum' && (
          <div className="card border-[var(--border-color)] min-h-[400px] flex flex-col items-center justify-center text-gray-500 border-dashed">
            <CheckCircle size={48} className="mb-4 opacity-20" />
            <p className="font-medium text-lg text-white">Curriculum Builder</p>
            <p className="text-sm mt-2 text-center max-w-md">Drag and drop functionality for creating modules, adding video/PDF materials, and building quizzes will go here.</p>
            <button className="btn btn-primary mt-6">Add Module</button>
          </div>
        )}

        {activeTab === 'certificate' && (
          <div className="card border-[var(--border-color)] max-w-2xl">
            <h3 className="font-bold mb-2">Certificate of Completion</h3>
            <p className="text-sm text-gray-400 mb-6">Configure whether students receive a certificate upon finishing this course and passing all required assessments.</p>
            
            <div className="flex items-center justify-between p-4 bg-[#1a1a24] border border-[#2a2a3a] mb-6">
              <div>
                <h4 className="font-bold text-white">Issue Certificate</h4>
                <p className="text-xs text-gray-400 mt-1">If enabled, a unique certificate is generated for each student.</p>
              </div>
              <label className="relative inline-flex items-center cursor-pointer">
                <input 
                  type="checkbox" 
                  className="sr-only peer" 
                  checked={issueCertificate}
                  onChange={(e) => setIssueCertificate(e.target.checked)}
                />
                <div className="w-11 h-6 bg-gray-700 peer-focus:outline-none rounded-full peer peer-checked:after:translate-x-full peer-checked:after:border-white after:content-[''] after:absolute after:top-[2px] after:left-[2px] after:bg-white after:border-gray-300 after:border after:rounded-full after:h-5 after:w-5 after:transition-all peer-checked:bg-purple-600"></div>
              </label>
            </div>

            {issueCertificate ? (
              <div className="space-y-4 animate-in fade-in slide-in-from-top-4 duration-300">
                <h4 className="font-bold text-sm uppercase tracking-wider text-gray-500">Certificate Design Template</h4>
                
                <div className="border-2 border-dashed border-purple-500/50 p-8 flex flex-col items-center justify-center text-center cursor-pointer bg-purple-900/10">
                  <Upload size={32} className="text-purple-400 mb-4" />
                  <p className="font-medium text-purple-100">Upload Certificate Template (PDF or Image)</p>
                  <p className="text-xs text-purple-300/70 mt-2 max-w-md">
                    Upload a blank template. The system will automatically overlay the student's name, issue date, and unique certificate ID.
                  </p>
                </div>

                <div className="p-4 bg-[#1a1a24] border border-[#2a2a3a] flex items-start">
                  <HelpCircle size={18} className="text-gray-400 mr-3 mt-0.5 shrink-0" />
                  <div className="text-sm text-gray-400">
                    <p className="mb-2"><strong className="text-white">Note on student visibility:</strong></p>
                    <p>When "Issue Certificate" is turned ON, students will see this course listed in their Certificates gallery upon completion. If you turn this OFF, no certificate will be issued, and this course will not appear in their gallery.</p>
                  </div>
                </div>
              </div>
            ) : (
              <div className="p-6 text-center border border-dashed border-[#2a2a3a] text-gray-500 mt-6">
                No certificate will be issued for this course. Students will not see this course in their certificate gallery.
              </div>
            )}
          </div>
        )}
      </div>
    </div>
  );
};

export default CourseEditor;

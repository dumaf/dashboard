import React, { useState } from 'react';
import { useParams, Link } from 'react-router-dom';
import { ArrowLeft, Upload, FileText } from 'lucide-react';
import toast from 'react-hot-toast';

const AssignmentSubmit = () => {
  const { courseId, assignmentId } = useParams();
  const [text, setText] = useState('');
  const [file, setFile] = useState(null);

  const handleSubmit = (e) => {
    e.preventDefault();
    toast.success('Assignment submitted successfully!');
  };

  return (
    <div className="space-y-6 animate-in fade-in duration-500 max-w-4xl mx-auto">
      <Link to="/my-assignments" className="inline-flex items-center text-sm text-gray-400 hover:text-white transition-colors">
        <ArrowLeft size={16} className="mr-1" /> Back to Assignments
      </Link>
      
      <div className="card border-[var(--border-color)]">
        <div className="border-b border-[#2a2a3a] pb-4 mb-6">
          <div className="flex justify-between items-start mb-2">
            <span className="text-xs font-bold bg-[#1a1a24] border border-[#2a2a3a] px-2 py-0.5">CS101</span>
            <span className="text-sm text-gray-400">Due: Aug 30, 2026</span>
          </div>
          <h1 className="text-2xl font-bold mb-4">Final Network Setup Lab</h1>
          <div className="prose prose-invert max-w-none text-gray-300">
            <p>Please upload your packet capture (.pcap) file and a summary report of your findings.</p>
          </div>
        </div>

        <form onSubmit={handleSubmit} className="space-y-6">
          <div>
            <label className="block text-sm font-medium text-gray-400 mb-2">Submission Details (Optional)</label>
            <textarea 
              className="input-field min-h-[150px]"
              placeholder="Type your response or add notes here..."
              value={text}
              onChange={(e) => setText(e.target.value)}
            />
          </div>

          <div>
            <label className="block text-sm font-medium text-gray-400 mb-2">Upload Files</label>
            <div className="border-2 border-dashed border-[#2a2a3a] hover:border-purple-500 transition-colors p-8 flex flex-col items-center justify-center text-center cursor-pointer bg-[#13131a]">
              <Upload size={32} className="text-gray-500 mb-4" />
              <p className="font-medium mb-1">Click to upload or drag and drop</p>
              <p className="text-xs text-gray-500">PDF, DOCX, ZIP, PCAP up to 50MB</p>
              <input type="file" className="hidden" />
            </div>
          </div>

          <div className="flex justify-end pt-4 border-t border-[#2a2a3a]">
            <button type="submit" className="btn btn-primary px-8">
              Submit Assignment
            </button>
          </div>
        </form>
      </div>
    </div>
  );
};

export default AssignmentSubmit;

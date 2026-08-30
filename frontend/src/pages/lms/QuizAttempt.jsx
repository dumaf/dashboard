import React from 'react';
import { useParams, Link } from 'react-router-dom';
import { ArrowLeft, Clock, AlertTriangle } from 'lucide-react';

const QuizAttempt = () => {
  const { courseId, quizId } = useParams();

  return (
    <div className="space-y-6 animate-in fade-in duration-500 max-w-4xl mx-auto">
      <Link to={`/courses/${courseId}`} className="inline-flex items-center text-sm text-gray-400 hover:text-white transition-colors">
        <ArrowLeft size={16} className="mr-1" /> Back to Course
      </Link>
      
      <div className="card border-[var(--border-color)] border-t-4 border-t-purple-500 p-8 flex flex-col items-center text-center">
        <h1 className="text-3xl font-bold mb-2">Module 1 Knowledge Check</h1>
        <p className="text-gray-400 mb-8 max-w-lg">
          This quiz covers the fundamentals of the threat landscape. You have 15 minutes to complete 10 questions.
        </p>

        <div className="flex gap-8 mb-8 p-4 bg-[#1a1a24] border border-[#2a2a3a]">
          <div className="text-center">
            <span className="block text-xs uppercase tracking-wider text-gray-500 mb-1">Time Limit</span>
            <span className="font-bold text-xl flex items-center justify-center"><Clock size={18} className="mr-2 text-purple-400"/> 15:00</span>
          </div>
          <div className="w-px bg-[#2a2a3a]"></div>
          <div className="text-center">
            <span className="block text-xs uppercase tracking-wider text-gray-500 mb-1">Questions</span>
            <span className="font-bold text-xl">10</span>
          </div>
          <div className="w-px bg-[#2a2a3a]"></div>
          <div className="text-center">
            <span className="block text-xs uppercase tracking-wider text-gray-500 mb-1">Passing</span>
            <span className="font-bold text-xl">70%</span>
          </div>
        </div>

        <div className="bg-orange-900/20 text-orange-400 border border-orange-900/50 p-4 flex items-start text-left w-full mb-8">
          <AlertTriangle size={20} className="shrink-0 mr-3 mt-0.5" />
          <p className="text-sm">Once you start the quiz, the timer cannot be paused. Make sure you have a stable connection and enough time to complete it.</p>
        </div>

        <button className="btn btn-primary px-12 py-3 text-lg font-bold">
          Start Quiz
        </button>
      </div>
    </div>
  );
};

export default QuizAttempt;

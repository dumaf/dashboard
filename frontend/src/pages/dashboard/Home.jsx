import React from 'react';
import { useAuth } from '../../contexts/AuthContext';
import SocHome from './SocHome';
import { 
  BookOpen, Users, CheckSquare, 
  Activity, GraduationCap, Clock
} from 'lucide-react';

const Widget = ({ title, value, icon, colorClass }) => (
  <div className="card p-6 flex items-center justify-between">
    <div>
      <p className="text-sm text-gray-400 font-medium tracking-wide mb-1">{title}</p>
      <h3 className="text-2xl font-bold">{value}</h3>
    </div>
    <div className={`p-3 bg-[var(--bg-color)] border border-[var(--border-color)] ${colorClass}`}>
      {icon}
    </div>
  </div>
);

const StudentWidgets = () => (
  <>
    <Widget title="ENROLLED COURSES" value="4" icon={<BookOpen size={24} />} colorClass="text-purple-400" />
    <Widget title="PENDING ASSIGNMENTS" value="2" icon={<CheckSquare size={24} />} colorClass="text-cyan-400" />
    <Widget title="COMPLETED QUIZZES" value="12" icon={<GraduationCap size={24} />} colorClass="text-green-400" />
    <Widget title="AVERAGE PROGRESS" value="68%" icon={<Activity size={24} />} colorClass="text-purple-400" />
  </>
);

const TeacherWidgets = () => (
  <>
    <Widget title="ACTIVE COURSES" value="3" icon={<BookOpen size={24} />} colorClass="text-purple-400" />
    <Widget title="TOTAL STUDENTS" value="142" icon={<Users size={24} />} colorClass="text-cyan-400" />
    <Widget title="SUBMISSIONS TO GRADE" value="28" icon={<CheckSquare size={24} />} colorClass="text-red-400" />
    <Widget title="AVERAGE ATTENDANCE" value="92%" icon={<Activity size={24} />} colorClass="text-green-400" />
  </>
);

const LmsHome = ({ user, level }) => (
  <div className="space-y-8 animate-in fade-in duration-500">
    <div>
      <h1 className="text-3xl font-bold tracking-tight">Welcome back, {user?.full_name}</h1>
      <p className="text-gray-400 mt-2">
        {level === 10 && "Here is your learning progress for today."}
        {level === 40 && "Here is the summary of your teaching dashboard."}
      </p>
    </div>

    <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
      {level === 40 && <TeacherWidgets />}
      {level === 10 && <StudentWidgets />}
    </div>

    <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
      <div className="lg:col-span-2 card min-h-[400px] flex items-center justify-center border-[var(--border-color)]">
        <div className="text-center text-gray-500">
          <BarChartPlaceholder />
          <p className="mt-4 font-mono text-sm uppercase tracking-widest">Course Performance Overview</p>
        </div>
      </div>
      <div className="card min-h-[400px] flex items-center justify-center border-[var(--border-color)]">
        <div className="text-center text-gray-500">
          <ListPlaceholder />
          <p className="mt-4 font-mono text-sm uppercase tracking-widest">Recent Activity Feed</p>
        </div>
      </div>
    </div>
  </div>
);

const Home = () => {
  const { user } = useAuth();
  const level = user?.role_level || 0;
  const role = user?.role || 'user';

  // SOC Analysts (25), Admins (50), Superadmins (100) → SOC Home
  // Users (10), Teachers (40) → LMS Home
  if (role === 'analyst' || role === 'admin' || role === 'superadmin' || level >= 50) {
    return <SocHome />;
  }

  return <LmsHome user={user} level={level} />;
};

// Simple placeholders for visuals
const BarChartPlaceholder = () => (
  <svg width="200" height="150" viewBox="0 0 200 150" className="opacity-20 inline-block">
    <rect x="20" y="100" width="20" height="50" fill="currentColor" />
    <rect x="60" y="70" width="20" height="80" fill="currentColor" />
    <rect x="100" y="30" width="20" height="120" fill="currentColor" />
    <rect x="140" y="80" width="20" height="70" fill="currentColor" />
    <line x1="0" y1="150" x2="200" y2="150" stroke="currentColor" strokeWidth="2" />
  </svg>
);

const ListPlaceholder = () => (
  <svg width="150" height="150" viewBox="0 0 150 150" className="opacity-20 inline-block">
    <circle cx="20" cy="30" r="10" fill="currentColor" />
    <rect x="40" y="25" width="90" height="10" fill="currentColor" />
    <circle cx="20" cy="70" r="10" fill="currentColor" />
    <rect x="40" y="65" width="70" height="10" fill="currentColor" />
    <circle cx="20" cy="110" r="10" fill="currentColor" />
    <rect x="40" y="105" width="80" height="10" fill="currentColor" />
  </svg>
);

export default Home;

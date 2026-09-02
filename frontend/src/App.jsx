import { BrowserRouter, Routes, Route, Navigate } from 'react-router-dom';
import { AuthProvider } from './contexts/AuthContext';
import ProtectedRoute from './components/ProtectedRoute';
import AppShell from './components/AppShell';

// Auth Pages
import Login from './pages/auth/Login';

// Dashboard
import Home from './pages/dashboard/Home';

// LMS Student Pages
import CourseCatalog from './pages/lms/CourseCatalog';
import CourseDetail from './pages/lms/CourseDetail';
import MyCourses from './pages/lms/MyCourses';
import MyAssignments from './pages/lms/MyAssignments';
import Progress from './pages/lms/Progress';
import Certificates from './pages/lms/Certificates';
import QuizAttempt from './pages/lms/QuizAttempt';
import AssignmentSubmit from './pages/lms/AssignmentSubmit';

// LMS Management Pages
import CourseManager from './pages/lms/manage/CourseManager';
import CourseEditor from './pages/lms/manage/CourseEditor';
import GradingCenter from './pages/lms/manage/GradingCenter';

// SOC Dashboard Pages
import SocOverview from './pages/soc/Overview';
import SocIncidents from './pages/soc/Incidents';
import SocThreats from './pages/soc/Threats';
import SocNetworking from './pages/soc/Networking';
import SocEndpoints from './pages/soc/Endpoints';
import SocCompliance from './pages/soc/Compliance';
import AnalyticsDashboard from './pages/soc/AnalyticsDashboard';
import DqlExplorer from './pages/soc/DqlExplorer';

// Admin Pages
import AdminUsers from './pages/admin/Users';
import AdminAccounts from './pages/admin/Accounts';
import AdminActivity from './pages/admin/Activity';

// Placeholder Pages
const Placeholder = ({ title }) => (
  <div className="p-8">
    <h1 className="text-2xl font-bold mb-4">{title}</h1>
    <p className="text-gray-400">This page is under construction.</p>
  </div>
);

function App() {
  return (
    <AuthProvider>
      <BrowserRouter>
        <Routes>
          {/* Public Auth Routes */}
          <Route path="/login" element={<Login />} />
          <Route path="/register" element={<Placeholder title="Register" />} />
          
          {/* Protected Routes inside App Shell */}
          <Route path="/" element={<ProtectedRoute><AppShell /></ProtectedRoute>}>
            <Route index element={<Navigate to="/dashboard" replace />} />
            <Route path="dashboard" element={<Home />} />
            
            {/* Student LMS Routes (User & Teacher only) */}
            <Route path="courses" element={<ProtectedRoute allowedRoles={['user', 'teacher']}><CourseCatalog /></ProtectedRoute>} />
            <Route path="courses/:courseId" element={<ProtectedRoute allowedRoles={['user', 'teacher']}><CourseDetail /></ProtectedRoute>} />
            <Route path="courses/:courseId/materials/:materialId" element={<ProtectedRoute allowedRoles={['user', 'teacher']}><Placeholder title="Material Viewer" /></ProtectedRoute>} />
            <Route path="courses/:courseId/quizzes/:quizId/attempt" element={<ProtectedRoute allowedRoles={['user', 'teacher']}><QuizAttempt /></ProtectedRoute>} />
            <Route path="courses/:courseId/assignments/:assignmentId" element={<ProtectedRoute allowedRoles={['user', 'teacher']}><AssignmentSubmit /></ProtectedRoute>} />
            
            <Route path="my-courses" element={<ProtectedRoute allowedRoles={['user', 'teacher']}><MyCourses /></ProtectedRoute>} />
            <Route path="my-assignments" element={<ProtectedRoute allowedRoles={['user', 'teacher']}><MyAssignments /></ProtectedRoute>} />
            <Route path="progress" element={<ProtectedRoute allowedRoles={['user', 'teacher']}><Progress /></ProtectedRoute>} />
            <Route path="certificates" element={<ProtectedRoute allowedRoles={['user', 'teacher']}><Certificates /></ProtectedRoute>} />
            
            {/* LMS Management Routes (Teacher only) */}
            <Route path="manage/courses" element={<ProtectedRoute allowedRoles={['teacher']}><CourseManager /></ProtectedRoute>} />
            <Route path="manage/courses/new" element={<ProtectedRoute allowedRoles={['teacher']}><CourseEditor /></ProtectedRoute>} />
            <Route path="manage/courses/:id/edit" element={<ProtectedRoute allowedRoles={['teacher']}><CourseEditor /></ProtectedRoute>} />
            <Route path="manage/submissions" element={<ProtectedRoute allowedRoles={['teacher']}><GradingCenter /></ProtectedRoute>} />
            
            {/* SOC Routes (Analyst & Admin) */}
            <Route path="soc/overview" element={<SocOverview />} />
            <Route path="analytics-dashboard" element={<ProtectedRoute requiredLevel={25}><AnalyticsDashboard /></ProtectedRoute>} />
            <Route path="soc/incidents" element={<SocIncidents />} />
            <Route path="soc/threats" element={<SocThreats />} />
            <Route path="soc/networking" element={<SocNetworking />} />
            <Route path="soc/endpoints" element={<SocEndpoints />} />
            <Route path="soc/compliance" element={<SocCompliance />} />
            <Route path="soc/dql-explorer" element={<ProtectedRoute requiredLevel={25}><DqlExplorer /></ProtectedRoute>} />
            <Route path="soc/ai" element={<Placeholder title="AI Assistant" />} />
            
            {/* Admin Routes */}
            <Route path="admin/users" element={<AdminUsers />} />
            <Route path="admin/accounts" element={<AdminAccounts />} />
            <Route path="admin/activity" element={<AdminActivity />} />
            
            {/* Catch-all */}
            <Route path="*" element={<Placeholder title="404 Not Found" />} />
          </Route>
        </Routes>
      </BrowserRouter>
    </AuthProvider>
  );
}

export default App;

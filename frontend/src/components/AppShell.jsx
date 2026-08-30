import { Outlet } from 'react-router-dom';
import Sidebar from './Sidebar';

const AppShell = () => {
  return (
    <div className="flex h-screen overflow-hidden bg-[var(--bg-color)]">
      <Sidebar />
      <main className="flex-1 overflow-y-auto relative z-0">
        <div className="absolute top-0 left-0 w-full h-[30vh] bg-gradient-to-b from-purple-900/10 to-transparent pointer-events-none"></div>
        <div className="h-16 border-b border-[#2a2a3a] bg-[var(--surface-color)]/80 backdrop-blur flex items-center px-6 sticky top-0 z-10">
          {/* Header area - could add breadcrumbs or global search here */}
          <div className="flex-1"></div>
          <div className="flex items-center space-x-4">
            <button className="text-gray-400 hover:text-white">
              <svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round"><path d="M6 8a6 6 0 0 1 12 0c0 7 3 9 3 9H3s3-2 3-9"></path><path d="M10.3 21a1.94 1.94 0 0 0 3.4 0"></path></svg>
            </button>
            <div className="w-8 h-8 bg-purple-600 border border-purple-400 flex items-center justify-center text-sm font-bold">
              U
            </div>
          </div>
        </div>
        <div className="p-6">
          <Outlet />
        </div>
      </main>
    </div>
  );
};

export default AppShell;

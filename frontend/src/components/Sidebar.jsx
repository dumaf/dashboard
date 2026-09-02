import React, { useState, useEffect } from 'react';
import { NavLink, useNavigate } from 'react-router-dom';
import { useAuth } from '../contexts/AuthContext';
import { 
  DndContext, 
  closestCenter,
  KeyboardSensor,
  PointerSensor,
  useSensor,
  useSensors,
} from '@dnd-kit/core';
import {
  arrayMove,
  SortableContext,
  sortableKeyboardCoordinates,
  verticalListSortingStrategy,
  useSortable
} from '@dnd-kit/sortable';
import { CSS } from '@dnd-kit/utilities';
import { 
  Home, BookOpen, Layers, CheckSquare, BarChart, Award, 
  Settings, Users, ShieldAlert, Activity, Shield, Server,
  Lock, Cpu, LogOut, User, Menu, GripVertical, Terminal
} from 'lucide-react';

const DEFAULT_SECTIONS = [
  {
    id: 'section-lms',
    title: 'LMS',
    minRoleLevel: 10,
    allowedRoles: ['user', 'teacher'],
    items: [
      { id: 'lms-catalog', path: '/courses', icon: <BookOpen size={18} />, label: 'Course Catalog' },
      { id: 'lms-mycourses', path: '/my-courses', icon: <Layers size={18} />, label: 'My Courses' },
      { id: 'lms-assignments', path: '/my-assignments', icon: <CheckSquare size={18} />, label: 'My Assignments' },
      { id: 'lms-progress', path: '/progress', icon: <BarChart size={18} />, label: 'Progress' },
      { id: 'lms-certs', path: '/certificates', icon: <Award size={18} />, label: 'Certificates' },
    ]
  },
  {
    id: 'section-management',
    title: 'MANAGEMENT',
    minRoleLevel: 40,
    allowedRoles: ['teacher'],
    items: [
      { id: 'mgmt-courses', path: '/manage/courses', icon: <Settings size={18} />, label: 'Course Manager' },
      { id: 'mgmt-grading', path: '/manage/submissions', icon: <CheckSquare size={18} />, label: 'Grading Center' },
    ]
  },
  {
    id: 'section-soc',
    title: 'SOC',
    minRoleLevel: 25,
    maxRoleLevel: 30, // Analyst
    items: [
      { id: 'soc-overview', path: '/soc/overview', icon: <Activity size={18} />, label: 'Overview' },
      { id: 'soc-dql', path: '/analytics-dashboard', icon: <Layers size={18} />, label: 'DQL Console' },
      { id: 'soc-dql-explorer', path: '/soc/dql-explorer', icon: <Terminal size={18} />, label: 'DQL Explorer' },
      { id: 'soc-incidents', path: '/soc/incidents', icon: <ShieldAlert size={18} />, label: 'Incidents' },
      { id: 'soc-threats', path: '/soc/threats', icon: <Shield size={18} />, label: 'Threats' },
      { id: 'soc-networking', path: '/soc/networking', icon: <Server size={18} />, label: 'Networking' },
      { id: 'soc-endpoints', path: '/soc/endpoints', icon: <Cpu size={18} />, label: 'Endpoints' },
      { id: 'soc-compliance', path: '/soc/compliance', icon: <Lock size={18} />, label: 'Compliance' },
    ]
  },
  {
    id: 'section-soc-admin',
    title: 'SOC',
    minRoleLevel: 50, // Admin/Superadmin
    items: [
      { id: 'soc-adm-overview', path: '/soc/overview', icon: <Activity size={18} />, label: 'Overview' },
      { id: 'soc-adm-dql', path: '/analytics-dashboard', icon: <Layers size={18} />, label: 'DQL Console' },
      { id: 'soc-adm-dql-explorer', path: '/soc/dql-explorer', icon: <Terminal size={18} />, label: 'DQL Explorer' },
      { id: 'soc-adm-incidents', path: '/soc/incidents', icon: <ShieldAlert size={18} />, label: 'Incidents' },
      { id: 'soc-adm-threats', path: '/soc/threats', icon: <Shield size={18} />, label: 'Threats' },
      { id: 'soc-adm-networking', path: '/soc/networking', icon: <Server size={18} />, label: 'Networking' },
      { id: 'soc-adm-endpoints', path: '/soc/endpoints', icon: <Cpu size={18} />, label: 'Endpoints' },
      { id: 'soc-adm-compliance', path: '/soc/compliance', icon: <Lock size={18} />, label: 'Compliance' },
      { id: 'soc-adm-ai', path: '/soc/ai', icon: <Activity size={18} />, label: 'AI Assistant' },
    ]
  },
  {
    id: 'section-admin',
    title: 'ADMIN',
    minRoleLevel: 50,
    items: [
      { id: 'admin-users', path: '/admin/users', icon: <Users size={18} />, label: 'Users' },
      { id: 'admin-accounts', path: '/admin/accounts', icon: <Shield size={18} />, label: 'Accounts' },
      { id: 'admin-activity', path: '/admin/activity', icon: <Activity size={18} />, label: 'Activity Logs' },
    ]
  }
];

const SortableNavItem = ({ item, isCollapsed }) => {
  const {
    attributes,
    listeners,
    setNodeRef,
    transform,
    transition,
    isDragging
  } = useSortable({ id: item.id });

  const style = {
    transform: CSS.Transform.toString(transform),
    transition,
    opacity: isDragging ? 0.4 : 1,
    zIndex: isDragging ? 10 : 1,
    position: 'relative'
  };

  return (
    <div ref={setNodeRef} style={style} className="mb-1">
      <NavLink
        to={item.path}
        className={({ isActive }) =>
          `flex items-center px-3 py-2 text-sm transition-colors group ${
            isActive 
              ? 'bg-purple-900/30 text-purple-400 border-l-2 border-purple-500 pl-[10px]' 
              : 'text-gray-400 hover:text-white hover:bg-[#1a1a24] border-l-2 border-transparent pl-[10px]'
          }`
        }
        title={isCollapsed ? item.label : undefined}
      >
        <span className="mr-3">{item.icon}</span>
        {!isCollapsed && (
          <>
            <span className="flex-1 whitespace-nowrap">{item.label}</span>
            <div 
              {...attributes} 
              {...listeners} 
              className="opacity-0 group-hover:opacity-100 cursor-grab active:cursor-grabbing p-1 text-gray-500 hover:text-gray-300"
            >
              <GripVertical size={14} />
            </div>
          </>
        )}
      </NavLink>
    </div>
  );
};

const Sidebar = () => {
  const { user, logout } = useAuth();
  const navigate = useNavigate();
  const [isCollapsed, setIsCollapsed] = useState(false);
  const [sections, setSections] = useState([]);

  // Filter sections based on user role
  useEffect(() => {
    if (user) {
      // Load saved order from localStorage if exists
      const savedOrder = localStorage.getItem(`sidebar-order-${user.id}`);
      
      const filteredSections = DEFAULT_SECTIONS.filter(section => {
        if (user.role_level < section.minRoleLevel) return false;
        if (section.maxRoleLevel && user.role_level > section.maxRoleLevel) return false;
        if (section.allowedRoles && !section.allowedRoles.includes(user.role)) return false;
        return true;
      });

      if (savedOrder) {
        try {
          const parsedOrder = JSON.parse(savedOrder);
          // Reorder items within sections based on saved order
          const orderedSections = filteredSections.map(section => {
            if (parsedOrder[section.id]) {
              const savedItemIds = parsedOrder[section.id];
              const newItems = [];
              
              // Add saved items in order
              savedItemIds.forEach(id => {
                const item = section.items.find(i => i.id === id);
                if (item) newItems.push(item);
              });
              
              // Add any new items not in saved order
              section.items.forEach(item => {
                if (!savedItemIds.includes(item.id)) newItems.push(item);
              });
              
              return { ...section, items: newItems };
            }
            return section;
          });
          setSections(orderedSections);
          return;
        } catch (e) {
          console.error("Error parsing sidebar order", e);
        }
      }
      
      setSections(filteredSections);
    }
  }, [user]);

  const sensors = useSensors(
    useSensor(PointerSensor, {
      activationConstraint: {
        distance: 5,
      },
    }),
    useSensor(KeyboardSensor, {
      coordinateGetter: sortableKeyboardCoordinates,
    })
  );

  const handleDragEnd = (event, sectionId) => {
    const { active, over } = event;
    
    if (active.id !== over?.id) {
      setSections((prev) => {
        const newSections = [...prev];
        const sectionIndex = newSections.findIndex(s => s.id === sectionId);
        
        if (sectionIndex !== -1) {
          const items = [...newSections[sectionIndex].items];
          const oldIndex = items.findIndex((i) => i.id === active.id);
          const newIndex = items.findIndex((i) => i.id === over.id);
          
          newSections[sectionIndex] = {
            ...newSections[sectionIndex],
            items: arrayMove(items, oldIndex, newIndex),
          };
          
          // Save to localStorage
          if (user) {
            const orderToSave = {};
            newSections.forEach(s => {
              orderToSave[s.id] = s.items.map(i => i.id);
            });
            localStorage.setItem(`sidebar-order-${user.id}`, JSON.stringify(orderToSave));
          }
        }
        
        return newSections;
      });
    }
  };

  const handleLogout = () => {
    logout();
    navigate('/login');
  };

  return (
    <div 
      className={`h-full bg-[var(--surface-color)] border-r border-[#2a2a3a] flex flex-col transition-all duration-300 z-20 ${
        isCollapsed ? 'w-[72px]' : 'w-[280px]'
      }`}
    >
      {/* Header */}
      <div className="h-16 flex items-center justify-between px-4 border-b border-[#2a2a3a]">
        <div className="flex items-center overflow-hidden">
          <div className="w-8 h-8 bg-purple-600 flex items-center justify-center font-bold text-white flex-shrink-0">
            PD
          </div>
          {!isCollapsed && (
            <div className="ml-3 font-semibold tracking-tight whitespace-nowrap">
              Purple Dashboard
            </div>
          )}
        </div>
        <button 
          onClick={() => setIsCollapsed(!isCollapsed)}
          className="text-gray-400 hover:text-white p-1"
        >
          <Menu size={18} />
        </button>
      </div>

      {/* Main Navigation */}
      <div className="flex-1 overflow-y-auto py-4 scrollbar-hide">
        {/* Home Link (Fixed) */}
        <div className="px-2 mb-6">
          <NavLink
            to="/dashboard"
            className={({ isActive }) =>
              `flex items-center px-3 py-2 text-sm transition-colors ${
                isActive 
                  ? 'bg-purple-900/30 text-purple-400 border-l-2 border-purple-500 pl-[10px]' 
                  : 'text-gray-400 hover:text-white hover:bg-[#1a1a24] border-l-2 border-transparent pl-[10px]'
              }`
            }
            title={isCollapsed ? "Home" : undefined}
          >
            <Home size={18} className="mr-3 flex-shrink-0" />
            {!isCollapsed && <span>Home</span>}
          </NavLink>
        </div>

        {/* Dynamic Sections with Drag and Drop */}
        {sections.map(section => (
          <div key={section.id} className="mb-6 px-2">
            {!isCollapsed && (
              <h3 className="px-3 text-xs font-semibold text-gray-500 mb-2 uppercase tracking-wider">
                {section.title}
              </h3>
            )}
            
            <DndContext 
              sensors={sensors}
              collisionDetection={closestCenter}
              onDragEnd={(e) => handleDragEnd(e, section.id)}
            >
              <SortableContext 
                items={section.items.map(i => i.id)}
                strategy={verticalListSortingStrategy}
              >
                {section.items.map(item => (
                  <SortableNavItem 
                    key={item.id} 
                    item={item} 
                    isCollapsed={isCollapsed} 
                  />
                ))}
              </SortableContext>
            </DndContext>
          </div>
        ))}
      </div>

      {/* Footer / Profile */}
      <div className="border-t border-[#2a2a3a] p-2 bg-[#0d0d12]">
        <NavLink
          to="/profile"
          className="flex items-center px-3 py-2 text-sm text-gray-400 hover:text-white hover:bg-[#1a1a24] transition-colors"
          title={isCollapsed ? "Profile" : undefined}
        >
          <User size={18} className="mr-3 flex-shrink-0" />
          {!isCollapsed && <span>Profile</span>}
        </NavLink>
        <button
          onClick={handleLogout}
          className="w-full flex items-center px-3 py-2 text-sm text-gray-400 hover:text-red-400 hover:bg-red-900/20 transition-colors text-left"
          title={isCollapsed ? "Logout" : undefined}
        >
          <LogOut size={18} className="mr-3 flex-shrink-0" />
          {!isCollapsed && <span>Logout</span>}
        </button>
      </div>
    </div>
  );
};

export default Sidebar;

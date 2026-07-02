'use client';

import React from 'react';
import Link from 'next/link';
import { usePathname } from 'next/navigation';
import { 
  LayoutDashboard, 
  Briefcase, 
  UploadCloud, 
  FileText, 
  TrendingUp, 
  Settings, 
  BrainCircuit, 
  HelpCircle,
  LogOut,
  FolderOpen
} from 'lucide-react';

interface SidebarProps {
  className?: string;
}

export default function Sidebar({ className = "" }: SidebarProps) {
  const pathname = usePathname();

  const menuItems = [
    { name: 'Dashboard', path: '/dashboard', icon: LayoutDashboard },
    { name: 'Jobs', path: '/jobs', icon: Briefcase },
    { name: 'Upload Job Description', path: '/jobs/upload', icon: UploadCloud },
    { name: 'Resumes', path: '/resumes', icon: FileText },
    { name: 'Upload Resumes', path: '/resumes/upload', icon: FolderOpen },
    { name: 'Analytics', path: '/analytics', icon: TrendingUp },
    { name: 'Settings', path: '/settings', icon: Settings },
  ];

  return (
    <aside className={`w-64 h-screen border-r border-border glass flex flex-col justify-between py-6 px-4 shrink-0 z-10 ${className}`}>
      <div className="flex flex-col gap-8">
        {/* Brand Logo */}
        <Link href="/" className="flex items-center gap-3 px-2">
          <div className="p-2 bg-primary rounded-lg text-white shadow-lg shadow-primary/20">
            <BrainCircuit className="w-6 h-6 animate-pulse-slow" />
          </div>
          <div className="flex flex-col">
            <span className="font-bold text-lg tracking-tight">TalentMind AI</span>
            <span className="text-[10px] text-gray-500 font-medium tracking-wide uppercase">Recruiter Platform</span>
          </div>
        </Link>

        {/* Navigation Items */}
        <nav className="flex flex-col gap-1">
          {menuItems.map((item) => {
            const Icon = item.icon;
            const isActive = pathname === item.path || (item.path !== '/' && pathname?.startsWith(item.path));
            return (
              <Link 
                key={item.name} 
                href={item.path}
                className={`flex items-center gap-3 px-3 py-2.5 rounded-lg text-sm font-medium transition-all ${
                  isActive 
                    ? 'bg-primary text-white shadow-lg shadow-primary/10' 
                    : 'text-gray-500 dark:text-gray-400 hover:bg-gray-100 dark:hover:bg-white/5 hover:text-foreground'
                }`}
              >
                <Icon className="w-5 h-5 shrink-0" />
                <span>{item.name}</span>
              </Link>
            );
          })}
        </nav>
      </div>

      {/* Footer Info */}
      <div className="flex flex-col gap-4 border-t border-border pt-4 px-2">
        <div className="flex items-center gap-3">
          <div className="w-8 h-8 rounded-full bg-gradient-to-tr from-accent-indigo to-accent-violet flex items-center justify-center text-white font-bold text-xs">
            HR
          </div>
          <div className="flex flex-col">
            <span className="font-semibold text-sm">Recruiter Demo</span>
            <span className="text-xs text-gray-500">Administrator</span>
          </div>
        </div>
        <Link 
          href="/" 
          className="flex items-center gap-3 px-3 py-2 rounded-lg text-sm text-red-500 hover:bg-red-500/10 transition-all font-medium"
        >
          <LogOut className="w-5 h-5" />
          <span>Exit Platform</span>
        </Link>
      </div>
    </aside>
  );
}

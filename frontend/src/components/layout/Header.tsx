'use client';

import React, { useState } from 'react';
import { useRouter } from 'next/navigation';
import { Sun, Moon, Bell, Search, BrainCircuit } from 'lucide-react';
import { useTheme } from './ThemeContext';

export default function Header() {
  const { theme, toggleTheme } = useTheme();
  const [searchQuery, setSearchQuery] = useState('');
  const router = useRouter();

  const handleSearchSubmit = (e: React.FormEvent) => {
    e.preventDefault();
    if (searchQuery.trim()) {
      // Navigate to dashboard with search param
      router.push(`/dashboard?search=${encodeURIComponent(searchQuery)}`);
    }
  };

  return (
    <header className="h-16 border-b border-border glass flex items-center justify-between px-8 sticky top-0 z-20">
      {/* Search Bar */}
      <form onSubmit={handleSearchSubmit} className="relative w-96">
        <input
          type="text"
          placeholder="Semantic Search (e.g. 'Senior ML Engineer with NLP')"
          value={searchQuery}
          onChange={(e) => setSearchQuery(e.target.value)}
          className="w-full bg-gray-100 dark:bg-white/5 border border-border rounded-full pl-10 pr-4 py-2 text-sm focus:outline-none focus:ring-1 focus:ring-primary focus:border-primary transition-all"
        />
        <Search className="w-4 h-4 text-gray-400 absolute left-3.5 top-1/2 transform -translate-y-1/2" />
      </form>

      {/* Action Controls */}
      <div className="flex items-center gap-4">
        {/* Quick info */}
        <div className="hidden md:flex items-center gap-2 bg-primary/10 border border-primary/20 text-primary text-xs px-3 py-1.5 rounded-full font-medium">
          <BrainCircuit className="w-3.5 h-3.5" />
          <span>POC Engine: Active (FAISS/bge-small)</span>
        </div>

        {/* Theme Toggle */}
        <button
          onClick={toggleTheme}
          className="p-2 text-gray-500 hover:text-foreground dark:text-gray-400 dark:hover:text-white rounded-lg hover:bg-gray-100 dark:hover:bg-white/5 transition-all"
          title={theme === 'dark' ? 'Switch to Light Mode' : 'Switch to Dark Mode'}
        >
          {theme === 'dark' ? <Sun className="w-5 h-5" /> : <Moon className="w-5 h-5" />}
        </button>

        {/* Notifications */}
        <button
          className="p-2 text-gray-500 hover:text-foreground dark:text-gray-400 dark:hover:text-white rounded-lg hover:bg-gray-100 dark:hover:bg-white/5 transition-all relative"
          title="Notifications"
        >
          <Bell className="w-5 h-5" />
          <span className="absolute w-2 h-2 bg-primary rounded-full top-2 right-2 border border-background"></span>
        </button>

        {/* Profile Avatar */}
        <div className="h-8 w-px bg-border"></div>
        <div className="flex items-center gap-2">
          <div className="text-right hidden sm:flex flex-col">
            <span className="text-xs font-semibold">HR Manager</span>
            <span className="text-[10px] text-gray-400">Demo User</span>
          </div>
          <div className="h-8 w-8 rounded-full bg-primary flex items-center justify-center text-white font-bold text-sm">
            H
          </div>
        </div>
      </div>
    </header>
  );
}

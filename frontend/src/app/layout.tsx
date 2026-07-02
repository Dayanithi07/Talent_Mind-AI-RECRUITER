'use client';

import React from 'react';
import { usePathname } from 'next/navigation';
import { ThemeProvider } from '@/components/layout/ThemeContext';
import Sidebar from '@/components/layout/Sidebar';
import Header from '@/components/layout/Header';
import '@/app/globals.css';

export default function RootLayout({
  children,
}: {
  children: React.ReactNode;
}) {
  const pathname = usePathname();
  const isLandingPage = pathname === '/';

  return (
    <html lang="en" className="dark">
      <head>
        <title>TalentMind AI Recruiter</title>
        <meta name="description" content="Next Generation AI Recruitment Intelligence Platform" />
        <link rel="preconnect" href="https://fonts.googleapis.com" />
        <link rel="preconnect" href="https://fonts.gstatic.com" crossOrigin="anonymous" />
        <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap" rel="stylesheet" />
      </head>
      <body>
        <ThemeProvider>
          {isLandingPage ? (
            // Full width landing page layout
            <div className="min-h-screen bg-background text-foreground">
              {children}
            </div>
          ) : (
            // Standard Recruiter Platform layout
            <div className="flex h-screen w-screen overflow-hidden bg-background text-foreground">
              <Sidebar />
              <div className="flex flex-col flex-grow overflow-hidden">
                <Header />
                <main className="flex-1 overflow-y-auto p-8 relative">
                  {children}
                </main>
              </div>
            </div>
          )}
        </ThemeProvider>
      </body>
    </html>
  );
}

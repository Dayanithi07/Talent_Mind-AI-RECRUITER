'use client';

import React from 'react';
import Link from 'next/link';
import { motion } from 'framer-motion';
import { 
  BrainCircuit, 
  ArrowRight, 
  Search, 
  Sliders, 
  TrendingUp, 
  Cpu, 
  Layers, 
  FileText,
  HelpCircle,
  MessageSquare
} from 'lucide-react';

export default function LandingPage() {
  const containerVariants = {
    hidden: { opacity: 0 },
    visible: {
      opacity: 1,
      transition: { staggerChildren: 0.15 }
    }
  };

  const itemVariants = {
    hidden: { y: 30, opacity: 0 },
    visible: {
      y: 0,
      opacity: 1,
      transition: { duration: 0.6, ease: "easeOut" }
    }
  };

  return (
    <div className="relative min-h-screen flex flex-col justify-between overflow-hidden bg-background">
      {/* Decorative Blur Backdrops */}
      <div className="absolute top-[-10%] left-[-10%] w-[50%] h-[50%] rounded-full bg-primary/10 blur-[120px] pointer-events-none"></div>
      <div className="absolute bottom-[-10%] right-[-10%] w-[50%] h-[50%] rounded-full bg-accent-violet/10 blur-[120px] pointer-events-none"></div>

      {/* Header navbar */}
      <header className="w-full h-20 border-b border-border glass flex items-center justify-between px-8 md:px-16 z-10">
        <div className="flex items-center gap-3">
          <div className="p-2 bg-primary rounded-lg text-white shadow-lg shadow-primary/20">
            <BrainCircuit className="w-6 h-6" />
          </div>
          <span className="font-bold text-xl tracking-tight">TalentMind AI</span>
        </div>
        <div className="flex items-center gap-6">
          <Link href="/dashboard" className="text-sm font-medium text-gray-400 hover:text-white transition-colors">
            Platform Demo
          </Link>
          <Link href="/dashboard" className="flex items-center gap-2 bg-primary hover:bg-primary-hover px-4 py-2 rounded-full text-sm font-semibold text-white shadow-lg shadow-primary/25 transition-all">
            <span>Launch Dashboard</span>
            <ArrowRight className="w-4 h-4" />
          </Link>
        </div>
      </header>

      {/* Hero Section */}
      <main className="max-w-7xl mx-auto px-8 md:px-16 py-12 md:py-20 flex flex-col items-center text-center gap-12 z-10 flex-grow">
        <motion.div 
          className="flex flex-col gap-6 max-w-4xl"
          initial="hidden"
          animate="visible"
          variants={containerVariants}
        >
          <motion.div 
            variants={itemVariants} 
            className="mx-auto flex items-center gap-2 bg-primary/10 border border-primary/20 text-primary text-xs px-4 py-1.5 rounded-full font-semibold tracking-wider uppercase"
          >
            <Cpu className="w-3.5 h-3.5" />
            <span>Next-Gen AI Recruitment Intelligence</span>
          </motion.div>

          <motion.h1 
            variants={itemVariants}
            className="text-4xl md:text-6xl font-extrabold tracking-tight leading-[1.1] text-white"
          >
            Hire Like an Expert Recruiter, <br />
            Powered by <span className="gradient-text">Explainable AI</span>
          </motion.h1>

          <motion.p 
            variants={itemVariants}
            className="text-lg md:text-xl text-gray-400 max-w-2xl mx-auto"
          >
            TalentMind AI goes beyond keyword matching. It understands jobs and resumes semantically, ranks candidates, and outputs recruiter-ready, explainable shortlists.
          </motion.p>

          <motion.div 
            variants={itemVariants}
            className="flex flex-wrap items-center justify-center gap-4 mt-4"
          >
            <Link href="/dashboard" className="flex items-center gap-2 bg-primary hover:bg-primary-hover px-6 py-3 rounded-full text-base font-bold text-white shadow-lg shadow-primary/25 transition-all">
              <span>Start Recruiting Now</span>
              <ArrowRight className="w-5 h-5" />
            </Link>
            <Link href="/jobs/upload" className="bg-white/5 hover:bg-white/10 border border-border px-6 py-3 rounded-full text-base font-semibold text-gray-300 hover:text-white transition-all">
              Upload Job Description
            </Link>
          </motion.div>
        </motion.div>

        {/* Feature Cards Grid */}
        <motion.div 
          className="grid grid-cols-1 md:grid-cols-3 gap-6 w-full mt-8"
          initial={{ opacity: 0, y: 40 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ delay: 0.6, duration: 0.8 }}
        >
          <div className="glass p-8 rounded-xl flex flex-col gap-4 text-left border border-border group hover:border-primary/30 transition-all">
            <div className="p-3 bg-accent-indigo/10 rounded-lg text-accent-indigo w-fit">
              <Search className="w-6 h-6" />
            </div>
            <h3 className="font-bold text-lg text-white">Semantic Search</h3>
            <p className="text-sm text-gray-400">
              Query resumes with natural language. Finds candidates based on semantic context, conceptual understanding, and skills rather than simple text keywords.
            </p>
          </div>

          <div className="glass p-8 rounded-xl flex flex-col gap-4 text-left border border-border group hover:border-primary/30 transition-all">
            <div className="p-3 bg-accent-violet/10 rounded-lg text-accent-violet w-fit">
              <Sliders className="w-6 h-6" />
            </div>
            <h3 className="font-bold text-lg text-white">Weighted 3-Stage Pipeline</h3>
            <p className="text-sm text-gray-400">
              Combines FAISS vector retrieval, cross-encoder reranking, and a 7-factor linear score engine for unparalleled ranking accuracy.
            </p>
          </div>

          <div className="glass p-8 rounded-xl flex flex-col gap-4 text-left border border-border group hover:border-primary/30 transition-all">
            <div className="p-3 bg-accent-emerald/10 rounded-lg text-accent-emerald w-fit">
              <BrainCircuit className="w-6 h-6" />
            </div>
            <h3 className="font-bold text-lg text-white">Explainable Insights</h3>
            <p className="text-sm text-gray-400">
              Understand the "why" behind every score. Generates clear reports detailing strengths, weaknesses, gaps, and custom interview questions.
            </p>
          </div>
        </motion.div>

        {/* Diagram Flow section */}
        <div className="w-full glass p-8 md:p-12 rounded-xl mt-12 border border-border text-left flex flex-col gap-8">
          <div>
            <h2 className="text-2xl font-bold text-white mb-2">TalentMind Multi-Stage AI Pipeline</h2>
            <p className="text-sm text-gray-400">Our engine uses a multi-tier matching and explanation sequence similar to leading enterprise recruiters.</p>
          </div>
          
          <div className="grid grid-cols-1 md:grid-cols-5 gap-4 items-center justify-between text-center">
            <div className="glass p-4 rounded-lg flex flex-col gap-2 items-center">
              <div className="w-8 h-8 rounded-full bg-primary/20 text-primary flex items-center justify-center font-bold text-sm">1</div>
              <span className="text-sm font-semibold text-white">Job Understanding</span>
              <span className="text-[10px] text-gray-500">LLM structured requirements extraction</span>
            </div>
            <div className="hidden md:block text-gray-500 font-bold">→</div>
            <div className="glass p-4 rounded-lg flex flex-col gap-2 items-center">
              <div className="w-8 h-8 rounded-full bg-accent-indigo/20 text-accent-indigo flex items-center justify-center font-bold text-sm">2</div>
              <span className="text-sm font-semibold text-white">FAISS Search</span>
              <span className="text-[10px] text-gray-500">Semantic vector match retrieves top 50</span>
            </div>
            <div className="hidden md:block text-gray-500 font-bold">→</div>
            <div className="glass p-4 rounded-lg flex flex-col gap-2 items-center">
              <div className="w-8 h-8 rounded-full bg-accent-violet/20 text-accent-violet flex items-center justify-center font-bold text-sm">3</div>
              <span className="text-sm font-semibold text-white">Cross-Encoder</span>
              <span className="text-[10px] text-gray-500">Intense query-document re-ranking</span>
            </div>
          </div>
        </div>
      </main>

      {/* Footer */}
      <footer className="w-full border-t border-border py-8 text-center text-xs text-gray-500 glass z-10">
        <p>© 2026 TalentMind AI Recruiter. Built for Demonstration. Fully Functional POC.</p>
      </footer>
    </div>
  );
}

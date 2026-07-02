'use client';

import React, { useEffect, useState } from 'react';
import Link from 'next/link';
import { Briefcase, MapPin, Calendar, Users, ArrowRight, Sparkles, Plus } from 'lucide-react';
import { jobsApi } from '@/lib/api';

export default function JobsPage() {
  const [jobs, setJobs] = useState<any[]>([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetchJobs();
  }, []);

  const fetchJobs = async () => {
    try {
      const data = await jobsApi.list();
      setJobs(data || []);
    } catch (e) {
      console.error(e);
      // Mock fallback
      setJobs([
        { id: 1, title: 'Senior Machine Learning Engineer', department: 'AI Platform', skills: ['Python', 'PyTorch', 'AWS', 'Docker'], experience_years: 5, location: 'San Francisco, CA', created_at: new Date().toISOString() },
        { id: 2, title: 'Frontend Developer', department: 'Core UI Team', skills: ['React', 'Next.js', 'TypeScript', 'TailwindCSS'], experience_years: 3, location: 'Remote', created_at: new Date().toISOString() },
        { id: 3, title: 'Senior Full Stack Engineer', department: 'Growth Team', skills: ['Python', 'React', 'FastAPI', 'PostgreSQL'], experience_years: 5, location: 'New York, NY', created_at: new Date().toISOString() }
      ]);
    } finally {
      setLoading(false);
    }
  };

  if (loading) {
    return (
      <div className="flex flex-col items-center justify-center min-h-[60vh] gap-4">
        <div className="w-12 h-12 rounded-full border-4 border-primary/20 border-t-primary animate-spin"></div>
        <span className="text-sm text-gray-500">Loading Job Descriptions...</span>
      </div>
    );
  }

  return (
    <div className="flex flex-col gap-8 max-w-7xl mx-auto">
      <div className="flex justify-between items-center">
        <div>
          <h1 className="text-3xl font-extrabold tracking-tight">Job Requirements</h1>
          <p className="text-sm text-gray-500 mt-1">Upload and manage job postings and check candidate matches.</p>
        </div>
        <Link href="/jobs/upload" className="flex items-center gap-2 bg-primary hover:bg-primary-hover px-4 py-2.5 rounded-lg text-sm font-semibold text-white transition-all shadow-md">
          <Plus className="w-4 h-4" />
          <span>New Job Description</span>
        </Link>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
        {jobs.map((job) => (
          <div key={job.id} className="glass p-6 rounded-xl border border-border flex flex-col justify-between hover:border-primary/20 transition-all group relative">
            <div className="flex flex-col gap-4">
              {/* Card Title info */}
              <div className="flex flex-col gap-1">
                <div className="flex justify-between items-start gap-2">
                  <span className="font-bold text-base group-hover:text-primary transition-colors text-white">{job.title}</span>
                </div>
                <span className="text-xs text-gray-500 font-medium">{job.department}</span>
              </div>

              {/* Specs */}
              <div className="flex flex-col gap-2 border-t border-border pt-4">
                <div className="flex items-center gap-2 text-xs text-gray-400">
                  <MapPin className="w-3.5 h-3.5" />
                  <span>{job.location || 'Remote'}</span>
                </div>
                <div className="flex items-center gap-2 text-xs text-gray-400">
                  <Calendar className="w-3.5 h-3.5" />
                  <span>{job.experience_years}+ years experience</span>
                </div>
              </div>

              {/* Core technical skills parsed */}
              {job.skills && job.skills.length > 0 && (
                <div className="flex flex-col gap-2">
                  <span className="text-[10px] text-gray-500 font-bold uppercase tracking-wider">Required Skills</span>
                  <div className="flex flex-wrap gap-1">
                    {job.skills.slice(0, 5).map((skill: string) => (
                      <span key={skill} className="text-[10px] bg-white/5 border border-white/5 px-2 py-0.5 rounded uppercase font-semibold text-gray-300">
                        {skill}
                      </span>
                    ))}
                    {job.skills.length > 5 && (
                      <span className="text-[10px] bg-primary/10 text-primary border border-primary/20 px-2 py-0.5 rounded font-bold">
                        +{job.skills.length - 5} more
                      </span>
                    )}
                  </div>
                </div>
              )}
            </div>

            {/* Action buttons */}
            <div className="flex items-center gap-2 mt-6 pt-4 border-t border-border">
              <Link href={`/ranking/${job.id}`} className="flex items-center justify-center gap-1.5 bg-primary hover:bg-primary-hover px-4 py-2 rounded-lg text-xs font-bold text-white transition-all w-full text-center shadow-md">
                <Sparkles className="w-3.5 h-3.5" />
                <span>Rank Shortlist</span>
                <ArrowRight className="w-3.5 h-3.5" />
              </Link>
            </div>
          </div>
        ))}
      </div>
    </div>
  );
}

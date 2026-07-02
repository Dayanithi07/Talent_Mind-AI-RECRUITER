'use client';

import React, { useEffect, useState } from 'react';
import Link from 'next/link';
import { Users, FileText, Search, ExternalLink, ArrowRight, Upload } from 'lucide-react';
import { candidatesApi } from '@/lib/api';

export default function ResumesPage() {
  const [candidates, setCandidates] = useState<any[]>([]);
  const [filteredCandidates, setFilteredCandidates] = useState<any[]>([]);
  const [searchTerm, setSearchTerm] = useState('');
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetchCandidates();
  }, []);

  useEffect(() => {
    const term = searchTerm.toLowerCase();
    const filtered = candidates.filter(
      (c) =>
        `${c.first_name} ${c.last_name}`.toLowerCase().includes(term) ||
        c.email.toLowerCase().includes(term) ||
        c.top_skills?.some((s: string) => s.toLowerCase().includes(term))
    );
    setFilteredCandidates(filtered);
  }, [searchTerm, candidates]);

  const fetchCandidates = async () => {
    try {
      const data = await candidatesApi.list();
      setCandidates(data || []);
      setFilteredCandidates(data || []);
    } catch (e) {
      console.error(e);
      // Mocks
      const mockData = [
        { id: 1, first_name: 'Aarav', last_name: 'Sharma', email: 'aarav.sharma@example.com', phone: '555-0101', location: 'San Francisco, CA', top_skills: ['Python', 'PyTorch', 'AWS', 'Docker'], overall_experience_years: 6 },
        { id: 2, first_name: 'Priya', last_name: 'Patel', email: 'priya.patel@example.com', phone: '555-0102', location: 'Seattle, WA', top_skills: ['AWS', 'Terraform', 'Kubernetes'], overall_experience_years: 4 },
        { id: 3, first_name: 'Vikram', last_name: 'Rao', email: 'vikram.rao@example.com', phone: '555-0103', location: 'New York, NY', top_skills: ['Python', 'React', 'FastAPI', 'PostgreSQL'], overall_experience_years: 7 }
      ];
      setCandidates(mockData);
      setFilteredCandidates(mockData);
    } finally {
      setLoading(false);
    }
  };

  if (loading) {
    return (
      <div className="flex flex-col items-center justify-center min-h-[60vh] gap-4">
        <div className="w-12 h-12 rounded-full border-4 border-primary/20 border-t-primary animate-spin"></div>
        <span className="text-sm text-gray-500">Loading candidate profiles...</span>
      </div>
    );
  }

  return (
    <div className="flex flex-col gap-8 max-w-7xl mx-auto">
      <div className="flex justify-between items-center flex-wrap gap-4">
        <div>
          <h1 className="text-3xl font-extrabold tracking-tight">Candidate Profiles</h1>
          <p className="text-sm text-gray-500 mt-1">Review, filter and inspect candidate profiles registered in FAISS index.</p>
        </div>
        <Link href="/resumes/upload" className="flex items-center gap-2 bg-primary hover:bg-primary-hover px-4 py-2.5 rounded-lg text-sm font-semibold text-white transition-all shadow-md">
          <Upload className="w-4 h-4" />
          <span>Upload Resumes</span>
        </Link>
      </div>

      {/* Filter and search */}
      <div className="flex items-center relative w-full md:w-96">
        <input
          type="text"
          placeholder="Filter candidates by name, email, or skill..."
          value={searchTerm}
          onChange={(e) => setSearchTerm(e.target.value)}
          className="w-full bg-white/5 border border-border rounded-lg pl-10 pr-4 py-2.5 text-sm focus:outline-none focus:ring-1 focus:ring-primary focus:border-primary"
        />
        <Search className="w-4 h-4 text-gray-400 absolute left-3.5 top-1/2 transform -translate-y-1/2" />
      </div>

      {/* List */}
      <div className="glass rounded-xl border border-border overflow-hidden">
        <div className="overflow-x-auto">
          <table className="w-full text-left border-collapse">
            <thead>
              <tr className="border-b border-border bg-white/5 text-gray-400 text-xs font-bold uppercase tracking-wider">
                <th className="p-4 pl-6">Candidate Name</th>
                <th className="p-4">Contact Info</th>
                <th className="p-4">Location</th>
                <th className="p-4 text-center">Experience</th>
                <th className="p-4">Primary Skills</th>
                <th className="p-4 pr-6 text-right">Actions</th>
              </tr>
            </thead>
            <tbody className="divide-y divide-border text-sm">
              {filteredCandidates.map((cand) => (
                <tr key={cand.id} className="hover:bg-white/5 transition-all">
                  <td className="p-4 pl-6 font-bold text-white">
                    {cand.first_name} {cand.last_name}
                  </td>
                  <td className="p-4 flex flex-col gap-0.5 text-gray-400 text-xs">
                    <span>{cand.email}</span>
                    <span>{cand.phone}</span>
                  </td>
                  <td className="p-4 text-gray-400">{cand.location || 'Remote'}</td>
                  <td className="p-4 text-center font-semibold text-white">
                    {cand.overall_experience_years} years
                  </td>
                  <td className="p-4">
                    <div className="flex flex-wrap gap-1">
                      {cand.top_skills?.slice(0, 4).map((s: string) => (
                        <span key={s} className="text-[10px] bg-white/5 border border-white/5 px-2.5 py-0.5 rounded-full uppercase font-bold text-gray-300">
                          {s}
                        </span>
                      ))}
                    </div>
                  </td>
                  <td className="p-4 pr-6 text-right">
                    <Link href={`/candidates/${cand.id}`} className="inline-flex items-center gap-1 bg-white/5 hover:bg-white/10 border border-border px-3.5 py-1.5 rounded-lg text-xs font-semibold text-gray-300 hover:text-white transition-all">
                      <span>View Profile</span>
                      <ExternalLink className="w-3.5 h-3.5" />
                    </Link>
                  </td>
                </tr>
              ))}

              {filteredCandidates.length === 0 && (
                <tr>
                  <td colSpan={6} className="p-8 text-center text-sm text-gray-500">
                    No candidates found. Try adjusting your search query or uploading candidates.
                  </td>
                </tr>
              )}
            </tbody>
          </table>
        </div>
      </div>
    </div>
  );
}

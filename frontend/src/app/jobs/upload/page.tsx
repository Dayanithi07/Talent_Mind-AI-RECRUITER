'use client';

import React, { useState } from 'react';
import { useRouter } from 'next/navigation';
import { UploadCloud, FileText, Sparkles, ArrowRight, Briefcase } from 'lucide-react';
import { jobsApi } from '@/lib/api';

export default function UploadJob() {
  const router = useRouter();
  const [title, setTitle] = useState('');
  const [department, setDepartment] = useState('');
  const [description, setDescription] = useState('');
  const [file, setFile] = useState<File | null>(null);
  const [uploadMode, setUploadMode] = useState<'text' | 'file'>('text');
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setError('');

    if (!title.trim()) {
      setError('Job Title is required');
      return;
    }

    if (uploadMode === 'text' && !description.trim()) {
      setError('Job Description text is required');
      return;
    }

    if (uploadMode === 'file' && !file) {
      setError('Please upload a job description file');
      return;
    }

    setLoading(true);
    try {
      let result;
      if (uploadMode === 'text') {
        result = await jobsApi.create({
          title,
          department: department || undefined,
          description
        });
      } else {
        const formData = new FormData();
        formData.append('title', title);
        if (department) formData.append('department', department);
        formData.append('file', file!);
        result = await jobsApi.upload(formData);
      }
      
      // Navigate to the newly generated shortlist ranking!
      router.push(`/ranking/${result.id}`);
    } catch (err: any) {
      console.error(err);
      setError(err.response?.data?.detail || 'Failed to process job description. Please check your connection or file format.');
    } finally {
      setLoading(false);
    }
  };

  const handleFileChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    if (e.target.files && e.target.files[0]) {
      setFile(e.target.files[0]);
    }
  };

  return (
    <div className="max-w-4xl mx-auto flex flex-col gap-8">
      <div>
        <h1 className="text-3xl font-extrabold tracking-tight">Upload Job Description</h1>
        <p className="text-sm text-gray-500 mt-1">Submit a job requirement. Our AI will extract key technologies, soft skills, and experience years.</p>
      </div>

      <div className="glass p-8 rounded-xl border border-border">
        <form onSubmit={handleSubmit} className="flex flex-col gap-6">
          {error && (
            <div className="p-4 bg-red-500/10 border border-red-500/20 text-red-500 text-sm rounded-lg">
              {error}
            </div>
          )}

          <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
            <div className="flex flex-col gap-2">
              <label className="text-xs font-bold text-gray-400 uppercase tracking-wider">Job Title *</label>
              <input
                type="text"
                placeholder="e.g. Senior Machine Learning Engineer"
                value={title}
                onChange={(e) => setTitle(e.target.value)}
                className="bg-white/5 border border-border rounded-lg px-4 py-2.5 text-sm focus:outline-none focus:ring-1 focus:ring-primary focus:border-primary"
                disabled={loading}
              />
            </div>

            <div className="flex flex-col gap-2">
              <label className="text-xs font-bold text-gray-400 uppercase tracking-wider">Department</label>
              <input
                type="text"
                placeholder="e.g. AI Platform, Core UI"
                value={department}
                onChange={(e) => setDepartment(e.target.value)}
                className="bg-white/5 border border-border rounded-lg px-4 py-2.5 text-sm focus:outline-none focus:ring-1 focus:ring-primary focus:border-primary"
                disabled={loading}
              />
            </div>
          </div>

          {/* Selector for text paste vs file upload */}
          <div className="flex border-b border-border">
            <button
              type="button"
              onClick={() => setUploadMode('text')}
              className={`pb-3 px-6 text-sm font-semibold border-b-2 transition-all ${
                uploadMode === 'text' ? 'border-primary text-primary' : 'border-transparent text-gray-500 hover:text-foreground'
              }`}
            >
              Paste Text Description
            </button>
            <button
              type="button"
              onClick={() => setUploadMode('file')}
              className={`pb-3 px-6 text-sm font-semibold border-b-2 transition-all ${
                uploadMode === 'file' ? 'border-primary text-primary' : 'border-transparent text-gray-500 hover:text-foreground'
              }`}
            >
              Upload PDF Requirement
            </button>
          </div>

          {/* Upload Input Area */}
          {uploadMode === 'text' ? (
            <div className="flex flex-col gap-2">
              <label className="text-xs font-bold text-gray-400 uppercase tracking-wider">Paste Job Description *</label>
              <textarea
                placeholder="Paste the full job description text here, including technical stack, required experience, and soft skills..."
                rows={10}
                value={description}
                onChange={(e) => setDescription(e.target.value)}
                className="bg-white/5 border border-border rounded-lg px-4 py-2.5 text-sm focus:outline-none focus:ring-1 focus:ring-primary focus:border-primary font-mono text-xs"
                disabled={loading}
              />
            </div>
          ) : (
            <div className="border-2 border-dashed border-border rounded-xl p-8 text-center flex flex-col items-center justify-center gap-4 hover:border-primary/50 transition-all cursor-pointer relative bg-white/5">
              <input
                type="file"
                accept=".pdf,.txt"
                onChange={handleFileChange}
                className="absolute inset-0 opacity-0 cursor-pointer"
                disabled={loading}
              />
              <UploadCloud className="w-12 h-12 text-gray-400 animate-pulse-slow" />
              <div className="flex flex-col gap-1">
                <span className="font-semibold text-sm text-white">
                  {file ? file.name : "Select a PDF or TXT Job Description"}
                </span>
                <span className="text-xs text-gray-500">
                  {file ? `${(file.size / 1024).toFixed(1)} KB` : "Drag and drop your file here, or click to browse"}
                </span>
              </div>
            </div>
          )}

          {/* Action Trigger */}
          <button
            type="submit"
            className="flex items-center justify-center gap-2 bg-primary hover:bg-primary-hover px-6 py-3 rounded-lg text-sm font-bold text-white shadow-lg transition-all w-full mt-4"
            disabled={loading}
          >
            {loading ? (
              <>
                <div className="w-4 h-4 border-2 border-white/20 border-t-white rounded-full animate-spin"></div>
                <span>Analyzing and Matching Candidates...</span>
              </>
            ) : (
              <>
                <Sparkles className="w-4 h-4" />
                <span>Analyze & Match Candidates</span>
                <ArrowRight className="w-4 h-4" />
              </>
            )}
          </button>
        </form>
      </div>
    </div>
  );
}

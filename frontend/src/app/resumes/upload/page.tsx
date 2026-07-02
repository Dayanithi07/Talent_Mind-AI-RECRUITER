'use client';

import React, { useState } from 'react';
import { useRouter } from 'next/navigation';
import { UploadCloud, FileText, CheckCircle, BrainCircuit, ArrowRight, Loader2 } from 'lucide-react';
import { resumesApi } from '@/lib/api';

export default function ResumesUpload() {
  const router = useRouter();
  const [files, setFiles] = useState<File[]>([]);
  const [loading, setLoading] = useState(false);
  const [results, setResults] = useState<any[]>([]);
  const [error, setError] = useState('');

  const handleFileChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    if (e.target.files) {
      const selectedFiles = Array.from(e.target.files).filter(
        (file) => file.name.lower().endsWith('.pdf')
      );
      if (selectedFiles.length === 0) {
        setError('Only PDF resumes are supported.');
        return;
      }
      setFiles(prev => [...prev, ...selectedFiles]);
      setError('');
    }
  };

  const handleRemoveFile = (index: number) => {
    setFiles(prev => prev.filter((_, i) => i !== index));
  };

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setError('');

    if (files.length === 0) {
      setError('Please add at least one PDF resume file.');
      return;
    }

    setLoading(true);
    try {
      const parsedCandidates = await resumesApi.upload(files);
      setResults(parsedCandidates || []);
      setFiles([]);
    } catch (err: any) {
      console.error(err);
      setError(err.response?.data?.detail || 'Failed to upload and parse resumes. Make sure the files are valid text PDFs.');
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="max-w-4xl mx-auto flex flex-col gap-8">
      <div>
        <h1 className="text-3xl font-extrabold tracking-tight">Upload Candidate Resumes</h1>
        <p className="text-sm text-gray-500 mt-1">Batch upload PDF resumes. The AI pipeline parses contact data, work timelines, technical skills, and creates semantic embeddings automatically.</p>
      </div>

      <div className="glass p-8 rounded-xl border border-border">
        {error && (
          <div className="p-4 bg-red-500/10 border border-red-500/20 text-red-500 text-sm rounded-lg mb-6">
            {error}
          </div>
        )}

        {results.length > 0 ? (
          /* Success Screen */
          <div className="flex flex-col gap-6 text-center py-6">
            <div className="mx-auto p-4 bg-accent-emerald/10 border border-accent-emerald/20 text-accent-emerald rounded-full w-fit">
              <CheckCircle className="w-12 h-12" />
            </div>
            <div className="flex flex-col gap-2">
              <h2 className="text-xl font-bold text-white">Parser completed successfully</h2>
              <p className="text-sm text-gray-500">Successfully processed and indexed {results.length} candidate profiles in the FAISS vector database.</p>
            </div>

            {/* List of successfully uploaded candidates */}
            <div className="glass p-4 rounded-lg text-left divide-y divide-border border border-border mt-4">
              {results.map((c) => (
                <div key={c.id} className="py-2.5 flex justify-between items-center first:pt-0 last:pb-0">
                  <div className="flex flex-col">
                    <span className="text-sm font-semibold text-white">{c.first_name} {c.last_name}</span>
                    <span className="text-xs text-gray-500">{c.email}</span>
                  </div>
                  <span className="text-[10px] bg-accent-emerald/10 border border-accent-emerald/20 text-accent-emerald px-2 py-0.5 rounded font-bold uppercase">
                    Indexed
                  </span>
                </div>
              ))}
            </div>

            <div className="flex gap-4 mt-6">
              <button 
                onClick={() => setResults([])}
                className="bg-white/5 hover:bg-white/10 border border-border px-6 py-3 rounded-lg text-sm font-semibold text-gray-300 hover:text-white transition-all flex-grow"
              >
                Upload More
              </button>
              <button 
                onClick={() => router.push('/dashboard')}
                className="flex items-center justify-center gap-2 bg-primary hover:bg-primary-hover px-6 py-3 rounded-lg text-sm font-bold text-white shadow-lg transition-all flex-grow"
              >
                <span>Go to Dashboard</span>
                <ArrowRight className="w-4 h-4" />
              </button>
            </div>
          </div>
        ) : (
          /* Upload Form */
          <form onSubmit={handleSubmit} className="flex flex-col gap-6">
            {/* Drag & Drop Area */}
            <div className="border-2 border-dashed border-border rounded-xl p-10 text-center flex flex-col items-center justify-center gap-4 hover:border-primary/50 transition-all cursor-pointer relative bg-white/5">
              <input
                type="file"
                multiple
                accept=".pdf"
                onChange={handleFileChange}
                className="absolute inset-0 opacity-0 cursor-pointer"
                disabled={loading}
              />
              <UploadCloud className="w-12 h-12 text-gray-400 animate-pulse-slow" />
              <div className="flex flex-col gap-1">
                <span className="font-semibold text-sm text-white">Drag & drop candidate PDF resumes here</span>
                <span className="text-xs text-gray-500">Supports batch uploads (PDF only)</span>
              </div>
            </div>

            {/* List of Selected Files */}
            {files.length > 0 && (
              <div className="flex flex-col gap-3 border-t border-border pt-6">
                <h3 className="text-xs font-bold text-gray-400 uppercase tracking-wider">Selected Files ({files.length})</h3>
                <div className="flex flex-col gap-2 max-h-60 overflow-y-auto">
                  {files.map((file, index) => (
                    <div key={index} className="glass px-4 py-2.5 rounded-lg border border-border flex justify-between items-center">
                      <div className="flex items-center gap-2">
                        <FileText className="w-4 h-4 text-primary" />
                        <span className="text-xs font-semibold truncate max-w-xs text-white">{file.name}</span>
                        <span className="text-[10px] text-gray-500">({(file.size / 1024).toFixed(1)} KB)</span>
                      </div>
                      <button
                        type="button"
                        onClick={() => handleRemoveFile(index)}
                        className="text-xs text-red-500 hover:underline font-semibold"
                        disabled={loading}
                      >
                        Remove
                      </button>
                    </div>
                  ))}
                </div>
              </div>
            )}

            {/* Trigger Button */}
            <button
              type="submit"
              className="flex items-center justify-center gap-2 bg-primary hover:bg-primary-hover px-6 py-3 rounded-lg text-sm font-bold text-white shadow-lg transition-all w-full mt-4"
              disabled={loading}
            >
              {loading ? (
                <>
                  <Loader2 className="w-4 h-4 animate-spin" />
                  <span>Extracting, Generating Embeddings & indexing in FAISS...</span>
                </>
              ) : (
                <>
                  <BrainCircuit className="w-4 h-4" />
                  <span>Extract & Index Resumes</span>
                  <ArrowRight className="w-4 h-4" />
                </>
              )}
            </button>
          </form>
        )}
      </div>
    </div>
  );
}

'use client';

import React, { useEffect, useState, use } from 'react';
import Link from 'next/link';
import { 
  ArrowLeft, 
  MapPin, 
  Mail, 
  Phone, 
  Github, 
  Linkedin, 
  Briefcase, 
  Calendar,
  Award,
  Sparkles,
  BookOpen,
  FolderKanban
} from 'lucide-react';
import { candidatesApi } from '@/lib/api';

export default function CandidateProfile({ params }: { params: Promise<{ id: string }> }) {
  const resolvedParams = use(params);
  const id = parseInt(resolvedParams.id);
  const [candidate, setCandidate] = useState<any>(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetchProfile();
  }, [id]);

  const fetchProfile = async () => {
    try {
      const data = await candidatesApi.get(id);
      setCandidate(data);
    } catch (e) {
      console.error(e);
      // Mock fallback
      setCandidate({
        id,
        first_name: 'Aarav',
        last_name: 'Sharma',
        email: 'aarav.sharma@example.com',
        phone: '+1-555-0101',
        location: 'San Francisco, CA',
        github_url: 'https://github.com/aaravs',
        linkedin_url: 'https://linkedin.com/in/aaravsharma',
        summary: 'Experienced Machine Learning Engineer with 6 years of experience in NLP, PyTorch, and cloud model serving. Built chatbot pipelines and scaled Kubernetes clusters for inference.',
        overall_experience_years: 6,
        education_level: "Master's Degree",
        top_skills: ['Python', 'PyTorch', 'AWS', 'Docker', 'FastAPI', 'Kubernetes', 'NLP'],
        skills: [
          { name: 'Python', years: 6, proficiency: 'Expert', category: 'technical' },
          { name: 'PyTorch', years: 5, proficiency: 'Expert', category: 'technical' },
          { name: 'AWS', years: 4, proficiency: 'Intermediate', category: 'technical' },
          { name: 'Docker', years: 4, proficiency: 'Intermediate', category: 'technical' },
          { name: 'FastAPI', years: 3, proficiency: 'Expert', category: 'technical' }
        ],
        experiences: [
          { company: 'Google (Research)', title: 'Machine Learning Engineer', start_date: '2023', end_date: 'Present', is_current: true, description: 'Researched Transformer model architectures, optimization techniques, and trained NLP short-encoders.', duration_months: 36 },
          { company: 'Intellect AI', title: 'Data Scientist', start_date: '2020', end_date: '2023', is_current: false, description: 'Trained NLP sentiment models, deployed them as APIs using FastAPI and Docker containers.', duration_months: 36 }
        ],
        behavior_signals: [
          { signal_type: 'open_source', score: 88.0, description: 'Active contributor to transformers library.', source: 'github' },
          { signal_type: 'leadership', score: 78.0, description: 'Mentored 3 interns at Intellect AI.', source: 'resume' },
          { signal_type: 'continuous_learning', score: 92.0, description: 'Passed AWS Specialty Certification.', source: 'resume' }
        ]
      });
    } finally {
      setLoading(false);
    }
  };

  if (loading) {
    return (
      <div className="flex flex-col items-center justify-center min-h-[60vh] gap-4">
        <div className="w-12 h-12 rounded-full border-4 border-primary/20 border-t-primary animate-spin"></div>
        <span className="text-sm text-gray-500">Loading Candidate Profile...</span>
      </div>
    );
  }

  return (
    <div className="max-w-5xl mx-auto flex flex-col gap-8">
      {/* Header */}
      <div className="flex items-center gap-4">
        <Link href="/resumes" className="p-2 border border-border rounded-lg bg-white/5 text-gray-400 hover:text-white transition-all">
          <ArrowLeft className="w-4 h-4" />
        </Link>
        <div>
          <span className="text-xs text-primary font-bold uppercase tracking-wide">Candidate Profiler</span>
          <h1 className="text-2xl font-extrabold text-white mt-0.5">
            {candidate?.first_name} {candidate?.last_name}
          </h1>
        </div>
      </div>

      {/* Main Grid */}
      <div className="grid grid-cols-1 md:grid-cols-3 gap-8 items-start">
        {/* Left Side: Summary & Links Card (1/3 width) */}
        <div className="md:col-span-1 flex flex-col gap-6">
          <div className="glass p-6 rounded-xl border border-border flex flex-col gap-6">
            {/* Avatar */}
            <div className="flex flex-col items-center text-center gap-3">
              <div className="w-16 h-16 rounded-full bg-gradient-to-tr from-accent-indigo to-accent-violet flex items-center justify-center text-white font-extrabold text-xl shadow-lg">
                {candidate?.first_name[0]}{candidate?.last_name[0]}
              </div>
              <div className="flex flex-col">
                <span className="font-bold text-base text-white">{candidate?.first_name} {candidate?.last_name}</span>
                <span className="text-xs text-gray-500">{candidate?.education_level} · {candidate?.overall_experience_years} years exp</span>
              </div>
            </div>

            {/* Contacts details */}
            <div className="flex flex-col gap-3 border-t border-border pt-6 text-xs text-gray-400">
              <div className="flex items-center gap-2">
                <Mail className="w-4 h-4 text-primary shrink-0" />
                <span className="truncate">{candidate?.email}</span>
              </div>
              <div className="flex items-center gap-2">
                <Phone className="w-4 h-4 text-primary shrink-0" />
                <span>{candidate?.phone || 'Not provided'}</span>
              </div>
              <div className="flex items-center gap-2">
                <MapPin className="w-4 h-4 text-primary shrink-0" />
                <span>{candidate?.location || 'Remote'}</span>
              </div>
            </div>

            {/* Socials buttons */}
            <div className="flex gap-2 border-t border-border pt-6">
              {candidate?.github_url && (
                <a 
                  href={candidate.github_url} 
                  target="_blank" 
                  rel="noreferrer"
                  className="flex-grow flex items-center justify-center gap-1.5 bg-white/5 border border-border hover:bg-white/10 px-4 py-2 rounded-lg text-xs font-semibold text-gray-300 hover:text-white transition-all"
                >
                  <Github className="w-4 h-4" />
                  <span>GitHub</span>
                </a>
              )}
              {candidate?.linkedin_url && (
                <a 
                  href={candidate.linkedin_url} 
                  target="_blank" 
                  rel="noreferrer"
                  className="flex-grow flex items-center justify-center gap-1.5 bg-white/5 border border-border hover:bg-white/10 px-4 py-2 rounded-lg text-xs font-semibold text-gray-300 hover:text-white transition-all"
                >
                  <Linkedin className="w-4 h-4 text-primary" />
                  <span>LinkedIn</span>
                </a>
              )}
            </div>
          </div>

          {/* Behavior Signals Card */}
          <div className="glass p-6 rounded-xl border border-border flex flex-col gap-4">
            <h3 className="font-bold text-sm text-white flex items-center gap-2">
              <Sparkles className="w-4 h-4 text-primary" />
              <span>Behavioral Signals</span>
            </h3>
            
            <div className="flex flex-col gap-4">
              {candidate?.behavior_signals?.map((sig: any, index: number) => (
                <div key={index} className="flex flex-col gap-1 text-xs">
                  <div className="flex justify-between">
                    <span className="text-gray-400 capitalize">{sig.signal_type.replace('_', ' ')}</span>
                    <span className="font-bold text-white">{Math.round(sig.score)}%</span>
                  </div>
                  <div className="w-full h-1 bg-white/5 rounded-full overflow-hidden">
                    <div className="h-full bg-primary" style={{ width: `${sig.score}%` }}></div>
                  </div>
                  <span className="text-[10px] text-gray-500 italic mt-0.5">{sig.description}</span>
                </div>
              ))}
            </div>
          </div>
        </div>

        {/* Right Side: Timeline Experience & Skills (2/3 width) */}
        <div className="md:col-span-2 flex flex-col gap-6">
          {/* Summary */}
          <div className="glass p-6 rounded-xl border border-border flex flex-col gap-3">
            <h3 className="font-bold text-sm text-white">Professional Summary</h3>
            <p className="text-xs text-gray-400 leading-relaxed">
              {candidate?.summary}
            </p>
          </div>

          {/* Chronological Work Experience Timeline */}
          <div className="glass p-6 rounded-xl border border-border flex flex-col gap-6">
            <h3 className="font-bold text-sm text-white flex items-center gap-2">
              <Briefcase className="w-4 h-4 text-accent-violet" />
              <span>Employment History</span>
            </h3>

            <div className="relative pl-6 border-l border-border flex flex-col gap-8">
              {candidate?.experiences?.map((exp: any, index: number) => (
                <div key={index} className="relative">
                  {/* Glowing timeline dot */}
                  <div className="absolute w-3 h-3 rounded-full bg-primary border-2 border-background top-1.5 left-[-30px]"></div>
                  
                  <div className="flex flex-col gap-1 text-xs">
                    <div className="flex justify-between items-start flex-wrap gap-2">
                      <span className="font-bold text-sm text-white">{exp.title}</span>
                      <span className="text-xs text-gray-500 flex items-center gap-1">
                        <Calendar className="w-3.5 h-3.5" />
                        <span>{exp.start_date} - {exp.end_date}</span>
                      </span>
                    </div>
                    <span className="font-semibold text-primary">{exp.company}</span>
                    <p className="text-gray-400 mt-2 leading-relaxed">{exp.description}</p>
                  </div>
                </div>
              ))}
            </div>
          </div>

          {/* Technical Skills and Proficiencies */}
          <div className="glass p-6 rounded-xl border border-border flex flex-col gap-4">
            <h3 className="font-bold text-sm text-white flex items-center gap-2">
              <Award className="w-4 h-4 text-accent-emerald" />
              <span>Skills Inventory</span>
            </h3>
            <div className="flex flex-wrap gap-2">
              {candidate?.skills?.map((sk: any, index: number) => (
                <div key={index} className="glass border border-border px-3 py-1.5 rounded-lg flex items-center gap-2">
                  <span className="text-xs font-semibold text-white uppercase">{sk.name}</span>
                  <span className="text-[10px] bg-primary/10 border border-primary/20 text-primary px-1.5 py-0.5 rounded font-medium">
                    {sk.proficiency}
                  </span>
                </div>
              ))}
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}

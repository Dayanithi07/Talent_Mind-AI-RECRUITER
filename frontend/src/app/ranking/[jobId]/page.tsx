'use client';

import React, { useEffect, useState, use } from 'react';
import Link from 'next/link';
import { 
  Sparkles, 
  ArrowLeft, 
  MapPin, 
  Calendar, 
  ExternalLink,
  Brain,
  TrendingUp,
  AlertCircle,
  HelpCircle,
  TrendingDown,
  ChevronRight,
  RefreshCw,
  Award,
  BookOpen,
  MessageSquare,
  Sparkle
} from 'lucide-react';
import { rankingApi, jobsApi, chatbotApi } from '@/lib/api';

export default function CandidateRanking({ params }: { params: Promise<{ jobId: string }> }) {
  const resolvedParams = use(params);
  const jobId = parseInt(resolvedParams.jobId);
  const [job, setJob] = useState<any>(null);
  const [candidates, setCandidates] = useState<any[]>([]);
  const [selectedCandidate, setSelectedCandidate] = useState<any>(null);
  const [loading, setLoading] = useState(true);
  const [regenerating, setRegenerating] = useState(false);
  const [error, setError] = useState('');

  // Compare Candidates modal state
  const [isCompareOpen, setIsCompareOpen] = useState(false);
  const [compareCandA, setCompareCandA] = useState<any>(null);
  const [compareCandB, setCompareCandB] = useState<any>(null);

  // Chatbot drawer state
  const [chatMessage, setChatMessage] = useState('');
  const [chatHistory, setChatHistory] = useState<any[]>([]);
  const [sendingChat, setSendingChat] = useState(false);

  useEffect(() => {
    fetchRanking();
  }, [jobId]);

  const fetchRanking = async () => {
    setLoading(true);
    setError('');
    try {
      const jobData = await jobsApi.get(jobId);
      setJob(jobData);
      
      const rankingData = await rankingApi.get(jobId);
      setCandidates(rankingData || []);
      if (rankingData && rankingData.length > 0) {
        setSelectedCandidate(rankingData[0]);
      }
    } catch (err: any) {
      console.error("Failed to load rankings, using mocks", err);
      // Fallback
      setupMockRankings();
    } finally {
      setLoading(false);
    }
  };

  const setupMockRankings = () => {
    const mockJob = {
      id: jobId,
      title: 'Senior Machine Learning Engineer',
      department: 'AI Platform',
      skills: ['Python', 'PyTorch', 'AWS', 'Docker', 'FastAPI', 'Kubernetes', 'NLP'],
      experience_years: 5,
      education: "Master's Degree",
      domain: 'Artificial Intelligence',
      location: 'San Francisco, CA',
      description: 'Senior ML Engineer position'
    };
    setJob(mockJob);

    const mockCandidates = [
      {
        id: 101,
        job_id: jobId,
        candidate_id: 1,
        rank: 1,
        overall_score: 91.5,
        semantic_score: 95.0,
        technical_score: 90.0,
        experience_score: 92.0,
        behavior_score: 85.0,
        projects_score: 90.0,
        domain_score: 100.0,
        education_score: 100.0,
        strengths: ['Excellent semantic match with Computer Vision experience', 'Deployed NLP ML models at scale', 'Strong Kubernetes configuration credentials'],
        weaknesses: ['Has minimal direct Go programming experience'],
        reasoning: 'Excellent semantic match. The candidate demonstrates strong experience with the primary technologies requested in the job description.',
        confidence: 0.92,
        skill_gap_analysis: {
          matching: ['Python', 'PyTorch', 'AWS', 'Docker', 'FastAPI', 'NLP', 'Kubernetes'],
          missing: ['Go']
        },
        interview_questions: [
          'Can you explain your experience deploying PyTorch models at scale in Kubernetes?',
          'What are the core latency bottlenecks when designing real-time NLP inference systems?'
        ],
        resume_improvements: [
          'Highlight any Go programming exposure on your main projects.',
          'Quantify the scaling metrics achieved with Kubernetes (e.g. throughput boosts).'
        ],
        candidate: {
          id: 1,
          first_name: 'Aarav',
          last_name: 'Sharma',
          email: 'aarav.sharma@example.com',
          phone: '+1-555-0101',
          location: 'San Francisco, CA',
          top_skills: ['Python', 'PyTorch', 'AWS', 'Docker', 'FastAPI', 'Kubernetes', 'NLP'],
          overall_experience_years: 6,
          education_level: "Master's Degree"
        }
      },
      {
        id: 102,
        job_id: jobId,
        candidate_id: 3,
        rank: 2,
        overall_score: 81.2,
        semantic_score: 82.0,
        technical_score: 85.0,
        experience_score: 95.0,
        behavior_score: 80.0,
        projects_score: 75.0,
        domain_score: 50.0,
        education_score: 80.0,
        strengths: ['Strong Python backend developer', 'Experienced with PostgreSQL performance and FastAPI routes', '7+ years industry experience'],
        weaknesses: ['Lacks direct Deep Learning or PyTorch framework knowledge'],
        reasoning: 'Good technical fit, though missing core ML modeling libraries. Strong backend engineering baseline.',
        confidence: 0.81,
        skill_gap_analysis: {
          matching: ['Python', 'FastAPI', 'Docker', 'PostgreSQL'],
          missing: ['PyTorch', 'Kubernetes', 'NLP']
        },
        interview_questions: [
          'How do you handle database migration and schema locks in FastAPI/PostgreSQL?'
        ],
        resume_improvements: [
          'Detail any statistical analysis or basic ML packages you have worked with in Python.'
        ],
        candidate: {
          id: 3,
          first_name: 'Vikram',
          last_name: 'Rao',
          email: 'vikram.rao@example.com',
          phone: '+1-555-0103',
          location: 'New York, NY',
          top_skills: ['Python', 'React', 'FastAPI', 'PostgreSQL', 'Docker'],
          overall_experience_years: 7,
          education_level: "Bachelor's Degree"
        }
      }
    ];
    setCandidates(mockCandidates);
    setSelectedCandidate(mockCandidates[0]);
  };

  const handleRegenerate = async () => {
    setRegenerating(true);
    try {
      const data = await rankingApi.generate(jobId);
      setCandidates(data || []);
      if (data && data.length > 0) {
        setSelectedCandidate(data[0]);
      }
    } catch (e) {
      console.error(e);
      setError('Failed to regenerate ranking. Check server log.');
    } finally {
      setRegenerating(false);
    }
  };

  const handleSendChatMessage = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!chatMessage.trim() || !selectedCandidate) return;

    const userMsg = { role: 'user', content: chatMessage };
    setChatHistory(prev => [...prev, userMsg]);
    setChatMessage('');
    setSendingChat(true);

    try {
      const res = await chatbotApi.send(chatMessage, selectedCandidate.candidate.id, jobId, chatHistory);
      setChatHistory(prev => [...prev, { role: 'assistant', content: res.reply }]);
    } catch (err) {
      console.error(err);
      setChatHistory(prev => [...prev, { role: 'assistant', content: 'Connection error. The chatbot is operating in sandbox mode.' }]);
    } finally {
      setSendingChat(false);
    }
  };

  if (loading) {
    return (
      <div className="flex flex-col items-center justify-center min-h-[60vh] gap-4">
        <div className="w-12 h-12 rounded-full border-4 border-primary/20 border-t-primary animate-spin"></div>
        <span className="text-sm text-gray-500 font-medium">Running 3-Stage AI Ranking Pipeline...</span>
      </div>
    );
  }

  return (
    <div className="max-w-7xl mx-auto flex flex-col gap-8">
      {/* Back & header */}
      <div className="flex items-center gap-4">
        <Link href="/jobs" className="p-2 border border-border rounded-lg bg-white/5 text-gray-400 hover:text-white transition-all">
          <ArrowLeft className="w-4 h-4" />
        </Link>
        <div>
          <span className="text-xs text-primary font-bold uppercase tracking-wide">Shortlist Ranking Results</span>
          <h1 className="text-2xl font-extrabold text-white flex items-center gap-2 mt-0.5">
            <span>{job?.title}</span>
            <span className="text-xs font-normal text-gray-500">({job?.department})</span>
          </h1>
        </div>
      </div>

      {/* Main Grid */}
      <div className="grid grid-cols-1 lg:grid-cols-12 gap-8 items-start">
        {/* Left Column: Candidates List (4/12 width) */}
        <div className="lg:col-span-4 flex flex-col gap-4">
          <div className="glass p-4 rounded-xl border border-border flex flex-col gap-4">
            <div className="flex justify-between items-center">
              <span className="text-xs font-bold text-gray-400 uppercase tracking-wider">Candidate Pool ({candidates.length})</span>
              <button 
                onClick={handleRegenerate} 
                disabled={regenerating}
                className="text-xs text-primary hover:text-primary-hover flex items-center gap-1.5 font-bold transition-all disabled:opacity-50"
              >
                <RefreshCw className={`w-3.5 h-3.5 ${regenerating ? 'animate-spin' : ''}`} />
                <span>Re-rank Pool</span>
              </button>
            </div>

            {/* Candidate list items */}
            <div className="flex flex-col gap-2 max-h-[600px] overflow-y-auto pr-1">
              {candidates.map((item, idx) => {
                const isSelected = selectedCandidate?.id === item.id;
                return (
                  <div 
                    key={item.id}
                    onClick={() => {
                      setSelectedCandidate(item);
                      setChatHistory([]); // Clear chat history when candidate changes
                    }}
                    className={`p-4 rounded-lg border transition-all cursor-pointer flex justify-between items-center ${
                      isSelected 
                        ? 'bg-primary/10 border-primary' 
                        : 'bg-white/5 border-border hover:bg-white/10'
                    }`}
                  >
                    <div className="flex flex-col gap-1.5">
                      <div className="flex items-center gap-2">
                        <span className="w-5 h-5 rounded-full bg-white/10 text-gray-300 flex items-center justify-center text-xs font-bold">
                          {idx + 1}
                        </span>
                        <span className="font-bold text-sm text-white">{item.candidate.first_name} {item.candidate.last_name}</span>
                      </div>
                      <span className="text-xs text-gray-500 pl-7">{item.candidate.overall_experience_years} years exp · {item.candidate.location}</span>
                    </div>
                    <div className="flex flex-col items-end gap-1">
                      <span className={`text-[10px] px-2.5 py-0.5 rounded-full font-extrabold ${
                        item.overall_score >= 85 
                          ? 'bg-accent-emerald/15 text-accent-emerald border border-accent-emerald/35'
                          : item.overall_score >= 70
                            ? 'bg-accent-indigo/15 text-accent-indigo border border-accent-indigo/35'
                            : 'bg-gray-500/10 text-gray-400 border border-border'
                      }`}>
                        {Math.round(item.overall_score)}
                      </span>
                    </div>
                  </div>
                );
              })}
            </div>

            {/* Compare Trigger */}
            <button 
              onClick={() => {
                if (candidates.length >= 2) {
                  setCompareCandA(candidates[0]);
                  setCompareCandB(candidates[1]);
                  setIsCompareOpen(true);
                }
              }}
              disabled={candidates.length < 2}
              className="flex items-center justify-center gap-2 bg-white/5 hover:bg-white/10 border border-border py-2.5 rounded-lg text-xs font-semibold text-gray-300 transition-all disabled:opacity-50 mt-2"
            >
              <Award className="w-4 h-4 text-accent-violet" />
              <span>Compare Top Candidates Side-by-Side</span>
            </button>
          </div>
        </div>

        {/* Right Column: Active Candidate Details (8/12 width) */}
        <div className="lg:col-span-8 flex flex-col gap-6">
          {selectedCandidate ? (
            <>
              {/* Header Profile card */}
              <div className="glass p-6 rounded-xl border border-border flex flex-col md:flex-row justify-between items-start md:items-center gap-4 relative overflow-hidden">
                <div className="absolute top-0 right-0 w-32 h-32 bg-primary/10 rounded-full blur-2xl pointer-events-none"></div>
                <div className="flex flex-col gap-2">
                  <div className="flex items-center gap-3">
                    <div className="w-10 h-10 rounded-full bg-gradient-to-tr from-accent-indigo to-accent-violet flex items-center justify-center text-white font-extrabold text-sm shadow-md">
                      {selectedCandidate.candidate.first_name[0]}{selectedCandidate.candidate.last_name[0]}
                    </div>
                    <div>
                      <h2 className="text-xl font-bold text-white">{selectedCandidate.candidate.first_name} {selectedCandidate.candidate.last_name}</h2>
                      <span className="text-xs text-gray-400">{selectedCandidate.candidate.email} · {selectedCandidate.candidate.phone}</span>
                    </div>
                  </div>
                  <div className="flex flex-wrap gap-2 items-center mt-2 pl-1">
                    <div className="flex items-center gap-1.5 text-xs text-gray-500">
                      <MapPin className="w-3.5 h-3.5" />
                      <span>{selectedCandidate.candidate.location || 'Remote'}</span>
                    </div>
                    <span className="text-gray-600">•</span>
                    <div className="flex items-center gap-1.5 text-xs text-gray-500">
                      <Calendar className="w-3.5 h-3.5" />
                      <span>{selectedCandidate.candidate.overall_experience_years} years overall exp</span>
                    </div>
                  </div>
                </div>

                {/* Score breakdown Badge */}
                <div className="flex flex-col items-end gap-1 shrink-0 bg-white/5 border border-border px-5 py-3 rounded-xl">
                  <span className="text-[10px] text-gray-500 font-bold uppercase tracking-wider">AI Overall Score</span>
                  <span className="text-3xl font-extrabold text-primary">{Math.round(selectedCandidate.overall_score)}/100</span>
                  <span className="text-[10px] text-accent-indigo font-semibold flex items-center gap-1">
                    <Sparkles className="w-3 h-3" />
                    <span>Confidence {Math.round(selectedCandidate.confidence * 100)}%</span>
                  </span>
                </div>
              </div>

              {/* Match Explanation & Score Breakdown */}
              <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
                {/* 1. Score Breakdown Bars */}
                <div className="glass p-6 rounded-xl border border-border flex flex-col gap-4">
                  <h3 className="font-bold text-sm text-white flex items-center gap-2">
                    <TrendingUp className="w-4 h-4 text-primary" />
                    <span>Weighted Criteria Breakdown</span>
                  </h3>
                  
                  {/* Skill match */}
                  <div className="flex flex-col gap-1.5">
                    <div className="flex justify-between text-xs">
                      <span className="text-gray-400">Technical Skills (30%)</span>
                      <span className="font-semibold text-white">{Math.round(selectedCandidate.technical_score)}%</span>
                    </div>
                    <div className="w-full h-1.5 bg-white/5 rounded-full overflow-hidden">
                      <div className="h-full bg-accent-indigo" style={{ width: `${selectedCandidate.technical_score}%` }}></div>
                    </div>
                  </div>

                  {/* Experience */}
                  <div className="flex flex-col gap-1.5">
                    <div className="flex justify-between text-xs">
                      <span className="text-gray-400">Experience Match (20%)</span>
                      <span className="font-semibold text-white">{Math.round(selectedCandidate.experience_score)}%</span>
                    </div>
                    <div className="w-full h-1.5 bg-white/5 rounded-full overflow-hidden">
                      <div className="h-full bg-accent-violet" style={{ width: `${selectedCandidate.experience_score}%` }}></div>
                    </div>
                  </div>

                  {/* Projects */}
                  <div className="flex flex-col gap-1.5">
                    <div className="flex justify-between text-xs">
                      <span className="text-gray-400">Project Relevance (15%)</span>
                      <span className="font-semibold text-white">{Math.round(selectedCandidate.projects_score)}%</span>
                    </div>
                    <div className="w-full h-1.5 bg-white/5 rounded-full overflow-hidden">
                      <div className="h-full bg-accent-emerald" style={{ width: `${selectedCandidate.projects_score}%` }}></div>
                    </div>
                  </div>

                  {/* Domain Match */}
                  <div className="flex flex-col gap-1.5">
                    <div className="flex justify-between text-xs">
                      <span className="text-gray-400">Domain Match (10%)</span>
                      <span className="font-semibold text-white">{Math.round(selectedCandidate.domain_score)}%</span>
                    </div>
                    <div className="w-full h-1.5 bg-white/5 rounded-full overflow-hidden">
                      <div className="h-full bg-accent-amber" style={{ width: `${selectedCandidate.domain_score}%` }}></div>
                    </div>
                  </div>
                  
                  {/* Semantic */}
                  <div className="flex flex-col gap-1.5">
                    <div className="flex justify-between text-xs">
                      <span className="text-gray-400">Semantic Similarity Rerank (20%)</span>
                      <span className="font-semibold text-white">{Math.round(selectedCandidate.semantic_score)}%</span>
                    </div>
                    <div className="w-full h-1.5 bg-white/5 rounded-full overflow-hidden">
                      <div className="h-full bg-primary" style={{ width: `${selectedCandidate.semantic_score}%` }}></div>
                    </div>
                  </div>
                </div>

                {/* 2. Explainable AI reasoning text */}
                <div className="glass p-6 rounded-xl border border-border flex flex-col gap-4">
                  <h3 className="font-bold text-sm text-white flex items-center gap-2">
                    <Brain className="w-4 h-4 text-accent-violet" />
                    <span>Explainable AI Reasoning</span>
                  </h3>
                  <p className="text-xs text-gray-400 leading-relaxed bg-white/5 border border-border p-4 rounded-lg">
                    "{selectedCandidate.reasoning}"
                  </p>
                  
                  {/* Strengths List */}
                  <div className="flex flex-col gap-2">
                    <span className="text-[10px] text-gray-500 font-bold uppercase tracking-wider">Key Strengths</span>
                    <ul className="flex flex-col gap-1 text-xs">
                      {selectedCandidate.strengths?.slice(0, 2).map((s: string, index: number) => (
                        <li key={index} className="flex gap-1.5 items-start text-accent-emerald">
                          <span>✓</span>
                          <span>{s}</span>
                        </li>
                      ))}
                    </ul>
                  </div>
                </div>
              </div>

              {/* Skills Gaps & Details tabs */}
              <div className="glass p-6 rounded-xl border border-border flex flex-col gap-6">
                <div>
                  <h3 className="font-bold text-sm text-white">Target Skills Comparison</h3>
                  <p className="text-xs text-gray-500 mt-1">Direct overlay matching candidate skills against the job description.</p>
                </div>
                
                {selectedCandidate.skill_gap_analysis && (
                  <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
                    {/* Matching skills */}
                    <div className="p-4 bg-accent-emerald/5 border border-accent-emerald/20 rounded-lg flex flex-col gap-2">
                      <span className="text-xs font-bold text-accent-emerald flex items-center gap-1.5">
                        <span className="w-2 h-2 rounded-full bg-accent-emerald"></span>
                        <span>Matching Core Stack ({selectedCandidate.skill_gap_analysis.matching.length})</span>
                      </span>
                      <div className="flex flex-wrap gap-1.5 mt-1">
                        {selectedCandidate.skill_gap_analysis.matching.map((s: string) => (
                          <span key={s} className="text-[10px] bg-accent-emerald/10 border border-accent-emerald/20 text-accent-emerald px-2 py-0.5 rounded uppercase font-bold">
                            {s}
                          </span>
                        ))}
                      </div>
                    </div>

                    {/* Missing skills */}
                    <div className="p-4 bg-red-500/5 border border-red-500/20 rounded-lg flex flex-col gap-2">
                      <span className="text-xs font-bold text-red-400 flex items-center gap-1.5">
                        <span className="w-2 h-2 rounded-full bg-red-500"></span>
                        <span>Missing Required Skills ({selectedCandidate.skill_gap_analysis.missing.length})</span>
                      </span>
                      <div className="flex flex-wrap gap-1.5 mt-1">
                        {selectedCandidate.skill_gap_analysis.missing.map((s: string) => (
                          <span key={s} className="text-[10px] bg-red-500/10 border border-red-500/20 text-red-400 px-2 py-0.5 rounded uppercase font-bold">
                            {s}
                          </span>
                        ))}
                        {selectedCandidate.skill_gap_analysis.missing.length === 0 && (
                          <span className="text-xs text-gray-500 italic">No missing requirements. Perfect fit!</span>
                        )}
                      </div>
                    </div>
                  </div>
                )}
              </div>

              {/* Chatbot & Copilot helpers */}
              <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
                {/* AI Interview Questions */}
                <div className="glass p-6 rounded-xl border border-border flex flex-col gap-4">
                  <h3 className="font-bold text-sm text-white flex items-center gap-1.5">
                    <BookOpen className="w-4 h-4 text-accent-amber" />
                    <span>AI Interview Question Generator</span>
                  </h3>
                  <div className="flex flex-col gap-2">
                    {selectedCandidate.interview_questions?.map((q: string, idx: number) => (
                      <div key={idx} className="p-3 bg-white/5 border border-border rounded-lg text-xs leading-relaxed text-gray-300">
                        {q}
                      </div>
                    ))}
                  </div>
                </div>

                {/* Resume Improvement suggestions */}
                <div className="glass p-6 rounded-xl border border-border flex flex-col gap-4">
                  <h3 className="font-bold text-sm text-white flex items-center gap-1.5">
                    <Sparkles className="w-4 h-4 text-primary" />
                    <span>Resume Optimization Tips</span>
                  </h3>
                  <div className="flex flex-col gap-2">
                    {selectedCandidate.resume_improvements?.map((tip: string, idx: number) => (
                      <div key={idx} className="p-3 bg-white/5 border border-border rounded-lg text-xs leading-relaxed text-gray-300">
                        {tip}
                      </div>
                    ))}
                  </div>
                </div>
              </div>

              {/* Recruitment Chatbot Assistant for Candidate */}
              <div className="glass p-6 rounded-xl border border-border flex flex-col gap-4">
                <div className="flex justify-between items-center">
                  <h3 className="font-bold text-sm text-white flex items-center gap-2">
                    <MessageSquare className="w-4 h-4 text-primary" />
                    <span>Recruiter Chatbot Assistant</span>
                  </h3>
                  <span className="text-[10px] text-gray-500 font-medium">Ask questions about {selectedCandidate.candidate.first_name}</span>
                </div>

                {/* Chat window */}
                <div className="flex flex-col gap-4 h-48 overflow-y-auto border border-border rounded-lg p-4 bg-black/10">
                  {chatHistory.length === 0 ? (
                    <div className="text-center text-xs text-gray-500 italic py-12">
                      Ask anything about the candidate, e.g., "What is their experience with cloud computing?"
                    </div>
                  ) : (
                    chatHistory.map((chat, idx) => (
                      <div key={idx} className={`flex flex-col max-w-[80%] ${chat.role === 'user' ? 'self-end items-end' : 'self-start items-start'}`}>
                        <span className="text-[10px] text-gray-500 uppercase font-semibold mb-0.5">
                          {chat.role === 'user' ? 'You' : 'Assistant'}
                        </span>
                        <div className={`p-3 rounded-lg text-xs leading-relaxed ${
                          chat.role === 'user' 
                            ? 'bg-primary text-white' 
                            : 'bg-white/5 border border-border text-gray-300'
                        }`}>
                          {chat.content}
                        </div>
                      </div>
                    ))
                  )}
                </div>

                <form onSubmit={handleSendChatMessage} className="flex gap-2">
                  <input
                    type="text"
                    placeholder={`Ask about ${selectedCandidate.candidate.first_name}'s skills or work history...`}
                    value={chatMessage}
                    onChange={(e) => setChatMessage(e.target.value)}
                    className="flex-grow bg-white/5 border border-border rounded-lg px-4 py-2 text-xs focus:outline-none focus:ring-1 focus:ring-primary"
                    disabled={sendingChat}
                  />
                  <button 
                    type="submit" 
                    className="bg-primary hover:bg-primary-hover text-white px-4 py-2 rounded-lg text-xs font-semibold shrink-0"
                    disabled={sendingChat}
                  >
                    Send
                  </button>
                </form>
              </div>
            </>
          ) : (
            <div className="py-20 text-center text-gray-500 glass border border-border rounded-xl">
              Select a candidate from the pool to view detailed ranking reports.
            </div>
          )}
        </div>
      </div>

      {/* Candidate-vs-Candidate Comparison Modal */}
      {isCompareOpen && compareCandA && compareCandB && (
        <div className="fixed inset-0 bg-black/60 backdrop-blur-sm flex items-center justify-center z-50 p-4">
          <div className="glass p-6 rounded-xl border border-border max-w-4xl w-full flex flex-col gap-6 max-h-[90vh] overflow-y-auto">
            <div className="flex justify-between items-center border-b border-border pb-4">
              <h2 className="font-extrabold text-xl text-white">Compare Candidates</h2>
              <button 
                onClick={() => setIsCompareOpen(false)}
                className="text-xs text-gray-500 hover:text-white font-bold"
              >
                Close
              </button>
            </div>

            <div className="grid grid-cols-3 gap-4 text-xs">
              {/* Labels Column */}
              <div className="flex flex-col gap-4 font-bold text-gray-400 mt-28">
                <div className="py-2.5">Overall Fit Score</div>
                <div className="py-2.5">Semantic Match</div>
                <div className="py-2.5">Technical Stack Match</div>
                <div className="py-2.5">Experience Match</div>
                <div className="py-2.5">Behavioral Signals</div>
                <div className="py-2.5">Location</div>
                <div className="py-2.5">Core Stack</div>
              </div>

              {/* Candidate A Column */}
              <div className="flex flex-col gap-4 text-center glass p-4 rounded-lg border border-border relative">
                <span className="text-[10px] font-bold text-primary uppercase tracking-wide">Rank #{compareCandA.rank}</span>
                <span className="font-bold text-base text-white">{compareCandA.candidate.first_name} {compareCandA.candidate.last_name}</span>
                <span className="text-[10px] text-gray-500 font-medium">{compareCandA.candidate.overall_experience_years} Years Exp</span>

                <div className="py-2 text-lg font-extrabold text-primary border-t border-border mt-2">{Math.round(compareCandA.overall_score)}/100</div>
                <div className="py-2 font-semibold text-white border-t border-border">{Math.round(compareCandA.semantic_score)}%</div>
                <div className="py-2 font-semibold text-white border-t border-border">{Math.round(compareCandA.technical_score)}%</div>
                <div className="py-2 font-semibold text-white border-t border-border">{Math.round(compareCandA.experience_score)}%</div>
                <div className="py-2 font-semibold text-white border-t border-border">{Math.round(compareCandA.behavior_score)}%</div>
                <div className="py-2 text-gray-400 border-t border-border">{compareCandA.candidate.location || 'Remote'}</div>
                <div className="py-2 border-t border-border flex flex-wrap gap-1 justify-center">
                  {compareCandA.candidate.top_skills?.slice(0, 3).map((s: string) => (
                    <span key={s} className="text-[9px] bg-white/5 border border-white/5 px-2 py-0.5 rounded uppercase font-bold text-gray-300">{s}</span>
                  ))}
                </div>
              </div>

              {/* Candidate B Column */}
              <div className="flex flex-col gap-4 text-center glass p-4 rounded-lg border border-border relative">
                <span className="text-[10px] font-bold text-primary uppercase tracking-wide">Rank #{compareCandB.rank}</span>
                <span className="font-bold text-base text-white">{compareCandB.candidate.first_name} {compareCandB.candidate.last_name}</span>
                <span className="text-[10px] text-gray-500 font-medium">{compareCandB.candidate.overall_experience_years} Years Exp</span>

                <div className="py-2 text-lg font-extrabold text-primary border-t border-border mt-2">{Math.round(compareCandB.overall_score)}/100</div>
                <div className="py-2 font-semibold text-white border-t border-border">{Math.round(compareCandB.semantic_score)}%</div>
                <div className="py-2 font-semibold text-white border-t border-border">{Math.round(compareCandB.technical_score)}%</div>
                <div className="py-2 font-semibold text-white border-t border-border">{Math.round(compareCandB.experience_score)}%</div>
                <div className="py-2 font-semibold text-white border-t border-border">{Math.round(compareCandB.behavior_score)}%</div>
                <div className="py-2 text-gray-400 border-t border-border">{compareCandB.candidate.location || 'Remote'}</div>
                <div className="py-2 border-t border-border flex flex-wrap gap-1 justify-center">
                  {compareCandB.candidate.top_skills?.slice(0, 3).map((s: string) => (
                    <span key={s} className="text-[9px] bg-white/5 border border-white/5 px-2 py-0.5 rounded uppercase font-bold text-gray-300">{s}</span>
                  ))}
                </div>
              </div>
            </div>
          </div>
        </div>
      )}
    </div>
  );
}

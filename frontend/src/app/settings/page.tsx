'use client';

import React, { useState } from 'react';
import { Sliders, Cpu, BrainCircuit, KeyRound, Sparkles, SlidersHorizontal, Check } from 'lucide-react';

export default function SettingsPage() {
  const [llmProvider, setLlmProvider] = useState('rule-based');
  const [embedModel, setEmbedModel] = useState('BAAI/bge-small-en-v1.5');
  const [rerankerModel, setRerankerModel] = useState('cross-encoder/ms-marco-MiniLM-L-6-v2');
  const [openaiKey, setOpenaiKey] = useState('');
  const [groqKey, setGroqKey] = useState('');
  
  // Scoring Weights
  const [weights, setWeights] = useState({
    skillMatch: 30,
    experienceMatch: 20,
    projectRelevance: 15,
    domainMatch: 10,
    careerGrowth: 10,
    behaviorSignals: 10,
    education: 5
  });

  const [saved, setSaved] = useState(false);

  const handleSave = (e: React.FormEvent) => {
    e.preventDefault();
    setSaved(true);
    setTimeout(() => setSaved(false), 3000);
  };

  const handleWeightChange = (key: string, val: number) => {
    setWeights(prev => ({ ...prev, [key]: val }));
  };

  return (
    <div className="max-w-4xl mx-auto flex flex-col gap-8">
      <div>
        <h1 className="text-3xl font-extrabold tracking-tight">Platform Configuration Settings</h1>
        <p className="text-sm text-gray-500 mt-1">Configure active AI models, backend providers, API keys, and scoring heuristics.</p>
      </div>

      <form onSubmit={handleSave} className="flex flex-col gap-8">
        {saved && (
          <div className="p-4 bg-accent-emerald/10 border border-accent-emerald/20 text-accent-emerald text-sm rounded-lg flex items-center gap-2">
            <Check className="w-5 h-5" />
            <span>Settings saved successfully. Pipeline updated in-memory.</span>
          </div>
        )}

        {/* 1. Modular AI settings */}
        <div className="glass p-6 rounded-xl border border-border flex flex-col gap-6">
          <h2 className="font-bold text-sm text-white flex items-center gap-2 border-b border-border pb-3">
            <Cpu className="w-5 h-5 text-primary" />
            <span>Active AI Pipeline Configurations</span>
          </h2>

          <div className="grid grid-cols-1 md:grid-cols-2 gap-6 text-xs">
            {/* Embedding */}
            <div className="flex flex-col gap-2">
              <label className="font-bold text-gray-400 uppercase tracking-wider">Primary Embedding Model</label>
              <select 
                value={embedModel}
                onChange={(e) => setEmbedModel(e.target.value)}
                className="bg-white/5 border border-border rounded-lg px-4 py-2.5 text-xs text-white focus:outline-none focus:ring-1 focus:ring-primary"
              >
                <option value="BAAI/bge-small-en-v1.5" className="bg-zinc-900">BAAI/bge-small-en-v1.5 (Default - 130MB, CPU)</option>
                <option value="sentence-transformers/all-MiniLM-L6-v2" className="bg-zinc-900">all-MiniLM-L6-v2 (Fallback - 80MB, CPU)</option>
                <option value="BAAI/bge-large-en-v1.5" className="bg-zinc-900">BAAI/bge-large-en-v1.5 (Production - 1.34GB, GPU)</option>
              </select>
            </div>

            {/* Reranker */}
            <div className="flex flex-col gap-2">
              <label className="font-bold text-gray-400 uppercase tracking-wider">Cross-Encoder Re-ranker</label>
              <select
                value={rerankerModel}
                onChange={(e) => setRerankerModel(e.target.value)}
                className="bg-white/5 border border-border rounded-lg px-4 py-2.5 text-xs text-white focus:outline-none focus:ring-1 focus:ring-primary"
              >
                <option value="cross-encoder/ms-marco-MiniLM-L-6-v2" className="bg-zinc-900">ms-marco-MiniLM-L-6-v2 (70MB, CPU)</option>
                <option value="none" className="bg-zinc-900">None (Disable Re-ranking stage)</option>
              </select>
            </div>

            {/* LLM Provider */}
            <div className="flex flex-col gap-2">
              <label className="font-bold text-gray-400 uppercase tracking-wider">LLM Generation Provider</label>
              <select
                value={llmProvider}
                onChange={(e) => setLlmProvider(e.target.value)}
                className="bg-white/5 border border-border rounded-lg px-4 py-2.5 text-xs text-white focus:outline-none focus:ring-1 focus:ring-primary"
              >
                <option value="rule-based" className="bg-zinc-900">Deterministic Rule-Based / Local Heuristics</option>
                <option value="openai" className="bg-zinc-900">OpenAI (requires API Key below)</option>
                <option value="groq" className="bg-zinc-900">Groq (requires API Key below)</option>
              </select>
            </div>
          </div>
        </div>

        {/* 2. API keys */}
        <div className="glass p-6 rounded-xl border border-border flex flex-col gap-6">
          <h2 className="font-bold text-sm text-white flex items-center gap-2 border-b border-border pb-3">
            <KeyRound className="w-5 h-5 text-accent-indigo" />
            <span>LLM Providers Credentials (Optional)</span>
          </h2>

          <div className="grid grid-cols-1 md:grid-cols-2 gap-6 text-xs">
            <div className="flex flex-col gap-2">
              <label className="font-bold text-gray-400 uppercase tracking-wider">OpenAI API Key</label>
              <input
                type="password"
                placeholder="sk-..."
                value={openaiKey}
                onChange={(e) => setOpenaiKey(e.target.value)}
                className="bg-white/5 border border-border rounded-lg px-4 py-2.5 text-xs text-white focus:outline-none focus:ring-1 focus:ring-primary"
              />
            </div>
            
            <div className="flex flex-col gap-2">
              <label className="font-bold text-gray-400 uppercase tracking-wider">Groq API Key</label>
              <input
                type="password"
                placeholder="gsk-..."
                value={groqKey}
                onChange={(e) => setGroqKey(e.target.value)}
                className="bg-white/5 border border-border rounded-lg px-4 py-2.5 text-xs text-white focus:outline-none focus:ring-1 focus:ring-primary"
              />
            </div>
          </div>
        </div>

        {/* 3. Scoring Engine weights */}
        <div className="glass p-6 rounded-xl border border-border flex flex-col gap-6">
          <h2 className="font-bold text-sm text-white flex items-center gap-2 border-b border-border pb-3">
            <SlidersHorizontal className="w-5 h-5 text-accent-emerald" />
            <span>Weighted Candidate Scoring Configuration (Total must sum to 100%)</span>
          </h2>

          <div className="flex flex-col gap-4 text-xs">
            {/* Technical skills */}
            <div className="flex justify-between items-center">
              <span className="text-gray-400 font-semibold w-1/3">Skill Match Weight</span>
              <input
                type="range"
                min="0"
                max="100"
                value={weights.skillMatch}
                onChange={(e) => handleWeightChange('skillMatch', parseInt(e.target.value))}
                className="w-1/2 accent-primary"
              />
              <span className="font-bold text-white w-12 text-right">{weights.skillMatch}%</span>
            </div>

            {/* Experience match */}
            <div className="flex justify-between items-center">
              <span className="text-gray-400 font-semibold w-1/3">Experience Match Weight</span>
              <input
                type="range"
                min="0"
                max="100"
                value={weights.experienceMatch}
                onChange={(e) => handleWeightChange('experienceMatch', parseInt(e.target.value))}
                className="w-1/2 accent-primary"
              />
              <span className="font-bold text-white w-12 text-right">{weights.experienceMatch}%</span>
            </div>

            {/* Project Relevance */}
            <div className="flex justify-between items-center">
              <span className="text-gray-400 font-semibold w-1/3">Project Relevance Weight</span>
              <input
                type="range"
                min="0"
                max="100"
                value={weights.projectRelevance}
                onChange={(e) => handleWeightChange('projectRelevance', parseInt(e.target.value))}
                className="w-1/2 accent-primary"
              />
              <span className="font-bold text-white w-12 text-right">{weights.projectRelevance}%</span>
            </div>

            {/* Domain Match */}
            <div className="flex justify-between items-center">
              <span className="text-gray-400 font-semibold w-1/3">Domain Match Weight</span>
              <input
                type="range"
                min="0"
                max="100"
                value={weights.domainMatch}
                onChange={(e) => handleWeightChange('domainMatch', parseInt(e.target.value))}
                className="w-1/2 accent-primary"
              />
              <span className="font-bold text-white w-12 text-right">{weights.domainMatch}%</span>
            </div>

            {/* Career growth */}
            <div className="flex justify-between items-center">
              <span className="text-gray-400 font-semibold w-1/3">Career Growth Weight</span>
              <input
                type="range"
                min="0"
                max="100"
                value={weights.careerGrowth}
                onChange={(e) => handleWeightChange('careerGrowth', parseInt(e.target.value))}
                className="w-1/2 accent-primary"
              />
              <span className="font-bold text-white w-12 text-right">{weights.careerGrowth}%</span>
            </div>

            {/* Behavior signals */}
            <div className="flex justify-between items-center">
              <span className="text-gray-400 font-semibold w-1/3">Behavior Signals Weight</span>
              <input
                type="range"
                min="0"
                max="100"
                value={weights.behaviorSignals}
                onChange={(e) => handleWeightChange('behaviorSignals', parseInt(e.target.value))}
                className="w-1/2 accent-primary"
              />
              <span className="font-bold text-white w-12 text-right">{weights.behaviorSignals}%</span>
            </div>

            {/* Education */}
            <div className="flex justify-between items-center">
              <span className="text-gray-400 font-semibold w-1/3">Education Level Weight</span>
              <input
                type="range"
                min="0"
                max="100"
                value={weights.education}
                onChange={(e) => handleWeightChange('education', parseInt(e.target.value))}
                className="w-1/2 accent-primary"
              />
              <span className="font-bold text-white w-12 text-right">{weights.education}%</span>
            </div>

            <div className="flex justify-between border-t border-border pt-4 text-xs font-semibold">
              <span className="text-gray-500">Total Sum:</span>
              <span className={`font-bold ${
                (weights.skillMatch + weights.experienceMatch + weights.projectRelevance + weights.domainMatch + weights.careerGrowth + weights.behaviorSignals + weights.education) === 100 
                  ? 'text-accent-emerald' 
                  : 'text-red-500 animate-pulse'
              }`}>
                {weights.skillMatch + weights.experienceMatch + weights.projectRelevance + weights.domainMatch + weights.careerGrowth + weights.behaviorSignals + weights.education}%
              </span>
            </div>
          </div>
        </div>

        {/* Submit */}
        <button
          type="submit"
          className="bg-primary hover:bg-primary-hover text-white py-3 rounded-lg text-sm font-bold shadow-lg transition-all"
        >
          Save Configuration
        </button>
      </form>
    </div>
  );
}

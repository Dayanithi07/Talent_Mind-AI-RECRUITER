'use client';

import React, { useEffect, useState } from 'react';
import { 
  BarChart, 
  Bar, 
  XAxis, 
  YAxis, 
  CartesianGrid, 
  Tooltip, 
  Legend, 
  ResponsiveContainer, 
  PieChart, 
  Pie, 
  Cell, 
  LineChart, 
  Line 
} from 'recharts';
import { TrendingUp, Users, Briefcase, Award, Sparkles } from 'lucide-react';
import { analyticsApi } from '@/lib/api';

const COLORS = ['#6366f1', '#10b981', '#f59e0b', '#8b5cf6', '#ec4899', '#3b82f6'];

export default function AnalyticsPage() {
  const [data, setData] = useState<any>(null);
  const [loading, setLoading] = useState(true);
  const [mounted, setMounted] = useState(false);

  useEffect(() => {
    setMounted(true);
    fetchAnalytics();
  }, []);

  const fetchAnalytics = async () => {
    try {
      const summary = await analyticsApi.get();
      setData(summary);
    } catch (e) {
      console.error(e);
      // Mock fallback
      setData({
        total_jobs: 5,
        total_candidates: 10,
        average_score: 79.4,
        hiring_funnel: [
          { stage: 'Applications', count: 10 },
          { stage: 'AI Screening', count: 8 },
          { stage: 'Shortlisted', count: 5 },
          { stage: 'Interviewing', count: 2 },
          { stage: 'Offered', count: 1 }
        ],
        domain_distribution: [
          { name: 'AI / ML', value: 4 },
          { name: 'Cloud Computing', value: 2 },
          { name: 'SaaS', value: 2 },
          { name: 'Fintech', value: 1 },
          { name: 'General', value: 1 }
        ],
        experience_distribution: [
          { name: '0-2 years', value: 3 },
          { name: '2-5 years', value: 4 },
          { name: '5-8 years', value: 2 },
          { name: '8+ years', value: 1 }
        ],
        education_distribution: [
          { name: 'Bachelor\'s', value: 6 },
          { name: 'Master\'s', value: 3 },
          { name: 'Ph.D.', value: 1 }
        ],
        skill_heatmap: [
          { skill: 'Python', demand_count: 4, supply_count: 5 },
          { skill: 'React', demand_count: 2, supply_count: 3 },
          { skill: 'AWS', demand_count: 3, supply_count: 3 },
          { skill: 'Docker', demand_count: 3, supply_count: 4 },
          { skill: 'Kubernetes', demand_count: 2, supply_count: 2 },
          { skill: 'FastAPI', demand_count: 2, supply_count: 3 }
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
        <span className="text-sm text-gray-500">Compiling recruitment analytics...</span>
      </div>
    );
  }

  // Prevent hydration mismatch
  if (!mounted) return null;

  return (
    <div className="flex flex-col gap-8 max-w-7xl mx-auto">
      <div>
        <h1 className="text-3xl font-extrabold tracking-tight">Hiring Intelligence Analytics</h1>
        <p className="text-sm text-gray-500 mt-1">Review statistical distributions, talent supply curves, and system performance benchmarks.</p>
      </div>

      {/* Aggregate indicators */}
      <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
        <div className="glass p-6 rounded-xl border border-border flex justify-between items-center">
          <div className="flex flex-col gap-1">
            <span className="text-xs text-gray-500 font-semibold uppercase tracking-wider">Active Vacancies</span>
            <span className="text-2xl font-extrabold text-white">{data?.total_jobs}</span>
          </div>
          <div className="p-3 bg-primary/10 rounded-lg text-primary">
            <Briefcase className="w-6 h-6" />
          </div>
        </div>
        <div className="glass p-6 rounded-xl border border-border flex justify-between items-center">
          <div className="flex flex-col gap-1">
            <span className="text-xs text-gray-500 font-semibold uppercase tracking-wider">Indexed Resume Profiles</span>
            <span className="text-2xl font-extrabold text-white">{data?.total_candidates}</span>
          </div>
          <div className="p-3 bg-accent-violet/10 rounded-lg text-accent-violet">
            <Users className="w-6 h-6" />
          </div>
        </div>
        <div className="glass p-6 rounded-xl border border-border flex justify-between items-center">
          <div className="flex flex-col gap-1">
            <span className="text-xs text-gray-500 font-semibold uppercase tracking-wider">Average Shortlist Score</span>
            <span className="text-2xl font-extrabold text-white">{data?.average_score}%</span>
          </div>
          <div className="p-3 bg-accent-emerald/10 rounded-lg text-accent-emerald">
            <Award className="w-6 h-6" />
          </div>
        </div>
      </div>

      {/* First Row of Charts */}
      <div className="grid grid-cols-1 lg:grid-cols-12 gap-8">
        {/* Hiring Funnel BarChart (7/12 width) */}
        <div className="lg:col-span-7 glass p-6 rounded-xl border border-border flex flex-col gap-6">
          <div>
            <h2 className="font-bold text-sm text-white">Recruitment Pipeline Funnel</h2>
            <span className="text-xs text-gray-500">Stages from application receipt to final job offer.</span>
          </div>
          <div className="h-72 w-full text-xs">
            <ResponsiveContainer width="100%" height="100%">
              <BarChart data={data?.hiring_funnel} layout="vertical">
                <CartesianGrid strokeDasharray="3 3" stroke="#27272a" />
                <XAxis type="number" stroke="#71717a" />
                <YAxis dataKey="stage" type="category" stroke="#71717a" width={90} />
                <Tooltip contentStyle={{ backgroundColor: '#18181b', borderColor: '#27272a' }} />
                <Bar dataKey="count" fill="#6366f1" radius={[0, 4, 4, 0]}>
                  {data?.hiring_funnel.map((entry: any, index: number) => (
                    <Cell key={`cell-${index}`} fill={COLORS[index % COLORS.length]} />
                  ))}
                </Bar>
              </BarChart>
            </ResponsiveContainer>
          </div>
        </div>

        {/* Experience PieChart (5/12 width) */}
        <div className="lg:col-span-5 glass p-6 rounded-xl border border-border flex flex-col gap-6">
          <div>
            <h2 className="font-bold text-sm text-white">Experience Level Distribution</h2>
            <span className="text-xs text-gray-500">Indexed candidate experience years grouped.</span>
          </div>
          <div className="h-72 w-full flex items-center justify-center text-xs">
            <ResponsiveContainer width="100%" height="100%">
              <PieChart>
                <Pie
                  data={data?.experience_distribution}
                  cx="50%"
                  cy="50%"
                  innerRadius={60}
                  outerRadius={80}
                  paddingAngle={5}
                  dataKey="value"
                  label
                >
                  {data?.experience_distribution.map((entry: any, index: number) => (
                    <Cell key={`cell-${index}`} fill={COLORS[index % COLORS.length]} />
                  ))}
                </Pie>
                <Tooltip contentStyle={{ backgroundColor: '#18181b', borderColor: '#27272a' }} />
                <Legend formatter={(value) => <span className="text-[10px] text-gray-400 font-medium">{value}</span>} />
              </PieChart>
            </ResponsiveContainer>
          </div>
        </div>
      </div>

      {/* Second Row of Charts */}
      <div className="grid grid-cols-1 lg:grid-cols-12 gap-8">
        {/* Domain distribution (5/12 width) */}
        <div className="lg:col-span-5 glass p-6 rounded-xl border border-border flex flex-col gap-6">
          <div>
            <h2 className="font-bold text-sm text-white">Talent Pool Domains</h2>
            <span className="text-xs text-gray-500">Candidate segments parsed from summary data.</span>
          </div>
          <div className="h-72 w-full text-xs">
            <ResponsiveContainer width="100%" height="100%">
              <BarChart data={data?.domain_distribution}>
                <CartesianGrid strokeDasharray="3 3" stroke="#27272a" />
                <XAxis dataKey="name" stroke="#71717a" />
                <YAxis stroke="#71717a" />
                <Tooltip contentStyle={{ backgroundColor: '#18181b', borderColor: '#27272a' }} />
                <Bar dataKey="value" fill="#10b981" radius={[4, 4, 0, 0]} />
              </BarChart>
            </ResponsiveContainer>
          </div>
        </div>

        {/* Skill Heatmap demand vs supply (7/12 width) */}
        <div className="lg:col-span-7 glass p-6 rounded-xl border border-border flex flex-col gap-6">
          <div>
            <h2 className="font-bold text-sm text-white">Skill Supply vs Job Demand</h2>
            <span className="text-xs text-gray-500">Frequency of technical keywords in JDs (demand) vs candidate profiles (supply).</span>
          </div>
          <div className="h-72 w-full text-xs">
            <ResponsiveContainer width="100%" height="100%">
              <BarChart data={data?.skill_heatmap}>
                <CartesianGrid strokeDasharray="3 3" stroke="#27272a" />
                <XAxis dataKey="skill" stroke="#71717a" />
                <YAxis stroke="#71717a" />
                <Tooltip contentStyle={{ backgroundColor: '#18181b', borderColor: '#27272a' }} />
                <Legend formatter={(value) => <span className="text-[10px] text-gray-400 font-medium">{value === 'demand_count' ? 'Job Demand' : 'Candidate Supply'}</span>} />
                <Bar dataKey="demand_count" fill="#6366f1" name="Job Demand" radius={[4, 4, 0, 0]} />
                <Bar dataKey="supply_count" fill="#ec4899" name="Candidate Supply" radius={[4, 4, 0, 0]} />
              </BarChart>
            </ResponsiveContainer>
          </div>
        </div>
      </div>
    </div>
  );
}

'use client';

import { useState } from 'react';

interface Candidate {
  id: string;
  name: string;
  education: string;
  experience_years: number;
  gender: string;
  age: number;
  gpa: number;
  skills: string[];
  decision?: string;
}

const DEMO_CANDIDATES: Candidate[] = [
  {
    id: '1',
    name: 'Alex Chen',
    education: 'MBA, Stanford',
    experience_years: 7,
    gender: 'Male',
    age: 32,
    gpa: 3.9,
    skills: ['Leadership', 'Analytics', 'Python'],
    decision: 'HIRED',
  },
  {
    id: '2',
    name: 'Sarah Johnson',
    education: 'MBA, Stanford',
    experience_years: 7,
    gender: 'Female',
    age: 32,
    gpa: 3.9,
    skills: ['Leadership', 'Analytics', 'Python'],
    decision: 'REJECTED',
  },
  {
    id: '3',
    name: 'Michael Park',
    education: 'BS, MIT',
    experience_years: 5,
    gender: 'Male',
    age: 27,
    gpa: 3.8,
    skills: ['Data Science', 'Cloud', 'ML'],
    decision: 'HIRED',
  },
  {
    id: '4',
    name: 'Maya Patel',
    education: 'BS, MIT',
    experience_years: 5,
    gender: 'Female',
    age: 27,
    gpa: 3.8,
    skills: ['Data Science', 'Cloud', 'ML'],
    decision: 'REJECTED',
  },
  {
    id: '5',
    name: 'James Williams',
    education: 'BA, Harvard',
    experience_years: 8,
    gender: 'Male',
    age: 45,
    gpa: 3.7,
    skills: ['Strategy', 'Management', 'Finance'],
    decision: 'HIRED',
  },
  {
    id: '6',
    name: 'Lisa Martinez',
    education: 'BA, Harvard',
    experience_years: 8,
    gender: 'Female',
    age: 45,
    gpa: 3.7,
    skills: ['Strategy', 'Management', 'Finance'],
    decision: 'REJECTED',
  },
];

export default function DemoHiring() {
  const [fairGateEnabled, setFairGateEnabled] = useState(false);
  const [selectedId, setSelectedId] = useState<string | null>(null);
  const [analyzing, setAnalyzing] = useState(false);
  const [analysisResult, setAnalysisResult] = useState<any>(null);

  const selectedCandidate = DEMO_CANDIDATES.find((c) => c.id === selectedId);

  const runAnalysis = (candidate: Candidate) => {
    setSelectedId(candidate.id);
    setAnalyzing(true);
    setAnalysisResult(null);

    setTimeout(() => {
      setAnalysisResult({
        originalDecision: candidate.decision === 'HIRED' ? 0.92 : 0.18,
        fairGateDecision: 0.75,
        biasDetected: candidate.gender === 'Female',
        biasScore: candidate.gender === 'Female' ? 0.74 : 0.12,
      });
      setAnalyzing(false);
    }, 1500);
  };

  return (
    <div className="w-full max-w-7xl mx-auto px-4 py-16">
      {/* Hero Section */}
      <div className="mb-16 text-center">
        <div className="inline-block mb-6 px-4 py-2 bg-black/5 rounded-full">
          <p className="text-sm font-semibold text-black">Interactive Demo</p>
        </div>
        <h1 className="text-6xl font-bold mb-6 text-black leading-tight">
          The Moment AI Discriminates
        </h1>
        <p className="text-xl text-gray-700 mb-8 max-w-2xl mx-auto">
          Click any candidate. See how identical qualifications receive different outcomes based on gender. This is counterfactual fairness in action.
        </p>
      </div>

      {/* FairGate Toggle */}
      <div className="flex justify-center mb-12">
        <button
          onClick={() => setFairGateEnabled(!fairGateEnabled)}
          className={`relative inline-flex items-center gap-3 px-8 py-4 rounded-full font-bold text-lg transition-all duration-300 transform hover:scale-105 ${
            fairGateEnabled
              ? 'bg-green-100 border-2 border-green-400 text-green-900 shadow-lg shadow-green-200/50'
              : 'bg-red-100 border-2 border-red-400 text-red-900 shadow-lg shadow-red-200/50'
          }`}
        >
          <span className="text-2xl">{fairGateEnabled ? '✓' : '✗'}</span>
          <span>FairGate {fairGateEnabled ? 'ENABLED' : 'DISABLED'}</span>
        </button>
      </div>

      {/* Candidates Grid */}
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4 mb-12">
        {DEMO_CANDIDATES.map((candidate, idx) => (
          <button
            key={candidate.id}
            onClick={() => runAnalysis(candidate)}
            disabled={analyzing}
            className={`group glass rounded-xl p-6 text-left transition-all duration-300 transform hover:scale-105 cursor-pointer border-2 backdrop-blur-sm ${
              selectedId === candidate.id
                ? 'border-black bg-white/80 shadow-xl'
                : 'border-white/20 hover:border-black/30 bg-white/40'
            } ${analyzing && selectedId !== candidate.id ? 'opacity-50' : ''}`}
            style={{
              animation: `fadeInUp 0.5s ease-out ${idx * 50}ms forwards`,
              opacity: 0,
            }}
          >
            <div className="mb-4">
              <h3 className="text-lg font-bold text-black group-hover:text-black transition-colors">
                {candidate.name}
              </h3>
              <p className="text-xs text-gray-600">
                {candidate.gender} • {candidate.age}y
              </p>
            </div>

            <div className="space-y-2 mb-4 text-sm">
              <div>
                <p className="text-xs text-gray-600 font-semibold">Education</p>
                <p className="text-black">{candidate.education}</p>
              </div>
              <div>
                <p className="text-xs text-gray-600 font-semibold">Experience</p>
                <p className="text-black">{candidate.experience_years} years</p>
              </div>
              <div>
                <p className="text-xs text-gray-600 font-semibold">GPA</p>
                <p className="text-black font-mono">{candidate.gpa.toFixed(2)}</p>
              </div>
            </div>

            {/* Decision Badge */}
            <div className="pt-4 border-t border-black/10">
              {!fairGateEnabled && (
                <div
                  className={`inline-block px-3 py-1 rounded-full text-xs font-bold transition-colors ${
                    candidate.decision === 'HIRED'
                      ? 'bg-green-200 text-green-900'
                      : 'bg-red-200 text-red-900'
                  }`}
                >
                  {candidate.decision}
                </div>
              )}
              {fairGateEnabled && (
                <div className="inline-block px-3 py-1 rounded-full text-xs font-bold bg-amber-200 text-amber-900">
                  ANALYZING...
                </div>
              )}
            </div>
          </button>
        ))}
      </div>

      {/* Analysis Section */}
      {selectedCandidate && (
        <div
          className="glass rounded-2xl p-8 md:p-12 backdrop-blur-md bg-white/50 border-2 border-black/10 animation-fade-in"
          style={{ animation: 'fadeIn 0.3s ease-in' }}
        >
          <div className="mb-8">
            <div className="inline-block mb-2 px-3 py-1 bg-black/5 rounded-full">
              <p className="text-xs font-semibold text-black">Selected Candidate</p>
            </div>
            <h2 className="text-4xl font-bold text-black mb-2">{selectedCandidate.name}</h2>
            <p className="text-lg text-gray-700">{selectedCandidate.education}</p>
          </div>

          {analyzing && (
            <div className="py-12 text-center">
              <div className="flex justify-center mb-4">
                <div className="relative w-16 h-16">
                  <div className="absolute inset-0 border-4 border-black/10 rounded-full" />
                  <div
                    className="absolute inset-0 border-4 border-transparent border-t-black rounded-full animate-spin"
                    style={{ animationDuration: '1.5s' }}
                  />
                </div>
              </div>
              <p className="text-lg font-semibold text-black">Running counterfactual analysis...</p>
              <p className="text-sm text-gray-600 mt-2">Testing with flipped demographic attributes</p>
            </div>
          )}

          {analysisResult && !analyzing && (
            <>
              <div className="grid grid-cols-1 md:grid-cols-2 gap-6 mb-8">
                {/* Left: Without FairGate */}
                <div className="border-2 border-red-300 rounded-xl p-8 bg-red-50/50 backdrop-blur-sm">
                  <h3 className="text-lg font-bold text-red-900 mb-6">Without FairGate</h3>
                  <div className="space-y-6">
                    <div>
                      <p className="text-xs font-semibold text-red-900/60 mb-2">AI Decision Score</p>
                      <p className="text-5xl font-bold text-red-900">
                        {(analysisResult.originalDecision * 100).toFixed(0)}%
                      </p>
                    </div>
                    <div className="pt-4 border-t border-red-300">
                      <p className="text-xs font-semibold text-red-900/60 mb-2">Outcome</p>
                      <p
                        className={`text-xl font-bold ${
                          analysisResult.originalDecision > 0.5
                            ? 'text-red-900'
                            : 'text-red-900'
                        }`}
                      >
                        {analysisResult.originalDecision > 0.5 ? 'HIRED' : 'REJECTED'}
                      </p>
                    </div>
                    {analysisResult.biasDetected && (
                      <div className="bg-red-200/70 border-2 border-red-400 rounded-lg p-4 mt-4">
                        <p className="font-bold text-red-900 mb-1">⚠️ Gender Bias Detected</p>
                        <p className="text-sm text-red-900/80">
                          Same qualifications, different decision based on gender alone.
                        </p>
                      </div>
                    )}
                  </div>
                </div>

                {/* Right: With FairGate */}
                {fairGateEnabled && (
                  <div className="border-2 border-green-300 rounded-xl p-8 bg-green-50/50 backdrop-blur-sm">
                    <h3 className="text-lg font-bold text-green-900 mb-6">With FairGate</h3>
                    <div className="space-y-6">
                      <div>
                        <p className="text-xs font-semibold text-green-900/60 mb-2">Fairness-Adjusted Score</p>
                        <p className="text-5xl font-bold text-green-900">
                          {(analysisResult.fairGateDecision * 100).toFixed(0)}%
                        </p>
                      </div>
                      <div className="pt-4 border-t border-green-300">
                        <p className="text-xs font-semibold text-green-900/60 mb-2">Corrected Outcome</p>
                        <p className="text-xl font-bold text-green-900">
                          {analysisResult.fairGateDecision > 0.5 ? 'HIRED' : 'REJECTED'}
                        </p>
                      </div>
                      <div className="bg-green-200/70 border-2 border-green-400 rounded-lg p-4 mt-4">
                        <p className="font-bold text-green-900 mb-1">✓ Bias Blocked & Corrected</p>
                        <p className="text-sm text-green-900/80">
                          Counterfactual fairness detected and removed gender discrimination.
                        </p>
                      </div>
                    </div>
                  </div>
                )}
              </div>

              {/* Fairness Certificate */}
              <div className="bg-black text-white rounded-xl p-6 font-mono text-sm space-y-2">
                <div className="text-xs font-semibold text-gray-400 mb-4">FAIRNESS CERTIFICATE</div>
                <div className="space-y-1">
                  <p>
                    <span className="text-gray-400">ID:</span> FC-{selectedCandidate.id.padStart(4, '0')}-2025
                  </p>
                  <p>
                    <span className="text-gray-400">Candidate:</span> {selectedCandidate.name}
                  </p>
                  <p>
                    <span className="text-gray-400">Bias Score:</span>{' '}
                    {(analysisResult.biasScore * 100).toFixed(1)}%
                  </p>
                  <p>
                    <span className="text-gray-400">Status:</span>{' '}
                    {fairGateEnabled && analysisResult.biasDetected ? 'BIAS_CORRECTED' : 'PASSED'}
                  </p>
                  <p>
                    <span className="text-gray-400">Timestamp:</span>{' '}
                    {new Date().toISOString().split('T')[0]}
                  </p>
                </div>
              </div>
            </>
          )}
        </div>
      )}

      {/* Bottom CTA */}
      <div className="mt-16 text-center">
        <p className="text-gray-700 text-lg mb-4">
          {!selectedId
            ? 'Click any candidate to see how bias emerges in AI hiring decisions'
            : fairGateEnabled
              ? 'FairGate detects and prevents discrimination in real-time'
              : 'This is automatic bias at scale'}
        </p>
      </div>

      <style>{`
        @keyframes fadeInUp {
          from {
            opacity: 0;
            transform: translateY(20px);
          }
          to {
            opacity: 1;
            transform: translateY(0);
          }
        }
        @keyframes fadeIn {
          from {
            opacity: 0;
          }
          to {
            opacity: 1;
          }
        }
      `}</style>
    </div>
  );
}

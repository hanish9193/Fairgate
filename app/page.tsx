'use client';

import Header from '@/components/Header';
import DemoHiring from '@/components/DemoHiring';

export default function Home() {
  return (
    <main className="min-h-screen bg-white text-black">
      <Header />

      {/* Main Demo Section */}
      <div className="relative w-full">
        {/* Subtle animated background */}
        <div className="absolute inset-0 overflow-hidden pointer-events-none">
          <div className="absolute top-0 left-1/4 w-96 h-96 bg-gradient-to-br from-black/4 to-transparent rounded-full blur-3xl opacity-40" />
          <div className="absolute bottom-20 right-1/4 w-96 h-96 bg-gradient-to-tl from-black/3 to-transparent rounded-full blur-3xl opacity-30" />
        </div>

        {/* Demo Content */}
        <div className="relative z-10">
          <DemoHiring />
        </div>
      </div>

      {/* Closing Section */}
      <footer className="border-t border-black/10 mt-20 py-16 bg-white">
        <div className="max-w-7xl mx-auto px-4 text-center">
          <div className="mb-8">
            <h2 className="text-4xl font-bold text-black mb-6">Why FairGate?</h2>
            <p className="text-lg text-gray-700 mb-8 max-w-2xl mx-auto leading-relaxed">
              Thousands of AI systems make hiring, lending, and parole decisions every day. Without FairGate, they discriminate at scale. With it, discrimination is mathematically proven and blocked in real-time.
            </p>
          </div>

          <div className="grid grid-cols-1 md:grid-cols-3 gap-6 mb-12 max-w-4xl mx-auto">
            <div className="glass rounded-lg p-6 backdrop-blur-sm bg-white/50 border border-black/10">
              <p className="text-xs font-bold text-black uppercase tracking-wider mb-2">Feature</p>
              <p className="font-semibold text-black">Counterfactual Fairness</p>
              <p className="text-sm text-gray-600 mt-2">Mathematically proves bias exists by testing what would happen if demographics changed</p>
            </div>
            <div className="glass rounded-lg p-6 backdrop-blur-sm bg-white/50 border border-black/10">
              <p className="text-xs font-bold text-black uppercase tracking-wider mb-2">Feature</p>
              <p className="font-semibold text-black">Real-Time Intervention</p>
              <p className="text-sm text-gray-600 mt-2">Blocks biased decisions before they happen, not after analysis or complaints</p>
            </div>
            <div className="glass rounded-lg p-6 backdrop-blur-sm bg-white/50 border border-black/10">
              <p className="text-xs font-bold text-black uppercase tracking-wider mb-2">Feature</p>
              <p className="font-semibold text-black">Compliance Ready</p>
              <p className="text-sm text-gray-600 mt-2">Generates audit-ready fairness certificates for regulatory compliance</p>
            </div>
          </div>

          <div className="text-sm text-gray-600">
            <p className="mb-2">FairGate © 2025</p>
            <p>Submitted to Google Solution Challenge 2025 • Unbiased AI Decision Track</p>
          </div>
        </div>
      </footer>
    </main>
  );
}

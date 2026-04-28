'use client';

export default function Header() {
  return (
    <header className="sticky top-0 z-50 backdrop-blur-xl bg-white/30 border-b border-black/10">
      <div className="max-w-7xl mx-auto px-4 py-5">
        <div className="flex items-center justify-between">
          <div>
            <div className="flex items-baseline gap-2">
              <h1 className="text-3xl font-black text-black tracking-tight">FairGate</h1>
              <span className="text-xs font-bold text-gray-500 uppercase tracking-widest">Demo</span>
            </div>
            <p className="text-xs text-gray-600 mt-1.5 font-semibold">Counterfactual Fairness Engine</p>
          </div>
          <div className="text-right text-xs">
            <p className="font-bold text-black">Google Solution Challenge 2025</p>
            <p className="text-gray-600 mt-0.5">Unbiased AI Decision Track</p>
          </div>
        </div>
      </div>
    </header>
  );
}

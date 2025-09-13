import { SherlockTool } from "@/components/tools/SherlockTool";
import { WhoisTool } from "@/components/tools/WhoisTool";

function App() {
  return (
    <div className="min-h-screen bg-slate-950 text-slate-50 flex flex-col items-center p-4 sm:p-8">
      <header className="w-full max-w-4xl mb-8">
        <h1 className="text-4xl font-bold text-center">Oráculo</h1>
        <p className="text-center text-slate-400">Your Open-Source Intelligence Dashboard</p>
      </header>
      <main className="w-full flex flex-col items-center space-y-8">
        <WhoisTool />
        <SherlockTool />
      </main>
    </div>
  );
}

export default App;

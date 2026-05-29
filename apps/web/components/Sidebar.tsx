import Link from "next/link";

export default function Sidebar() {
  return (
    <aside className="w-64 bg-slate-900 text-white flex flex-col h-screen fixed top-0 left-0">
      <div className="p-6">
        <h1 className="text-xl font-bold tracking-wider">StudyTranscriber</h1>
        <span className="text-xs text-slate-400">Local Edition</span>
      </div>
      <nav className="flex-1 px-4 space-y-2">
        <Link href="/" className="block px-4 py-2 rounded bg-slate-800 text-white hover:bg-slate-700 transition">
          Dashboard
        </Link>
        <Link href="/new" className="block px-4 py-2 rounded text-slate-300 hover:bg-slate-700 hover:text-white transition">
          New Transcription
        </Link>
        <Link href="/settings" className="block px-4 py-2 rounded text-slate-300 hover:bg-slate-700 hover:text-white transition">
          Settings
        </Link>
      </nav>
      <div className="p-6 border-t border-slate-800">
        <div className="text-xs text-slate-500">
          Privacy-First • Local Processing
        </div>
      </div>
    </aside>
  );
}

"use client";

import { useEffect, useState } from "react";
import Link from "next/link";
import { fetchJobs } from "@/lib/api";

export default function Home() {
  const [jobs, setJobs] = useState<any[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    fetchJobs()
      .then((data) => setJobs(data))
      .catch((err) => setError(err.message))
      .finally(() => setLoading(false));
  }, []);

  return (
    <div className="space-y-6">
      <header className="flex justify-between items-center">
        <div>
          <h1 className="text-3xl font-bold">Dashboard</h1>
          <p className="text-slate-500 mt-1">Manage your local transcription jobs.</p>
        </div>
        <Link href="/new" className="bg-blue-600 text-white px-4 py-2 rounded-md hover:bg-blue-700 transition font-medium">
          + New Job
        </Link>
      </header>

      {loading ? (
        <div className="text-slate-500">Loading jobs...</div>
      ) : error ? (
        <div className="text-red-500 bg-red-50 p-4 rounded-md border border-red-200">
          Error: {error}. Please ensure the backend is running.
        </div>
      ) : jobs.length === 0 ? (
        <section className="bg-white border border-slate-200 rounded-lg p-8 text-center mt-12 shadow-sm">
          <h2 className="text-xl font-semibold text-slate-700">No transcription jobs yet</h2>
          <p className="text-slate-500 mt-2 mb-6 max-w-md mx-auto">
            Start transcribing your study materials locally and privately using whisper.cpp.
          </p>
          <Link href="/new" className="bg-slate-900 text-white px-6 py-3 rounded-md hover:bg-slate-800 transition font-medium inline-block">
            Create New Transcription
          </Link>
        </section>
      ) : (
        <div className="grid gap-4">
          {jobs.map((job) => (
            <div key={job.id} className="bg-white border border-slate-200 p-4 rounded-lg flex items-center justify-between shadow-sm hover:shadow-md transition">
              <div>
                <Link href={`/jobs/${job.id}`} className="text-lg font-semibold text-blue-600 hover:underline">
                  {job.title}
                </Link>
                <div className="flex gap-4 text-sm text-slate-500 mt-1">
                  <span>{job.language.toUpperCase()}</span>
                  <span>•</span>
                  <span>{job.status}</span>
                  <span>•</span>
                  <span>{new Date(job.created_at).toLocaleDateString()}</span>
                </div>
              </div>
              <div className="text-right">
                <div className="text-sm font-medium">{job.progress}%</div>
                <div className="text-xs text-slate-400">{job.current_step}</div>
              </div>
            </div>
          ))}
        </div>
      )}
    </div>
  );
}

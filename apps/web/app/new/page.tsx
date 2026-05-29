"use client";

import { useState } from "react";
import { useRouter } from "next/navigation";
import { createJob } from "@/lib/api";

export default function NewJobPage() {
  const router = useRouter();
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const [inputType, setInputType] = useState("file_video");
  const [language, setLanguage] = useState("en");

  const handleSubmit = async (e: React.FormEvent<HTMLFormElement>) => {
    e.preventDefault();
    setLoading(true);
    setError(null);

    const formData = new FormData(e.currentTarget);
    
    try {
      await createJob(formData);
      router.push("/");
    } catch (err: any) {
      setError(err.message);
      setLoading(false);
    }
  };

  return (
    <div className="max-w-2xl mx-auto space-y-6">
      <header>
        <h1 className="text-3xl font-bold">New Transcription</h1>
        <p className="text-slate-500 mt-1">
          This app processes files locally on your device. Do not use it to redistribute copyrighted material. 
          Use it for private study and allowed educational purposes only.
        </p>
        <p className="text-slate-500 mt-1 text-sm rtl:block hidden" dir="rtl">
          هذا التطبيق يعالج الملفات محليًا على جهازك. لا تستخدمه لإعادة نشر مواد محمية بحقوق النشر. استخدمه للدراسة الشخصية والأغراض التعليمية المسموحة فقط.
        </p>
      </header>

      {error && (
        <div className="bg-red-50 text-red-600 p-4 rounded-md border border-red-200">
          {error}
        </div>
      )}

      <form onSubmit={handleSubmit} className="bg-white border border-slate-200 rounded-lg p-6 space-y-6">
        
        <div>
          <label className="block text-sm font-medium text-slate-700 mb-1">Title</label>
          <input required type="text" name="title" className="w-full border border-slate-300 rounded p-2 focus:ring-2 focus:ring-blue-500 outline-none" placeholder="e.g. Chapter 1 Lecture" />
        </div>

        <div>
          <label className="block text-sm font-medium text-slate-700 mb-1">Input Type</label>
          <select 
            name="input_type" 
            value={inputType} 
            onChange={(e) => setInputType(e.target.value)}
            className="w-full border border-slate-300 rounded p-2 focus:ring-2 focus:ring-blue-500 outline-none"
          >
            <option value="file_video">Video File</option>
            <option value="file_audio">Audio File</option>
            <option value="url">URL (Optional)</option>
          </select>
        </div>

        {inputType === "url" ? (
          <div>
            <label className="block text-sm font-medium text-slate-700 mb-1">Source URL</label>
            <input required type="url" name="source_url" className="w-full border border-slate-300 rounded p-2 focus:ring-2 focus:ring-blue-500 outline-none" placeholder="https://..." />
            <p className="text-xs text-slate-500 mt-1">
              URL input is optional. Use it only for content you are allowed to access and process for personal educational use.
            </p>
          </div>
        ) : (
          <div>
            <label className="block text-sm font-medium text-slate-700 mb-1">File Upload</label>
            <input required type="file" name="file" className="w-full border border-slate-300 rounded p-2 text-sm" />
          </div>
        )}

        <div className="grid grid-cols-2 gap-4">
          <div>
            <label className="block text-sm font-medium text-slate-700 mb-1">Language</label>
            <select 
              name="language" 
              value={language}
              onChange={(e) => setLanguage(e.target.value)}
              className="w-full border border-slate-300 rounded p-2 focus:ring-2 focus:ring-blue-500 outline-none"
            >
              <option value="en">English</option>
              <option value="ar">Arabic</option>
              <option value="auto_ar_en">Auto Detect (Ar/En)</option>
            </select>
          </div>

          <div>
            <label className="block text-sm font-medium text-slate-700 mb-1">Transcription Mode</label>
            <select name="transcription_mode" className="w-full border border-slate-300 rounded p-2 focus:ring-2 focus:ring-blue-500 outline-none">
              <option value="fast">Fast</option>
              <option value="balanced" selected>Balanced</option>
              <option value="accurate">Accurate</option>
            </select>
          </div>
        </div>

        <div>
          <label className="block text-sm font-medium text-slate-700 mb-1">Whisper Model</label>
          <select name="whisper_model" className="w-full border border-slate-300 rounded p-2 focus:ring-2 focus:ring-blue-500 outline-none">
            {language === "en" ? (
              <>
                <option value="tiny.en">tiny.en</option>
                <option value="base.en">base.en</option>
                <option value="small.en" selected>small.en (Recommended)</option>
                <option value="medium.en">medium.en</option>
              </>
            ) : (
              <>
                <option value="tiny">tiny</option>
                <option value="base">base</option>
                <option value="small" selected>small (Recommended)</option>
                <option value="medium">medium</option>
              </>
            )}
          </select>
        </div>

        <div className="pt-4 border-t border-slate-200 flex justify-end gap-3">
          <button type="button" onClick={() => router.back()} className="px-4 py-2 rounded text-slate-600 hover:bg-slate-100 transition">
            Cancel
          </button>
          <button type="submit" disabled={loading} className="bg-blue-600 text-white px-6 py-2 rounded shadow hover:bg-blue-700 transition disabled:opacity-50">
            {loading ? "Creating..." : "Start Transcription"}
          </button>
        </div>

      </form>
    </div>
  );
}

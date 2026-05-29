export const API_BASE_URL = "http://localhost:8000";

export async function fetchJobs() {
  const res = await fetch(`${API_BASE_URL}/jobs`, { cache: 'no-store' });
  if (!res.ok) throw new Error("Failed to fetch jobs");
  return res.json();
}

export async function createJob(formData: FormData) {
  const res = await fetch(`${API_BASE_URL}/jobs`, {
    method: "POST",
    body: formData,
  });
  if (!res.ok) {
    const error = await res.json();
    throw new Error(error.detail || "Failed to create job");
  }
  return res.json();
}

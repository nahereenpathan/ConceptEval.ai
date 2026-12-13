import type { ReviewReport, ReviewRequestPayload } from "../types/review";

const API_BASE_URL = import.meta.env.VITE_API_BASE_URL ?? "http://localhost:8000";

export class ApiError extends Error {
  status: number;

  constructor(message: string, status: number) {
    super(message);
    this.status = status;
  }
}

export async function submitReview(payload: ReviewRequestPayload): Promise<ReviewReport> {
  const response = await fetch(`${API_BASE_URL}/api/review`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(payload),
  });

  if (!response.ok) {
    const body = await response.json().catch(() => ({}));
    throw new ApiError(body.detail ?? `Request failed with status ${response.status}`, response.status);
  }

  return response.json();
}

import { useCallback, useState } from "react";

import { ApiError, submitReview } from "../api/client";
import type { ReviewReport, ReviewRequestPayload } from "../types/review";

interface UseReviewSubmitResult {
  report: ReviewReport | null;
  isLoading: boolean;
  error: string | null;
  submit: (payload: ReviewRequestPayload) => Promise<void>;
  reset: () => void;
}

export function useReviewSubmit(): UseReviewSubmitResult {
  const [report, setReport] = useState<ReviewReport | null>(null);
  const [isLoading, setIsLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const submit = useCallback(async (payload: ReviewRequestPayload) => {
    setIsLoading(true);
    setError(null);
    try {
      const result = await submitReview(payload);
      setReport(result);
    } catch (err) {
      setError(err instanceof ApiError ? err.message : "Something went wrong reaching the review service.");
    } finally {
      setIsLoading(false);
    }
  }, []);

  const reset = useCallback(() => {
    setReport(null);
    setError(null);
  }, []);

  return { report, isLoading, error, submit, reset };
}

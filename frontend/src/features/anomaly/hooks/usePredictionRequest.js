import { useState } from "react";

export function usePredictionRequest() {
  const [result, setResult] = useState(null);
  const [error, setError] = useState(null);
  const [loading, setLoading] = useState(false);

  const runRequest = async (requestFn) => {
    setLoading(true);
    setError(null);
    setResult(null);

    try {
      const nextResult = await requestFn();
      setResult(nextResult);
    } catch (requestError) {
      console.error(requestError);
      setError(String(requestError));
    } finally {
      setLoading(false);
    }
  };

  return {
    result,
    error,
    loading,
    runRequest,
  };
}

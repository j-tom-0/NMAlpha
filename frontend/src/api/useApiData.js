import { useState, useEffect, useCallback, useRef } from 'react';

/**
 * Runs an async fetcher on mount (and whenever deps change), tracking
 * loading/error/data state. `fetcher` should be a stable-ish function
 * (e.g. wrapped in useCallback by the caller, or defined inline -- this
 * hook re-runs it whenever the deps array changes, same as useEffect).
 */
export function useApiData(fetcher, deps = []) {
  const [data, setData] = useState(null);
  const [error, setError] = useState(null);
  const [loading, setLoading] = useState(true);
  const requestId = useRef(0);

  const run = useCallback(() => {
    const id = ++requestId.current;
    setLoading(true);
    setError(null);
    fetcher()
      .then((result) => {
        if (id === requestId.current) {
          setData(result);
          setLoading(false);
        }
      })
      .catch((err) => {
        if (id === requestId.current) {
          setError(err);
          setLoading(false);
        }
      });
  }, deps); // eslint-disable-line react-hooks/exhaustive-deps

  useEffect(() => {
    run();
  }, [run]);

  return { data, error, loading, refetch: run };
}

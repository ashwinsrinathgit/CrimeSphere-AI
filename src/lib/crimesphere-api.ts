import { useQuery } from "@tanstack/react-query";

const API_BASE = import.meta.env.VITE_CRIMESPHERE_API_URL ?? "http://127.0.0.1:8010";

function buildUrl(path: string) {
  return `${API_BASE}${path.startsWith("/") ? path : `/${path}`}`;
}

export async function fetchCrimeSphere<T>(path: string): Promise<T> {
  const response = await fetch(buildUrl(path), {
    headers: {
      Accept: "application/json",
    },
  });

  if (!response.ok) {
    throw new Error(`CrimeSphere API request failed: ${response.status}`);
  }

  return response.json() as Promise<T>;
}

export async function postCrimeSphere<T>(path: string, body: unknown): Promise<T> {
  const response = await fetch(buildUrl(path), {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
      Accept: "application/json",
    },
    body: JSON.stringify(body),
  });

  if (!response.ok) {
    throw new Error(`CrimeSphere API request failed: ${response.status}`);
  }

  return response.json() as Promise<T>;
}

export function useCrimeSphereQuery<T>(queryKey: readonly unknown[], path: string, initialData: T) {
  return useQuery({
    queryKey: [...queryKey, path],
    queryFn: () => fetchCrimeSphere<T>(path),
    initialData,
    staleTime: 30_000,
    retry: 1,
  });
}

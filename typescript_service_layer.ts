interface ApiResponse<T> {
  data: T;
  success: boolean;
}

async function fetchJson<T>(url: string): Promise<ApiResponse<T>> {
  const res = await fetch(url);
  const data = await res.json();
  return { data, success: res.ok };
}

export { fetchJson, ApiResponse };

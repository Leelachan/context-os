const BASE_URL = "http://127.0.0.1:8000";

export async function getAnalytics() {
    const response = await fetch(`${BASE_URL}/prompt/analytics`);

    if (!response.ok) {
        throw new Error("Failed to fetch analytics");
    }

    return await response.json();
}
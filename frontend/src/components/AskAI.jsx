// src/components/AskAI.jsx
import React, { useState, useRef } from "react";

const API_BASE = import.meta.env.VITE_API_BASE || "";

export default function AskAI() {
  const [query, setQuery] = useState("");
  const [result, setResult] = useState("");
  const [audioSrc, setAudioSrc] = useState("");
  const [loading, setLoading] = useState(false);
  const audioRef = useRef(null);
  const lastObjectUrl = useRef(null);

  // Clean up object URL when replacing
  const setObjectUrl = (url) => {
    if (lastObjectUrl.current) {
      URL.revokeObjectURL(lastObjectUrl.current);
      lastObjectUrl.current = null;
    }
    if (url && url.startsWith("blob:")) lastObjectUrl.current = url;
    setAudioSrc(url);
  };

  const ask = async () => {
    if (!query.trim()) return alert("Type a question first.");

    setLoading(true);
    setResult("");
    setObjectUrl(""); // clear previous

    try {
      // 1) Ask AI
      const qRes = await fetch(`${API_BASE}/api/ai_query`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ query }),
      });
      if (!qRes.ok) throw new Error(`AI error ${qRes.status}`);
      const qJson = await qRes.json();
      const answer = qJson.result || qJson.answer || String(qJson);
      setResult(answer);

      // 2) Call TTS (expect either binary blob or JSON {status,file,...})
      const ttsRes = await fetch(
        `${API_BASE}/api/tts?text=${encodeURIComponent(answer)}`
      );

      // If the endpoint returns JSON with file path
      const contentType = ttsRes.headers.get("content-type") || "";
      if (contentType.includes("application/json")) {
        const meta = await ttsRes.json();
        // meta.file might be an absolute URL or a path like /audio/generated/tts_demo.mp3
        const filePath = meta.file;
        const url =
          filePath.startsWith("http") || filePath.startsWith("https")
            ? filePath
            : `${API_BASE}${filePath}`;
        setObjectUrl(url);
        // optionally autoplay
        setTimeout(() => audioRef.current?.play().catch(() => {}), 300);
      } else {
        // Otherwise assume binary audio -> create blob URL
        const blob = await ttsRes.blob();
        const blobUrl = URL.createObjectURL(blob);
        setObjectUrl(blobUrl);
        setTimeout(() => audioRef.current?.play().catch(() => {}), 300);
      }
    } catch (err) {
      console.error("AskAI error:", err);
      alert("AI/TTS request failed. See console for details.");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div style={{ padding: 16 }}>
      <h2>Ask Monexa (AI)</h2>

      <textarea
        value={query}
        onChange={(e) => setQuery(e.target.value)}
        placeholder="Ask e.g. How much did I spend on coffee this month?"
        style={{ width: "100%", minHeight: 100, padding: 8 }}
      />

      <div style={{ marginTop: 8, display: "flex", gap: 8 }}>
        <button
          onClick={ask}
          disabled={loading}
          style={{
            padding: "8px 12px",
            background: "#0e5fb8",
            color: "#fff",
            borderRadius: 6,
            border: "none",
            cursor: "pointer",
          }}
        >
          {loading ? "Thinking..." : "Ask"}
        </button>

        {audioSrc && (
          <button
            onClick={() => audioRef.current?.play()}
            style={{
              padding: "8px 12px",
              background: "#0e9a3b",
              color: "#fff",
              borderRadius: 6,
              border: "none",
              cursor: "pointer",
            }}
          >
            ▶️ Play
          </button>
        )}
      </div>

      {result && (
        <div style={{ marginTop: 16, background: "#f7f9fc", padding: 12, borderRadius: 8 }}>
          <strong>Answer:</strong>
          <div style={{ marginTop: 8 }}>{result}</div>

          {audioSrc && (
            <div style={{ marginTop: 12 }}>
              <audio ref={audioRef} controls src={audioSrc}>
                Your browser does not support audio playback.
              </audio>
            </div>
          )}
        </div>
      )}
    </div>
  );
}

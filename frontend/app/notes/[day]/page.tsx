"use client";

import { useState, useEffect } from "react";

export default function NotePage({ params }: { params: { day: string } }) {
  const [note, setNote] = useState<{ html_content: string } | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    const fetchNote = async () => {
      try {
        const response = await fetch(`/api/notes/${params.day}`);
        if (!response.ok) {
          throw new Error(`HTTP error! status: ${response.status}`);
        }
        const data = await response.json();
        setNote(data);
      } catch (e: any) {
        setError(`Failed to load note: ${e.message}`);
      } finally {
        setLoading(false);
      }
    };
    fetchNote();
  }, [params.day]);

  if (loading) {
    return <main className="container mx-auto p-4"><p>Loading note...</p></main>;
  }

  if (error) {
    return <main className="container mx-auto p-4"><p className="text-red-500">{error}</p></main>;
  }

  if (!note) {
    return <main className="container mx-auto p-4"><p>Note not found.</p></main>;
  }

  return (
    <main className="container mx-auto p-4">
      <div dangerouslySetInnerHTML={{ __html: note.html_content }} />
    </main>
  );
}

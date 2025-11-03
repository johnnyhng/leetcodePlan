
"use client";

import { useState, useEffect } from "react";

export default function ViewNote({ day }: { day: number }) {
  const [note, setNote] = useState<{ html_content: string } | null>(null);

  useEffect(() => {
    const fetchNote = async () => {
      const response = await fetch(`/api/notes/${day}`);
      if (response.ok) {
        const data = await response.json();
        setNote(data);
      }
    };
    fetchNote();
  }, [day]);

  if (!note) {
    return null;
  }

  return (
    <div>
      <a href={`/notes/${day}`} target="_blank" rel="noopener noreferrer">
        View Note for Day {day}
      </a>
    </div>
  );
}


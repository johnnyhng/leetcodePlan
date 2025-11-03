"use client";

import { useState } from "react";

export default function UploadNote({ day }: { day: number }) {
  const [file, setFile] = useState<File | null>(null);
  const [message, setMessage] = useState<string | null>(null);

  const handleFileChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    if (e.target.files) {
      setFile(e.target.files[0]);
    }
  };

  const handleSubmit = async () => {
    if (!file) {
      setMessage("Please select a file");
      return;
    }

    const reader = new FileReader();
    reader.onload = async (e) => {
      const html_content = e.target?.result;
      const response = await fetch("/api/notes", {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({ day, html_content }),
      });

      if (response.ok) {
        setMessage("Note uploaded successfully");
      } else {
        setMessage("Failed to upload note");
      }
    };
    reader.readAsText(file);
  };

  return (
    <div>
      <input type="file" accept=".html" onChange={handleFileChange} />
      <button onClick={handleSubmit}>Upload Note</button>
      {message && <p>{message}</p>}
    </div>
  );
}

"use client";

import { useState } from "react";

export default function UploadNote({ day }: { day: number }) {
  const [file, setFile] = useState<File | null>(null);
  const [link, setLink] = useState<string>("");
  const [message, setMessage] = useState<string | null>(null);

  const handleFileChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    if (e.target.files) {
      setFile(e.target.files[0]);
    }
  };

  const handleLinkChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    setLink(e.target.value);
  };

  const handleSubmit = async () => {
    if (!file && !link) {
      setMessage("Please select a file or enter a link");
      return;
    }

    let html_content: string | ArrayBuffer | null = null;

    const sendRequest = async () => {
      const body: {
        day: number;
        html_content?: string | ArrayBuffer | null;
        link?: string;
      } = { day };
      if (html_content) {
        body.html_content = html_content;
      }
      if (link) {
        body.link = link;
      }

      const response = await fetch("/api/notes", {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify(body),
      });

      if (response.ok) {
        setMessage("Note uploaded successfully");
      } else {
        setMessage("Failed to upload note");
      }
    };

    if (file) {
      const reader = new FileReader();
      reader.onload = async (e) => {
        html_content = e.target?.result || null;
        await sendRequest();
      };
      reader.readAsText(file);
    } else {
      await sendRequest();
    }
  };

  return (
    <div>
      <input type="file" accept=".html" onChange={handleFileChange} />
      <input
        type="text"
        value={link}
        onChange={handleLinkChange}
        placeholder="Or enter a link"
      />
      <button onClick={handleSubmit}>Upload Note</button>
      {message && <p>{message}</p>}
    </div>
  );
}

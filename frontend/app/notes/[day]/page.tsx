"use client";

import { useState, useEffect } from "react";
import { useRouter } from "next/navigation";

export default function NotePage({ params }: { params: { day: string } }) {
  const [note, setNote] = useState<{
    html_content?: string;
    link?: string;
    shared_id?: string;
  } | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);
  const [showShareLink, setShowShareLink] = useState(false);
  const [activeTab, setActiveTab] = useState<"html" | "link">("html");
  const router = useRouter();

  useEffect(() => {
    const fetchNote = async () => {
      try {
        const response = await fetch(`/api/notes/${params.day}`);
        if (!response.ok) {
          throw new Error(`HTTP error! status: ${response.status}`);
        }
        const data = await response.json();
        setNote(data);

        if (data.link && !data.html_content) {
          router.push(data.link);
        }
      } catch (e: any) {
        setError(`Failed to load note: ${e.message}`);
      } finally {
        setLoading(false);
      }
    };
    fetchNote();
  }, [params.day, router]);

  if (loading) {
    return (
      <main className="container mx-auto p-4">
        <p>Loading note...</p>
      </main>
    );
  }

  if (error) {
    return (
      <main className="container mx-auto p-4">
        <p className="text-red-500">{error}</p>
      </main>
    );
  }

  if (!note) {
    return (
      <main className="container mx-auto p-4">
        <p>Note not found.</p>
      </main>
    );
  }

  const handleShare = () => {
    setShowShareLink(true);
  };

  const renderContent = () => {
    if (note.html_content && note.link) {
      return (
        <div>
          <div className="flex border-b">
            <button
              className={`py-2 px-4 ${
                activeTab === "html" ? "border-b-2 border-blue-500" : ""
              }`}
              onClick={() => setActiveTab("html")}
            >
              HTML
            </button>
            <button
              className={`py-2 px-4 ${
                activeTab === "link" ? "border-b-2 border-blue-500" : ""
              }`}
              onClick={() => router.push(note.link!)}
            >
              Link
            </button>
          </div>
          <div className="mt-4">
            {activeTab === "html" && (
              <div dangerouslySetInnerHTML={{ __html: note.html_content }} />
            )}
          </div>
        </div>
      );
    } else if (note.html_content) {
      return <div dangerouslySetInnerHTML={{ __html: note.html_content }} />;
    } else {
      return null; // Redirect is handled in useEffect
    }
  };

  return (
    <main className="container mx-auto p-4">
      <button
        onClick={handleShare}
        className="bg-blue-500 hover:bg-blue-700 text-white font-bold py-2 px-4 rounded mb-4"
      >
        Share
      </button>
      {showShareLink && note.shared_id && (
        <div className="p-2 bg-gray-100 rounded">
          <p>Shareable Link:</p>
          <input
            type="text"
            readOnly
            value={`${window.location.origin}/notes/shared/${note.shared_id}`}
            className="w-full p-2 mt-1 bg-white rounded border"
          />
        </div>
      )}
      {renderContent()}
    </main>
  );
}

"use client";

import { useState, useEffect } from 'react';
import UploadNote from '../components/notes/UploadNote';
import ViewNote from '../components/notes/ViewNote';

// Define types for our data structures
interface Problem {
  id: number;
  title: string;
  difficulty: 'Easy' | 'Medium' | 'Hard';
  url: string;
  tags?: string[];
}

interface DayEntry {
  globalDay: number;
  topic: string;
  topicDay: number;
  problems: [Problem, Problem];
}

interface Progress {
  [key: string]: boolean; // e.g., "1-26": true
}

export default function Home() {
  const [schedule, setSchedule] = useState<DayEntry[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);
  const [progress, setProgress] = useState<Progress>({});
  const [healthStatus, setHealthStatus] = useState<string>('checking...');

  useEffect(() => {
    // Check backend health
    const checkHealth = async () => {
      try {
        const res = await fetch('/api/healthz');
        if (res.ok) {
          const data = await res.json();
          setHealthStatus(data.status || 'ok');
        } else {
          setHealthStatus('error');
        }
      } catch (e) {
        setHealthStatus('error');
      }
    };

    // Fetch schedule data from the backend API
    const fetchSchedule = async () => {
      try {
        const res = await fetch('/api/schedule');
        if (!res.ok) {
          throw new Error(`HTTP error! status: ${res.status}`);
        }
        const data = await res.json();
        setSchedule(data);
      } catch (e: any) {
        setError(`Failed to load schedule: ${e.message}`);
      } finally {
        setLoading(false);
      }
    };

    // Load progress from localStorage
    const loadProgress = () => {
      try {
        const savedProgress = localStorage.getItem('leetcodePlanProgress');
        if (savedProgress) {
          setProgress(JSON.parse(savedProgress));
        }
      } catch (e) {
        console.error("Failed to load progress from localStorage", e);
      }
    };

    checkHealth();
    fetchSchedule();
    loadProgress();
  }, []);

  const handleProgressChange = (globalDay: number, problemId: number, isDone: boolean) => {
    const key = `${globalDay}-${problemId}`;
    const newProgress = { ...progress, [key]: isDone };
    setProgress(newProgress);
    try {
      localStorage.setItem('leetcodePlanProgress', JSON.stringify(newProgress));
    } catch (e) {
      console.error("Failed to save progress to localStorage", e);
    }
  };

  const getDifficultyClass = (difficulty: string) => {
    switch (difficulty) {
      case 'Easy': return 'text-green-400';
      case 'Medium': return 'text-yellow-400';
      case 'Hard': return 'text-red-400';
      default: return 'text-gray-400';
    }
  };

  if (loading) {
    return <main className="container mx-auto p-4"><p>Loading schedule...</p></main>;
  }

  if (error) {
    return <main className="container mx-auto p-4"><p className="text-red-500">{error}</p></main>;
  }

  return (
    <main className="container mx-auto p-4">
      <header className="text-center my-8">
        <h1 className="text-4xl font-bold">LeetCode 76-Day Study Plan</h1>
        <p className="text-lg text-gray-400 mt-2">Your deterministic guide to acing the interviews.</p>
        <p className="text-sm text-gray-500 mt-1">Backend status: {healthStatus}</p>
      </header>

      {/* Placeholder for FilterBar and ExportButtons */}
      <div className="my-4 p-4 bg-gray-800 rounded-lg">
        <p>Filters and export buttons will go here.</p>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
        {schedule.map((day) => (
          <div key={day.globalDay} className="bg-gray-800 rounded-lg shadow-lg p-6">
            <h2 className="text-xl font-semibold mb-2">
              Day {day.globalDay} <span className="text-sm font-normal text-gray-400">- {day.topic} (Day {day.topicDay})</span>
            </h2>
            <ul className="space-y-4">
              {day.problems.map((problem) => (
                <li key={problem.id} className="flex items-center justify-between">
                  <div className="flex items-center">
                    <input
                      type="checkbox"
                      className="h-4 w-4 rounded bg-gray-700 border-gray-600 text-indigo-600 focus:ring-indigo-500"
                      checked={!!progress[`${day.globalDay}-${problem.id}`]}
                      onChange={(e) => handleProgressChange(day.globalDay, problem.id, e.target.checked)}
                    />
                    <a href={problem.url} target="_blank" rel="noopener noreferrer" className="ml-3 hover:underline">
                      {problem.id}. {problem.title}
                    </a>
                  </div>
                  <span className={`font-medium ${getDifficultyClass(problem.difficulty)}`}>
                    {problem.difficulty}
                  </span>
                </li>
              ))}
            </ul>
            <div className="mt-4">
              <UploadNote day={day.globalDay} />
              <ViewNote day={day.globalDay} />
            </div>
          </div>
        ))}
      </div>
    </main>
  );
}

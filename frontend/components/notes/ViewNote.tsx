
export default function ViewNote({ day }: { day: number }) {
  return (
    <div>
      <a href={`/notes/${day}`} target="_blank" rel="noopener noreferrer">
        View Note for Day {day}
      </a>
    </div>
  );
}


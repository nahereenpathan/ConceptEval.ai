interface ProblemStatementInputProps {
  value: string;
  onChange: (value: string) => void;
}

export default function ProblemStatementInput({ value, onChange }: ProblemStatementInputProps) {
  return (
    <div className="flex flex-col gap-2">
      <label htmlFor="problem-statement" className="text-sm font-medium text-ink">
        Problem statement
      </label>
      <textarea
        id="problem-statement"
        value={value}
        onChange={(e) => onChange(e.target.value)}
        placeholder="e.g. Print the first n Fibonacci terms using loops, in O(n) time. Do not use recursion."
        rows={5}
        className="w-full resize-none rounded-card border border-border bg-panel px-3 py-2 text-sm text-ink placeholder:text-muted focus:border-accent focus:outline-none"
      />
      <p className="text-xs text-muted">Include both the functional goal and any explicit constraints.</p>
    </div>
  );
}

import { useState } from "react";

import ReviewDashboard from "./components/dashboard/ReviewDashboard";
import CodeEditor from "./components/input/CodeEditor";
import LanguageSelector from "./components/input/LanguageSelector";
import ProblemStatementInput from "./components/input/ProblemStatementInput";
import Button from "./components/shared/Button";
import LoadingSpinner from "./components/shared/LoadingSpinner";
import { useReviewSubmit } from "./hooks/useReviewSubmit";
import type { Language } from "./types/review";

const DEFAULT_CODE: Record<Language, string> = {
  python: "def fib(n):\n    a, b = 0, 1\n    for _ in range(n):\n        print(a)\n        a, b = b, a + b\n",
  cpp: '#include <iostream>\nvoid fib(int n) {\n    int a = 0, b = 1;\n    for (int i = 0; i < n; i++) {\n        std::cout << a << "\\n";\n        int next = a + b;\n        a = b;\n        b = next;\n    }\n}\n',
  java: "class Fib {\n    static void printFib(int n) {\n        int a = 0, b = 1;\n        for (int i = 0; i < n; i++) {\n            System.out.println(a);\n            int next = a + b;\n            a = b;\n            b = next;\n        }\n    }\n}\n",
};

export default function App() {
  const [problemStatement, setProblemStatement] = useState(
    "Print the first n Fibonacci terms using loops (not recursion), in O(n) time."
  );
  const [language, setLanguage] = useState<Language>("python");
  const [sourceCode, setSourceCode] = useState(DEFAULT_CODE.python);

  const { report, isLoading, error, submit } = useReviewSubmit();

  const handleLanguageChange = (nextLanguage: Language) => {
    setLanguage(nextLanguage);
    setSourceCode(DEFAULT_CODE[nextLanguage]);
  };

  const handleSubmit = () => {
    submit({ problem_statement: problemStatement, source_code: sourceCode, language });
  };

  return (
    <div className="min-h-screen bg-canvas">
      <header className="border-b border-border px-6 py-4">
        <h1 className="text-lg font-medium text-ink">Intent-aware code review</h1>
        <p className="text-sm text-muted">Checks your code against the problem's goals and constraints - not just syntax.</p>
      </header>

      <main className="mx-auto grid max-w-7xl grid-cols-1 gap-6 px-6 py-6 lg:grid-cols-2">
        <section className="flex flex-col gap-4">
          <ProblemStatementInput value={problemStatement} onChange={setProblemStatement} />
          <LanguageSelector value={language} onChange={handleLanguageChange} />
          <CodeEditor value={sourceCode} language={language} onChange={setSourceCode} />

          <div className="flex items-center gap-4">
            <Button onClick={handleSubmit} disabled={isLoading}>
              {isLoading ? "Reviewing…" : "Run review"}
            </Button>
            {isLoading && <LoadingSpinner />}
          </div>

          {error && (
            <div className="rounded-card border border-danger/40 bg-danger/10 p-3 text-sm text-danger">{error}</div>
          )}
        </section>

        <section>
          {report ? (
            <ReviewDashboard report={report} />
          ) : (
            <div className="flex h-full min-h-[300px] items-center justify-center rounded-card border border-dashed border-border text-sm text-muted">
              Run a review to see the report here.
            </div>
          )}
        </section>
      </main>
    </div>
  );
}

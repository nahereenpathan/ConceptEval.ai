export type Language = "python" | "cpp" | "java";

export type ViolationSeverity = "critical" | "major" | "minor";

export interface ConstraintViolation {
  constraint: string;
  violated: boolean;
  severity: ViolationSeverity | null;
  explanation: string;
  line_reference: number | null;
}

export interface ComplexityAnalysis {
  detected_time_complexity: string | null;
  expected_time_complexity: string | null;
  exceeds_expected: boolean;
}

export interface CorrectnessReport {
  is_functionally_correct: boolean;
  passes_stated_goal: boolean;
  reasoning: string;
  edge_cases_missed: string[];
}

export interface OptimizedCodeSuggestion {
  code: string;
  language: Language;
  explanation_of_changes: string;
  still_respects_constraints: boolean;
}

export interface ASTFindings {
  uses_loops: boolean;
  uses_recursion: boolean;
  max_loop_nesting_depth: number;
  function_count: number;
  notes: string[];
}

export interface ReviewReport {
  language: Language;
  correctness: CorrectnessReport;
  constraint_violations: ConstraintViolation[];
  complexity_analysis: ComplexityAnalysis | null;
  intent_alignment_score: number;
  summary: string;
  optimized_code: OptimizedCodeSuggestion | null;
  ast_findings: ASTFindings | null;
}

export interface ReviewRequestPayload {
  problem_statement: string;
  source_code: string;
  language: Language;
}

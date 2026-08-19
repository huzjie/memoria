export interface Node {
  id: string;
  label: string;
  properties: Record<string, any>;
  provenance?: { source: string; source_type: string; confidence: number };
}

export interface SearchResult {
  query: string;
  count: number;
  nodes: Node[];
}

export interface RecallResult {
  query: string;
  results: Record<string, any[]>;
}

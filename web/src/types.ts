export interface Node {
  id: string;
  label: string;
  properties: Record<string, any>;
  provenance?: { source: string; source_type: string; confidence: number };
}

export interface Stats {
  backend: string;
  nodes: number;
  edges: number;
  labels?: Record<string, number>;
}

export interface RecallResult {
  query: string;
  results: Record<string, any[]>;
}

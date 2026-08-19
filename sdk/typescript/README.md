# @memoria/sdk

TypeScript SDK for the [memoria](https://github.com/huzjie/memoria) Graph-Native
Context & Accountable AI Memory API.

```ts
import { MemoriaClient } from "@memoria/sdk";

const client = new MemoriaClient("http://localhost:8000");
await client.ingest([{ role: "user", content: "We use Neo4j for our graph" }]);
const r = await client.recall("graph");
console.log(r.results);
```

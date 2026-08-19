# SDK

## Python

```python
from memoria.sdk import MemoriaClient
c = MemoriaClient("http://localhost:8000")
c.ingest([{"role": "user", "content": "We use Neo4j"}])
print(c.recall("graph"))
print(c.trace("node_id"))
```

## TypeScript

```bash
cd sdk/typescript && npm install && npm run build
```

```ts
import { MemoriaClient } from "@memoria/sdk";
const c = new MemoriaClient("http://localhost:8000");
await c.ingest([{ role: "user", content: "hello" }]);
const r = await c.recall("graph");
```

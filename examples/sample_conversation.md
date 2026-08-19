# Sample Conversation

**User:** We need to build a knowledge graph for our support tickets. We use
Neo4j as the graph database and FastAPI for the backend.

**Assistant:** Good call. A graph-native memory will let you trace every answer
back to the ticket that produced it. Let's model tickets as nodes and link them
to the products and customers they mention.

**User:** Also make sure we track which agent resolved which ticket, so we can
audit decisions later.

**Assistant:** That is exactly the accountability layer — every edge carries
provenance. I will wire the audit log to record each resolution.

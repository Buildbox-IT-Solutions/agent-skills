---
name: buildbox-search-kb
description: Searches the Buildbox internal knowledge base on Outline wiki. Use when the user asks about internal Buildbox processes, guidelines, policies, or best practices — "como fazer X no buildbox", "qual o processo de Y", "tem alguma doc sobre Z", "o que diz a KB sobre", "existe policy sobre". When in doubt, search. Do NOT use for general coding questions, external documentation, or non-Buildbox topics.
metadata:
  version: 1.0.0
---

# Search Wiki — Buildbox Knowledge Base

Search the **BX Knowledge Base** collection on Outline via REST API using a read-only token.

## How to search

Always search only the BX Knowledge Base collection (`f268cd04-aa92-45f3-8d2e-a189b3e75a0d`):

The token is stored in the `BUILDBOX_WIKI_TOKEN` environment variable. If it is not set, ask the user to provide it.

```bash
curl -s -X POST https://wiki.buildbox.com.br/api/documents.list \
  -H "Authorization: Bearer $BUILDBOX_WIKI_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "query": "<search terms>",
    "collectionId": "f268cd04-aa92-45f3-8d2e-a189b3e75a0d",
    "limit": 5
  }'
```

If the first search returns nothing useful, retry with shorter or simpler terms (e.g., "code review" em vez de "como fazer code review"). Never expand the search to other collections.

## What to return

For each relevant document found, present:
- **Title** as a link using the `url` field from the response
- A concise summary of what the document covers
- Direct answer to the user's question if the content is visible in the results

Prioritize the most relevant documents — don't dump an unfiltered list.

If nothing useful is found after retrying, say so clearly.

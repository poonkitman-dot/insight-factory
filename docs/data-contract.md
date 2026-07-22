# Public Data Contract

```json
{
  "window": {"start": "ISO-8601", "end": "ISO-8601", "timezone": "IANA"},
  "sources": [{
    "source_id": "stable-id", "label": "Human label", "kind": "x|youtube|rss|paper|github",
    "status": "connected|degraded|auth_required|not_configured|blocked",
    "fetched_count": 0, "accepted_count": 0, "duplicate_count": 0,
    "last_checked_at": "ISO-8601", "message": "No secrets"
  }],
  "signals": [{
    "id": "stable-id", "source_id": "stable-id", "source_kind": "x",
    "title": "Title", "url": "https://example.com", "published_at": "ISO-8601",
    "author": "Name", "summary": "Evidence-grounded summary", "tags": ["agent"]
  }]
}
```

Adapters may add fields but must preserve these names. Derived analysis should reference signal IDs so every claim can be traced to originals.

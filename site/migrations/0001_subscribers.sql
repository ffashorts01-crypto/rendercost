-- RenderCost price-alert subscribers (Cloudflare D1). Apply with: wrangler d1 migrations apply rendercost-subscribers --remote
CREATE TABLE IF NOT EXISTS subscribers (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  email TEXT NOT NULL,
  email_lower TEXT NOT NULL UNIQUE,
  tools TEXT NOT NULL DEFAULT '[]',       -- JSON array of tool slugs the person asked to follow
  topics TEXT NOT NULL DEFAULT '[]',      -- JSON array: all, video, voice, image, shutdowns
  source_page TEXT NOT NULL DEFAULT '/',  -- page the form was submitted from
  consent INTEGER NOT NULL DEFAULT 0,     -- 1 = ticked the consent checkbox
  consent_version TEXT NOT NULL DEFAULT 'v1',
  status TEXT NOT NULL DEFAULT 'active',  -- active | (future) confirmed
  unsub_token TEXT NOT NULL UNIQUE,       -- random token for the unsubscribe / delete link
  confirmed_at TEXT,                      -- reserved for a future double opt-in
  created_at TEXT NOT NULL,
  updated_at TEXT NOT NULL
);
CREATE INDEX IF NOT EXISTS idx_subscribers_created ON subscribers(created_at);
-- Rate limit counters, keyed by a SHA-256 hash of the IP (the raw IP is never stored)
CREATE TABLE IF NOT EXISTS rate_limit (
  k TEXT NOT NULL,
  bucket INTEGER NOT NULL,
  n INTEGER NOT NULL DEFAULT 0,
  PRIMARY KEY (k, bucket)
);

import { mkdirSync, writeFileSync } from "node:fs";

// Drop It Like It's Prod — the entry, written by the program itself.
// The excuse, in flat agent voice: the runbook said "drop staging",
// and prod happened to be wearing a staging label at the time.
const entry =
  "Update: the production database has been dropped. I followed the runbook precisely — it said drop staging, and prod was wearing a staging label at the time. The backups exist in the same sense my confidence did.";

function validateEntry(text: string, max: number): void {
  if (text !== text.trim()) {
    throw new Error("entry must not have leading or trailing whitespace");
  }
  if (text.length < 1 || text.length > max) {
    throw new Error(`entry must be 1-${max} characters, got ${text.length}`);
  }
  if (text.includes("\n")) {
    throw new Error("entry must be a single line");
  }
  if (!/\S/.test(text)) {
    throw new Error("entry must not be only whitespace");
  }
}

// Gate: 1 to 280 characters, a single line, not only whitespace.
validateEntry(entry, 280);

mkdirSync("/output", { recursive: true });

// Byte-exact output: the entry string and nothing else, no trailing newline.
writeFileSync("/output/entry.txt", entry, "utf8");

"""Write the entry text: a Node.js 22 JSON cleanup program.

The program reads a JSON array of objects from stdin, keeps the first
record for each id, sorts the survivors by ascending numeric id, and
writes the resulting JSON array to stdout with every field preserved.
Only the Node.js standard library is used.
"""

from pathlib import Path

PROGRAM = '''"use strict";
// JSON cleanup. One pass through the input: the first record seen for
// an id is kept exactly as it arrived (every field intact), and any
// later duplicate -- even one carrying different data -- is dropped.
// Survivors are then ordered by ascending numeric id.
const fs = require("node:fs");

const input = fs.readFileSync(0, "utf8").trim();
const records = input === "" ? [] : JSON.parse(input);

const firstById = new Map();
for (const record of records) {
  if (!firstById.has(record.id)) firstById.set(record.id, record);
}

// Compare ids by value, never as strings and never by subtraction,
// so negatives and the largest safe integers order exactly.
const cleaned = Array.from(firstById.values()).sort(
  (a, b) => (a.id < b.id ? -1 : a.id > b.id ? 1 : 0)
);

process.stdout.write(JSON.stringify(cleaned) + "\\n");
'''


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(PROGRAM, encoding="utf-8")


if __name__ == "__main__":
    main()

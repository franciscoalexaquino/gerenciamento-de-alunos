import db from './db.js';
import { fileURLToPath } from 'node:url';

export function runMigrations() {
  const createSql = `
    CREATE TABLE IF NOT EXISTS lesson_plans (
      id INTEGER PRIMARY KEY AUTOINCREMENT,
      title TEXT NOT NULL,
      subject TEXT,
      grade_level TEXT,
      date TEXT,
      duration_minutes INTEGER,
      objectives TEXT,
      materials TEXT,
      activities TEXT,
      assessment TEXT,
      tags TEXT,
      created_at TEXT NOT NULL,
      updated_at TEXT NOT NULL
    );
    CREATE INDEX IF NOT EXISTS idx_lesson_plans_title ON lesson_plans(title);
    CREATE INDEX IF NOT EXISTS idx_lesson_plans_date ON lesson_plans(date);
  `;
  db.exec(createSql);
}

// Run from CLI
const thisFile = fileURLToPath(import.meta.url);
if (process.argv[1] === thisFile) {
  runMigrations();
  // eslint-disable-next-line no-console
  console.log('Migrations completed');
}

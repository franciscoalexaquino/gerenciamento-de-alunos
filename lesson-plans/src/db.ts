import Database from 'better-sqlite3';
import fs from 'fs';
import path from 'path';

const dataDir = path.join(process.cwd(), 'data');
const dbPath = path.join(dataDir, 'lesson_plans.sqlite');

if (!fs.existsSync(dataDir)) {
  fs.mkdirSync(dataDir, { recursive: true });
}

export const db = new Database(dbPath);

db.pragma('journal_mode = WAL');

db.exec(`
CREATE TABLE IF NOT EXISTS lesson_plans (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  title TEXT NOT NULL,
  subject TEXT NOT NULL,
  grade TEXT NOT NULL,
  objectives TEXT NOT NULL,
  activities TEXT NOT NULL,
  materials TEXT NOT NULL,
  assessment TEXT NOT NULL,
  duration_minutes INTEGER NOT NULL,
  date TEXT,
  created_at TEXT NOT NULL DEFAULT (datetime('now')),
  updated_at TEXT NOT NULL DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_lesson_plans_subject ON lesson_plans(subject);
CREATE INDEX IF NOT EXISTS idx_lesson_plans_grade ON lesson_plans(grade);
CREATE INDEX IF NOT EXISTS idx_lesson_plans_date ON lesson_plans(date);
`);

export type LessonPlan = {
  id?: number;
  title: string;
  subject: string;
  grade: string;
  objectives: string;
  activities: string;
  materials: string;
  assessment: string;
  duration_minutes: number;
  date?: string | null;
  created_at?: string;
  updated_at?: string;
};

export function nowIso(): string {
  return new Date().toISOString();
}


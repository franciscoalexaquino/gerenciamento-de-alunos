import Database from 'better-sqlite3';
import { config as loadEnv } from 'dotenv';
import path from 'node:path';
import fs from 'node:fs';

loadEnv();

const databaseUrl = process.env.DATABASE_URL || './db/app.sqlite';
const absolutePath = path.isAbsolute(databaseUrl)
  ? databaseUrl
  : path.join(process.cwd(), databaseUrl);

// Ensure the database directory exists
fs.mkdirSync(path.dirname(absolutePath), { recursive: true });

const db = new Database(absolutePath);

db.pragma('journal_mode = WAL');
db.pragma('foreign_keys = ON');

export default db;

export function withTransaction(action) {
  const tx = db.transaction(action);
  return tx();
}

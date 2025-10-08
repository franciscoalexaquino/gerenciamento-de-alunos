import express from 'express';
import cors from 'cors';
import morgan from 'morgan';
import path from 'path';
import { db, LessonPlan, nowIso } from './db.js';

const app = express();
app.use(cors());
app.use(express.json({ limit: '1mb' }));
app.use(morgan('dev'));

const publicDir = path.join(process.cwd(), 'public');
app.use(express.static(publicDir));

// Health
app.get('/api/health', (_, res) => {
  res.json({ ok: true, now: new Date().toISOString() });
});

// List with optional filters and pagination
app.get('/api/lesson-plans', (req, res) => {
  const { subject, grade, q, limit = '20', offset = '0', date } = req.query as Record<string, string | undefined>;

  const where: string[] = [];
  const params: Record<string, unknown> = {};

  if (subject) { where.push('subject = @subject'); params.subject = subject; }
  if (grade) { where.push('grade = @grade'); params.grade = grade; }
  if (date) { where.push('date = @date'); params.date = date; }
  if (q) {
    where.push('(title LIKE @q OR objectives LIKE @q OR activities LIKE @q OR materials LIKE @q OR assessment LIKE @q)');
    params.q = `%${q}%`;
  }

  const whereSql = where.length ? `WHERE ${where.join(' AND ')}` : '';

  const limitNum = Math.max(0, Math.min(100, Number(limit) || 20));
  const offsetNum = Math.max(0, Number(offset) || 0);

  const rows = db.prepare(
    `SELECT * FROM lesson_plans ${whereSql} ORDER BY date DESC NULLS LAST, updated_at DESC LIMIT @limit OFFSET @offset`
  ).all({ ...params, limit: limitNum, offset: offsetNum });

  const total = db.prepare(`SELECT COUNT(*) as c FROM lesson_plans ${whereSql}`).get(params) as { c: number };
  res.json({ items: rows, total: total.c, limit: limitNum, offset: offsetNum });
});

// Get by id
app.get('/api/lesson-plans/:id', (req, res) => {
  const id = Number(req.params.id);
  const row = db.prepare('SELECT * FROM lesson_plans WHERE id = ?').get(id) as LessonPlan | undefined;
  if (!row) return res.status(404).json({ error: 'Not found' });
  res.json(row);
});

// Create
app.post('/api/lesson-plans', (req, res) => {
  const body = req.body as Partial<LessonPlan>;
  const required = ['title','subject','grade','objectives','activities','materials','assessment','duration_minutes'];
  for (const k of required) {
    if ((body as any)[k] === undefined || (body as any)[k] === null || (typeof (body as any)[k] === 'string' && (body as any)[k].trim() === '')) {
      return res.status(400).json({ error: `Missing field: ${k}` });
    }
  }

  const now = nowIso();
  const stmt = db.prepare(`
    INSERT INTO lesson_plans (title, subject, grade, objectives, activities, materials, assessment, duration_minutes, date, created_at, updated_at)
    VALUES (@title, @subject, @grade, @objectives, @activities, @materials, @assessment, @duration_minutes, @date, @created_at, @updated_at)
  `);
  const info = stmt.run({
    title: body.title,
    subject: body.subject,
    grade: body.grade,
    objectives: body.objectives,
    activities: body.activities,
    materials: body.materials,
    assessment: body.assessment,
    duration_minutes: Number(body.duration_minutes),
    date: body.date ?? null,
    created_at: now,
    updated_at: now,
  });
  const row = db.prepare('SELECT * FROM lesson_plans WHERE id = ?').get(info.lastInsertRowid) as LessonPlan;
  res.status(201).json(row);
});

// Update
app.put('/api/lesson-plans/:id', (req, res) => {
  const id = Number(req.params.id);
  const body = req.body as Partial<LessonPlan>;

  const exists = db.prepare('SELECT id FROM lesson_plans WHERE id = ?').get(id);
  if (!exists) return res.status(404).json({ error: 'Not found' });

  const allowed = ['title','subject','grade','objectives','activities','materials','assessment','duration_minutes','date'] as const;
  const updates: string[] = [];
  const params: Record<string, unknown> = { id };
  for (const key of allowed) {
    if (body[key] !== undefined) {
      updates.push(`${key} = @${key}`);
      params[key] = key === 'duration_minutes' ? Number(body[key]) : body[key] as unknown;
    }
  }
  updates.push('updated_at = @updated_at');
  params.updated_at = nowIso();

  if (updates.length === 1) {
    return res.status(400).json({ error: 'No fields to update' });
  }

  const sql = `UPDATE lesson_plans SET ${updates.join(', ')} WHERE id = @id`;
  db.prepare(sql).run(params);
  const row = db.prepare('SELECT * FROM lesson_plans WHERE id = ?').get(id) as LessonPlan;
  res.json(row);
});

// Delete
app.delete('/api/lesson-plans/:id', (req, res) => {
  const id = Number(req.params.id);
  const info = db.prepare('DELETE FROM lesson_plans WHERE id = ?').run(id);
  if (info.changes === 0) return res.status(404).json({ error: 'Not found' });
  res.status(204).end();
});

const port = Number(process.env.PORT || 3000);
app.listen(port, () => {
  // eslint-disable-next-line no-console
  console.log(`Server running on http://localhost:${port}`);
});


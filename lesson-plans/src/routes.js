import { Router } from 'express';
import db, { withTransaction } from './db.js';
import dayjs from 'dayjs';
import sanitizeHtml from 'sanitize-html';

const router = Router();

function sanitizeRich(text) {
  return sanitizeHtml(text || '', {
    allowedTags: [
      'b', 'i', 'em', 'strong', 'a', 'ul', 'ol', 'li', 'p', 'br', 'u', 'span'
    ],
    allowedAttributes: { a: ['href', 'name', 'target'], span: ['style'] },
    allowedSchemes: ['http', 'https', 'mailto'],
  });
}

function mapRow(row) {
  return {
    ...row,
    created_at: row.created_at,
    updated_at: row.updated_at,
  };
}

router.get('/', (req, res) => {
  const { q = '', tag = '' } = req.query;
  const where = [];
  const params = {};

  if (q) {
    where.push('(title LIKE @q OR subject LIKE @q OR objectives LIKE @q)');
    params.q = `%${q}%`;
  }
  if (tag) {
    where.push('tags LIKE @tag');
    params.tag = `%${tag}%`;
  }

  const sql = `
    SELECT * FROM lesson_plans
    ${where.length ? 'WHERE ' + where.join(' AND ') : ''}
    ORDER BY date IS NULL, date ASC, created_at DESC
  `;
  const stmt = db.prepare(sql);
  const plans = stmt.all(params).map(mapRow);
  res.render('index', { plans, q, tag, pageTitle: 'Lista de Planos' });
});

router.get('/plans/new', (req, res) => {
  res.render('form', { plan: null, errors: {}, pageTitle: 'Novo Plano' });
});

router.post('/plans', (req, res) => {
  const now = dayjs().toISOString();
  const body = req.body;
  const data = {
    title: String(body.title || '').trim(),
    subject: String(body.subject || '').trim(),
    grade_level: String(body.grade_level || '').trim(),
    date: body.date || null,
    duration_minutes: body.duration_minutes ? Number(body.duration_minutes) : null,
    objectives: sanitizeRich(body.objectives),
    materials: sanitizeRich(body.materials),
    activities: sanitizeRich(body.activities),
    assessment: sanitizeRich(body.assessment),
    tags: String(body.tags || '').trim(),
    created_at: now,
    updated_at: now,
  };

  if (!data.title) {
    return res.status(400).render('form', { plan: data, errors: { title: 'Título é obrigatório' }, pageTitle: 'Novo Plano' });
  }

  const insert = db.prepare(`
    INSERT INTO lesson_plans (
      title, subject, grade_level, date, duration_minutes,
      objectives, materials, activities, assessment, tags,
      created_at, updated_at
    ) VALUES (
      @title, @subject, @grade_level, @date, @duration_minutes,
      @objectives, @materials, @activities, @assessment, @tags,
      @created_at, @updated_at
    )
  `);
  const result = insert.run(data);
  res.redirect(`/plans/${result.lastInsertRowid}`);
});

router.get('/plans/:id', (req, res) => {
  const id = Number(req.params.id);
  const plan = db.prepare('SELECT * FROM lesson_plans WHERE id = ?').get(id);
  if (!plan) return res.status(404).send('Plano não encontrado');
  res.render('detail', { plan: mapRow(plan), pageTitle: plan.title });
});

router.get('/plans/:id/edit', (req, res) => {
  const id = Number(req.params.id);
  const plan = db.prepare('SELECT * FROM lesson_plans WHERE id = ?').get(id);
  if (!plan) return res.status(404).send('Plano não encontrado');
  res.render('form', { plan: mapRow(plan), errors: {}, pageTitle: 'Editar Plano' });
});

router.put('/plans/:id', (req, res) => {
  const id = Number(req.params.id);
  const now = dayjs().toISOString();
  const body = req.body;
  const data = {
    id,
    title: String(body.title || '').trim(),
    subject: String(body.subject || '').trim(),
    grade_level: String(body.grade_level || '').trim(),
    date: body.date || null,
    duration_minutes: body.duration_minutes ? Number(body.duration_minutes) : null,
    objectives: sanitizeRich(body.objectives),
    materials: sanitizeRich(body.materials),
    activities: sanitizeRich(body.activities),
    assessment: sanitizeRich(body.assessment),
    tags: String(body.tags || '').trim(),
    updated_at: now,
  };

  if (!data.title) {
    return res.status(400).render('form', { plan: data, errors: { title: 'Título é obrigatório' }, pageTitle: 'Editar Plano' });
  }

  const update = db.prepare(`
    UPDATE lesson_plans SET
      title=@title, subject=@subject, grade_level=@grade_level, date=@date,
      duration_minutes=@duration_minutes,
      objectives=@objectives, materials=@materials, activities=@activities,
      assessment=@assessment, tags=@tags, updated_at=@updated_at
    WHERE id=@id
  `);
  update.run(data);
  res.redirect(`/plans/${id}`);
});

router.delete('/plans/:id', (req, res) => {
  const id = Number(req.params.id);
  db.prepare('DELETE FROM lesson_plans WHERE id = ?').run(id);
  res.redirect('/');
});

router.get('/export.json', (req, res) => {
  const rows = db.prepare('SELECT * FROM lesson_plans ORDER BY id ASC').all();
  res.setHeader('Content-Disposition', 'attachment; filename="lesson_plans.json"');
  res.json(rows);
});

router.post('/import', (req, res) => {
  const items = Array.isArray(req.body) ? req.body : [];
  withTransaction(() => {
    const insert = db.prepare(`
      INSERT INTO lesson_plans (
        title, subject, grade_level, date, duration_minutes,
        objectives, materials, activities, assessment, tags,
        created_at, updated_at
      ) VALUES (
        @title, @subject, @grade_level, @date, @duration_minutes,
        @objectives, @materials, @activities, @assessment, @tags,
        @created_at, @updated_at
      )
    `);
    for (const it of items) {
      insert.run({
        title: it.title || 'Sem título',
        subject: it.subject || '',
        grade_level: it.grade_level || '',
        date: it.date || null,
        duration_minutes: it.duration_minutes || null,
        objectives: sanitizeRich(it.objectives || ''),
        materials: sanitizeRich(it.materials || ''),
        activities: sanitizeRich(it.activities || ''),
        assessment: sanitizeRich(it.assessment || ''),
        tags: it.tags || '',
        created_at: it.created_at || dayjs().toISOString(),
        updated_at: it.updated_at || dayjs().toISOString(),
      });
    }
  });
  res.json({ ok: true });
});

export default router;

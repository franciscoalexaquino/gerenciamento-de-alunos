import db from './db.js';
import dayjs from 'dayjs';

function seed() {
  const now = dayjs().toISOString();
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

  const sample = [
    {
      title: 'Introdução às Frações',
      subject: 'Matemática',
      grade_level: '5º ano',
      date: dayjs().add(1, 'day').format('YYYY-MM-DD'),
      duration_minutes: 50,
      objectives: 'Compreender a ideia de parte de um todo e representar frações simples.',
      materials: 'Cartolina, figuras geométricas recortadas, quadro branco.',
      activities: 'Atividade prática com figuras; exercícios em duplas; discussão em grupo.',
      assessment: 'Lista de exercícios e observação em sala.',
      tags: 'frações, matemática, fundamental',
      created_at: now,
      updated_at: now,
    },
    {
      title: 'Cadeia Alimentar',
      subject: 'Ciências',
      grade_level: '6º ano',
      date: dayjs().add(2, 'day').format('YYYY-MM-DD'),
      duration_minutes: 45,
      objectives: 'Identificar produtores, consumidores e decompositores.',
      materials: 'Imagens de animais e plantas, projetor.',
      activities: 'Montagem de cadeias alimentares em grupos; apresentação.',
      assessment: 'Rubrica de apresentação.',
      tags: 'ecologia, ciências, apresentação',
      created_at: now,
      updated_at: now,
    },
  ];

  const insertMany = db.transaction((rows) => {
    for (const row of rows) insert.run(row);
  });

  insertMany(sample);
}

if (process.argv[1] === new URL(import.meta.url).pathname) {
  seed();
  // eslint-disable-next-line no-console
  console.log('Seed data inserted');
}

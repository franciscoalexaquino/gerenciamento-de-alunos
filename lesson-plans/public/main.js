const api = {
  async list(params = {}) {
    const qs = new URLSearchParams(params);
    const res = await fetch(`/api/lesson-plans?${qs.toString()}`);
    if (!res.ok) throw new Error('Falha ao buscar');
    return res.json();
  },
  async create(data) {
    const res = await fetch('/api/lesson-plans', { method:'POST', headers:{ 'Content-Type':'application/json' }, body: JSON.stringify(data) });
    if (!res.ok) throw new Error('Falha ao criar');
    return res.json();
  },
  async update(id, data) {
    const res = await fetch(`/api/lesson-plans/${id}`, { method:'PUT', headers:{ 'Content-Type':'application/json' }, body: JSON.stringify(data) });
    if (!res.ok) throw new Error('Falha ao atualizar');
    return res.json();
  },
  async remove(id) {
    const res = await fetch(`/api/lesson-plans/${id}`, { method:'DELETE' });
    if (!res.ok && res.status !== 204) throw new Error('Falha ao remover');
  }
};

const els = {
  search: document.getElementById('search'),
  subject: document.getElementById('subject'),
  grade: document.getElementById('grade'),
  date: document.getElementById('date'),
  apply: document.getElementById('apply-filters'),
  clear: document.getElementById('clear-filters'),
  tableBody: document.querySelector('#plans-table tbody'),
  form: document.getElementById('plan-form'),
  formTitle: document.getElementById('form-title'),
  cancelEdit: document.getElementById('cancel-edit'),
  planId: document.getElementById('plan-id'),
  title: document.getElementById('title'),
  fSubject: document.getElementById('f-subject'),
  fGrade: document.getElementById('f-grade'),
  duration: document.getElementById('duration'),
  fDate: document.getElementById('f-date'),
  objectives: document.getElementById('objectives'),
  activities: document.getElementById('activities'),
  materials: document.getElementById('materials'),
  assessment: document.getElementById('assessment'),
};

function formatDate(d) { return d ? new Date(d).toLocaleDateString() : '' }

async function load() {
  const params = {};
  if (els.search.value) params.q = els.search.value;
  if (els.subject.value) params.subject = els.subject.value;
  if (els.grade.value) params.grade = els.grade.value;
  if (els.date.value) params.date = els.date.value;
  const { items } = await api.list(params);
  renderRows(items);
}

function renderRows(items){
  els.tableBody.innerHTML = '';
  for (const it of items) {
    const tr = document.createElement('tr');
    tr.innerHTML = `
      <td>${escapeHtml(it.title)}</td>
      <td>${escapeHtml(it.subject)}</td>
      <td>${escapeHtml(it.grade)}</td>
      <td>${it.duration_minutes} min</td>
      <td>${formatDate(it.date)}</td>
      <td>
        <div class="row-actions">
          <button data-edit="${it.id}" class="secondary">Editar</button>
          <button data-del="${it.id}" class="danger">Excluir</button>
        </div>
      </td>`;
    els.tableBody.appendChild(tr);
  }
}

function getFormData(){
  return {
    title: els.title.value.trim(),
    subject: els.fSubject.value.trim(),
    grade: els.fGrade.value.trim(),
    duration_minutes: Number(els.duration.value || '0'),
    date: els.fDate.value || null,
    objectives: els.objectives.value.trim(),
    activities: els.activities.value.trim(),
    materials: els.materials.value.trim(),
    assessment: els.assessment.value.trim(),
  };
}

function setForm(data){
  els.planId.value = data?.id || '';
  els.title.value = data?.title || '';
  els.fSubject.value = data?.subject || '';
  els.fGrade.value = data?.grade || '';
  els.duration.value = data?.duration_minutes || '';
  els.fDate.valueAsDate = data?.date ? new Date(data.date) : null;
  els.objectives.value = data?.objectives || '';
  els.activities.value = data?.activities || '';
  els.materials.value = data?.materials || '';
  els.assessment.value = data?.assessment || '';
  els.formTitle.textContent = data?.id ? 'Editar Plano' : 'Novo Plano';
}

function escapeHtml(s){
  return s?.replace(/[&<>"]+/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c])) ?? '';
}

els.apply.addEventListener('click', load);
els.clear.addEventListener('click', () => { els.search.value=''; els.subject.value=''; els.grade.value=''; els.date.value=''; load(); });

els.tableBody.addEventListener('click', async (e) => {
  const t = e.target;
  if (t.matches('button[data-edit]')){
    const id = t.getAttribute('data-edit');
    const res = await fetch(`/api/lesson-plans/${id}`);
    const data = await res.json();
    setForm(data);
  } else if (t.matches('button[data-del]')){
    const id = t.getAttribute('data-del');
    if (confirm('Excluir este plano?')){
      await api.remove(id);
      await load();
      if (els.planId.value === id) setForm(null);
    }
  }
});

els.form.addEventListener('submit', async (e) => {
  e.preventDefault();
  const data = getFormData();
  if (!data.title || !data.subject || !data.grade || !data.duration_minutes){
    alert('Preencha os campos obrigatórios.');
    return;
  }
  if (els.planId.value){
    await api.update(els.planId.value, data);
  } else {
    await api.create(data);
  }
  setForm(null);
  await load();
});

els.cancelEdit.addEventListener('click', () => setForm(null));

load();


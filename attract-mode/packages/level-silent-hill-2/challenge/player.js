'use strict';
var QUESTIONS = window.QUESTIONS || [];
var i = 0, state = [], submitted = false;
function fresh() {
  state = QUESTIONS.map(function () { return { chosen: null, solved: false }; });
  submitted = false;
  var note = document.getElementById('submitted');
  if (note) note.textContent = '';
}
function api() {
  var w = window;
  while (w) { if (w.API) return w.API; if (w.parent === w) break; w = w.parent; }
  return null;
}
function send(score) {
  try {
    var a = api();
    if (a) {
      a.LMSInitialize('');
      a.LMSSetValue('cmi.core.score.raw', String(Math.round(score * 100 / QUESTIONS.length)));
      a.LMSSetValue('cmi.core.lesson_status', 'completed');
      a.LMSCommit('');
    } else {
      localStorage.setItem('am-challenge-score', String(score));
    }
  } catch (e) {}
}
function show(id) {
  ['toy', 'question', 'end'].forEach(function (k) {
    document.getElementById(k).classList.toggle('on', k === id);
  });
}
function solved() {
  return state.filter(function (st) { return st.solved; }).length;
}
function render() {
  var q = QUESTIONS[i], st = state[i];
  document.getElementById('title').textContent = 'Step ' + (i + 1) + ' of ' + QUESTIONS.length + ' -- ' + q.title;
  document.getElementById('where').textContent = q.checkpoint + ' -- ' + q.idea;
  document.getElementById('ask').textContent = q.ask;
  var pic = document.getElementById('qpic');
  pic.innerHTML = '';
  if (q.picture) {
    var img = document.createElement('img');
    img.src = 'pictures/page-' + String(q.picture).padStart(2, '0') + '.svg';
    img.alt = q.picture_says || 'A picture for this question.';
    pic.appendChild(img);
  }
  var box = document.getElementById('answers');
  box.innerHTML = '';
  q.options.forEach(function (text, k) {
    var b = document.createElement('button');
    b.textContent = text;
    if (st.chosen === k) b.className = st.solved ? 'right' : 'wrong';
    b.onclick = function () { choose(k); };
    box.appendChild(b);
  });
  var fb = document.getElementById('feedback');
  if (st.solved) fb.textContent = q.why;
  else if (st.chosen !== null) fb.textContent = q.slips[st.chosen] || ('Not this one. Look at the picture. The idea is at ' + q.checkpoint + '.');
  else fb.textContent = '';
  document.getElementById('progress').textContent = solved() + ' of ' + QUESTIONS.length + ' solved';
  document.getElementById('back').disabled = i === 0;
  document.getElementById('next').textContent = i === QUESTIONS.length - 1 ? 'Go to the result 🎯' : 'Next ➡️';
}
function choose(k) {
  var q = QUESTIONS[i], st = state[i];
  if (st.solved) return;
  st.chosen = k;
  if (k === q.correct) st.solved = true;
  render();
}
function back() { if (i > 0) { i -= 1; render(); } }
function next() { if (i < QUESTIONS.length - 1) { i += 1; render(); } else { result(); } }
function startQuestions() { i = 0; fresh(); show('question'); render(); }
function result() {
  document.getElementById('result').textContent = 'You solved ' + solved() + ' of ' + QUESTIONS.length + '.';
  var list = document.getElementById('missed');
  list.innerHTML = '';
  QUESTIONS.forEach(function (q, k) {
    if (!state[k].solved) {
      var p = document.createElement('p');
      p.textContent = q.checkpoint + ' -- ' + q.idea + ': the Guide shows the way.';
      list.appendChild(p);
    }
  });
  document.getElementById('submit').hidden = false;
  document.getElementById('again').hidden = true;
  document.getElementById('reset').hidden = true;
  show('end');
}
function submit() {
  send(solved());
  document.getElementById('submitted').textContent = 'Saved. You solved ' + solved() + ' of ' + QUESTIONS.length + '. You can take it again.';
  document.getElementById('submit').hidden = true;
  document.getElementById('again').hidden = false;
  document.getElementById('reset').hidden = false;
}
function again() { i = 0; fresh(); show('question'); render(); }
function reset() { fresh(); i = 0; try { localStorage.removeItem('am-challenge-score'); } catch (e) {} document.getElementById('toybox').hidden = false; show('toy'); }
document.getElementById('start').onclick = function () { document.getElementById('toybox').hidden = true; startQuestions(); };
document.getElementById('back').onclick = back;
document.getElementById('next').onclick = next;
document.getElementById('submit').onclick = submit;
document.getElementById('again').onclick = again;
document.getElementById('reset').onclick = reset;
window.addEventListener('load', function () {
  document.getElementById('toyframe').src = 'toy.html';
  fresh();
  show('toy');
});

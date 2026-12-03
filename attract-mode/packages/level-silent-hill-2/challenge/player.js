'use strict';
var QUESTIONS = window.QUESTIONS || [];
var i = -1, score = 0, missed = [];
function api() {
  var w = window;
  while (w) { if (w.API) return w.API; if (w.parent === w) break; w = w.parent; }
  return null;
}
function send(done) {
  try {
    var a = api();
    if (a) {
      a.LMSInitialize('');
      a.LMSSetValue('cmi.core.score.raw', String(Math.round(score * 100 / QUESTIONS.length)));
      a.LMSSetValue('cmi.core.lesson_status', done ? 'completed' : 'incomplete');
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
function start() {
  document.getElementById('toyframe').src = 'toy.html';
  show('toy');
}
function next() {
  i += 1;
  if (i >= QUESTIONS.length) { end(); return; }
  var q = QUESTIONS[i];
  document.getElementById('ask').textContent = q.ask;
  document.getElementById('where').textContent = q.checkpoint + ' -- ' + q.idea;
  document.getElementById('feedback').textContent = '';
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
    b.onclick = function () { answer(k); };
    box.appendChild(b);
  });
  show('question');
}
function answer(k) {
  var q = QUESTIONS[i];
  var buttons = document.getElementById('answers').querySelectorAll('button');
  buttons.forEach(function (b) { b.disabled = true; });
  if (k === q.correct) {
    score += 1;
    document.getElementById('feedback').textContent = q.why || ('Yes. The right answer is ' + q.options[q.correct] + '.');
  } else {
    missed.push({ idea: q.idea, checkpoint: q.checkpoint });
    document.getElementById('feedback').textContent = q.slips[k] || ('Not this one. The right idea is at ' + q.checkpoint + '. Look at the picture and try the steps again.');
  }
  send(false);
  document.getElementById('nextq').hidden = false;
}
function end() {
  var n = QUESTIONS.length;
  var box = document.getElementById('result');
  box.textContent = score + ' of ' + n;
  var list = document.getElementById('missed');
  list.innerHTML = '';
  missed.forEach(function (m) {
    var p = document.createElement('p');
    p.textContent = m.idea + ' -- ' + m.checkpoint + ' of the Guide shows the way.';
    list.appendChild(p);
  });
  send(true);
  show('end');
}
document.getElementById('start').onclick = function () { document.getElementById('toybox').hidden = true; next(); };
document.getElementById('nextq').onclick = next;
window.addEventListener('load', function () { document.getElementById('toyframe').src = 'toy.html'; show('toy'); });

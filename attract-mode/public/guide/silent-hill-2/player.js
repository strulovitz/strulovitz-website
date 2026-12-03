'use strict';
var pages = Array.prototype.slice.call(document.querySelectorAll('.page'));
var i = 0;
function api() {
  var w = window;
  while (w) {
    if (w.API) return w.API;
    if (w.parent === w) break;
    w = w.parent;
  }
  return null;
}
function remember(n) {
  try {
    var a = api();
    if (a) {
      a.LMSInitialize('');
      a.LMSSetValue('cmi.core.lesson_location', String(n));
      if (n === pages.length - 1) a.LMSSetValue('cmi.core.lesson_status', 'completed');
      a.LMSCommit('');
    } else {
      localStorage.setItem('am-guide-page', String(n));
    }
  } catch (e) {}
}
function show(n) {
  i = Math.max(0, Math.min(pages.length - 1, n));
  pages.forEach(function (p, k) { p.classList.toggle('on', k === i); });
  document.getElementById('counter').textContent = (i + 1) + ' / ' + pages.length;
  var tag = pages[i].querySelector('.tag');
  document.getElementById('where').textContent = tag ? tag.textContent : '';
  document.getElementById('back').disabled = i === 0;
  document.getElementById('next').disabled = i === pages.length - 1;
  remember(i);
}
document.getElementById('back').onclick = function () { show(i - 1); };
document.getElementById('next').onclick = function () { show(i + 1); };
try {
  var a = api(), start = 0;
  if (a) { a.LMSInitialize(''); start = parseInt(a.LMSGetValue('cmi.core.lesson_location'), 10) || 0; }
  else { start = parseInt(localStorage.getItem('am-guide-page'), 10) || 0; }
  show(start);
} catch (e) { show(0); }

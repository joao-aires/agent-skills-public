// Pure render functions: data object in, HTML string out.
(function () {
  const esc = (s) => String(s).replace(/[&<>"]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  const LABEL = { new: 'New', confirmed: 'Confirmed', declined: 'Declined' };
  function badge(status) {
    return `<span class="badge" data-status="${esc(status)}">${esc(LABEL[status])}</span>`;
  }
  function requestRow(r) {
    return `<div class="row"><strong>${esc(r.patient)}</strong><span class="slot">${esc(r.slot)}</span>${badge(r.status)}</div>`;
  }
  window.UI = { badge, requestRow };
})();

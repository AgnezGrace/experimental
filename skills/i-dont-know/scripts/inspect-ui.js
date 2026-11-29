// Run on a rendered page, or pass this file's text to Playwright page.evaluate().
(() => {
  const findings = [];
  const root = document.documentElement;
  const viewport = { width: root.clientWidth, height: root.clientHeight };
  const identify = (node) => node.id ? node.localName + '#' + node.id : node.localName;
  const report = (code, node, evidence) => findings.push({ code, element: identify(node), evidence });

  function visible(node) {
    const box = node.getBoundingClientRect();
    const style = getComputedStyle(node);
    return box.width > 0 && box.height > 0 && style.visibility === 'visible' &&
      !node.closest('[inert], [hidden], dialog:not([open])');
  }

  function namingEvidence(node) {
    const refs = (node.getAttribute('aria-labelledby') || '').trim().split(/\s+/);
    const referenced = refs.map(id => document.getElementById(id)?.textContent || '').join(' ').trim();
    const labels = Array.from(node.labels || []).map(label => label.textContent).join(' ').trim();
    const image = node.querySelector('img[alt]:not([alt=""]), svg title');
    return referenced || node.getAttribute('aria-label')?.trim() || labels ||
      node.getAttribute('title')?.trim() || node.innerText?.trim() ||
      image?.getAttribute('alt')?.trim() || image?.textContent?.trim();
  }

  if (root.scrollWidth > viewport.width + 1) {
    report('document-overflow', root, { scrollWidth: root.scrollWidth, viewportWidth: viewport.width });
  }
  if (navigator.maxTouchPoints && !document.querySelector('meta[name="viewport" i]')) {
    report('check-mobile-viewport', root, 'Touch input detected and viewport metadata absent.');
  }

  for (const node of document.querySelectorAll('button, a[href], [role="button"]')) {
    if (!visible(node)) continue;
    if (!namingEvidence(node)) report('inspect-control-name', node, 'No common naming source found.');
    const {width, height} = node.getBoundingClientRect();
    if (Math.min(width, height) < 24) {
      report('review-target', node, { width: Math.round(width), height: Math.round(height) });
    }
    const text = (node.innerText || '').trim();
    if (/\p{Extended_Pictographic}/u.test(text) && !/[\p{L}\p{N}]/u.test(text)) {
      report('review-emoji-control', node, 'Check whether the emoji is a command or intentional content.');
    }
  }

  for (const field of document.querySelectorAll('input[placeholder], textarea[placeholder]')) {
    if (!visible(field)) continue;
    const visibleLabel = Array.from(field.labels || []).some(label => visible(label) && label.textContent.trim());
    if (!visibleLabel) report('review-visible-field-label', field, 'Check for a persistent visible label.');
  }

  for (const dialog of document.querySelectorAll('dialog[open], [role="dialog"], [role="alertdialog"]')) {
    if (!visible(dialog)) continue;
    const ids = (dialog.getAttribute('aria-labelledby') || '').trim().split(/\s+/);
    if (!dialog.getAttribute('aria-label')?.trim() && !dialog.getAttribute('title')?.trim() &&
        !ids.some(id => document.getElementById(id)?.textContent.trim())) {
      report('inspect-dialog-name', dialog, 'Inspect the accessible title in the accessibility tree.');
    }
  }

  const active = document.activeElement;
  if (active && active !== document.body && active !== root && visible(active)) {
    const r = active.getBoundingClientRect();
    const x = r.left + r.width / 2, y = r.top + r.height / 2;
    if (x >= 0 && x < viewport.width && y >= 0 && y < viewport.height) {
      const hit = document.elementFromPoint(x, y);
      if (hit && !active.contains(hit) && !hit.contains(active)) {
        report('review-focus-occlusion', active, { coveredAtCenterBy: identify(hit) });
      }
    }
  }
  return { viewport, reducedMotion: matchMedia('(prefers-reduced-motion: reduce)').matches, findings };
})()

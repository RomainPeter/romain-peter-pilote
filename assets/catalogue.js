(() => {
  'use strict';
  const catalogue = document.querySelector('[data-catalogue]');
  const normalize = value => value.normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase();
  if (catalogue) {
    document.querySelectorAll('[data-filter-controls]').forEach(el => { el.hidden = false; });
    const input = document.getElementById('publication-search');
    const theme = document.getElementById('publication-theme');
    const status = document.getElementById('publication-status');
    const cards = [...catalogue.querySelectorAll('[data-publication]')];
    const result = document.getElementById('publication-count');
    const empty = document.getElementById('publication-empty');
    const update = () => {
      const query = normalize(input.value.trim());
      let visible = 0;
      cards.forEach(card => {
        const match = (!theme.value || card.dataset.theme === theme.value)
          && (!status.value || card.dataset.status === status.value)
          && (!query || normalize(card.textContent).includes(query));
        card.hidden = !match;
        if (match) visible++;
      });
      result.textContent = `${visible} référence${visible > 1 ? 's' : ''} affichée${visible > 1 ? 's' : ''} sur ${cards.length}`;
      empty.hidden = visible !== 0;
    };
    [input, theme, status].forEach(el => el.addEventListener(el === input ? 'input' : 'change', update));
    document.getElementById('publication-reset').addEventListener('click', () => {
      input.value = ''; theme.value = ''; status.value = ''; update(); input.focus();
    });
    update();
  }
  if (navigator.clipboard && window.isSecureContext) {
    document.querySelectorAll('[data-copy-citation]').forEach(button => {
      button.hidden = false;
      button.addEventListener('click', async () => {
        const text = document.getElementById(button.dataset.copyCitation).textContent.trim();
        try {
          await navigator.clipboard.writeText(text);
          button.textContent = 'Référence copiée';
        } catch {
          button.textContent = 'Sélectionner la référence';
          const selection = window.getSelection();
          const range = document.createRange();
          range.selectNodeContents(document.getElementById(button.dataset.copyCitation));
          selection.removeAllRanges(); selection.addRange(range);
        }
      });
    });
  }
})();


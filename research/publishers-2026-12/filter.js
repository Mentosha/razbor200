const search = document.querySelector('#search');
const publisher = document.querySelector('#publisher');
const format = document.querySelector('#format');
function applyFilters() {
  const phrase = search.value.trim().toLocaleLowerCase();
  let count = 0;
  for (const section of document.querySelectorAll('.group')) {
    let visible = 0;
    for (const card of section.querySelectorAll('.card')) {
      const match = (!publisher.value || publisher.value === section.dataset.pub)
        && (!format.value || format.value === card.dataset.type)
        && card.dataset.q.includes(phrase);
      card.hidden = !match;
      if (match) visible++;
    }
    section.hidden = visible === 0;
    count += visible;
  }
  document.querySelector('#stat').textContent = count ? 'Показано игр: ' + count : 'По этим условиям игр не найдено.';
}
search.addEventListener('input', applyFilters);
publisher.addEventListener('change', applyFilters);
format.addEventListener('change', applyFilters);
applyFilters();

const navigation = document.querySelector('.tabs');
const links = [...navigation.querySelectorAll('a')];
const panels = [...document.querySelectorAll('.panel')];

function showSection() {
  const fragment = window.location.hash.slice(1);
  const target = document.getElementById(fragment);
  const selected = target?.closest('.panel') ?? panels[0];

  for (const panel of panels) {
    panel.hidden = panel !== selected;
  }
  for (const link of links) {
    if (link.hash === '#' + selected.id) {
      link.setAttribute('aria-current', 'location');
    } else {
      link.removeAttribute('aria-current');
    }
  }

  if (target) {
    target.scrollIntoView();
  }
}

window.addEventListener('hashchange', showSection);
showSection();

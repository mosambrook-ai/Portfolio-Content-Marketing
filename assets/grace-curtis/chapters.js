function revealChapter() {
  const anchor = document.getElementById(location.hash.slice(1));
  if (!anchor) return;
  for (let parent = anchor; parent; parent = parent.parentElement) {
    if (parent.tagName === "DETAILS") parent.open = true;
  }
  const destination = anchor.matches("details") ? anchor.querySelector("summary") : anchor;
  if (!destination.matches("summary")) destination.tabIndex = -1;
  destination.focus({preventScroll:true});
  destination.scrollIntoView({block:"start"});
}
window.addEventListener("hashchange", revealChapter);
if (location.hash) revealChapter();

for (const feature of document.querySelectorAll('.grace-strategy [data-switcher]')) {
  const group = feature.querySelector('.choices');
  const controls = Array.from(group.querySelectorAll('button[aria-controls]'));
  const panels = controls.map(control => document.getElementById(control.getAttribute('aria-controls')));
  const isTablist = group.classList.contains('persona-choices');

  if (isTablist) {
    group.setAttribute('role', 'tablist');
    controls.forEach((control, index) => {
      control.setAttribute('role', 'tab');
      panels[index].setAttribute('role', 'tabpanel');
      panels[index].setAttribute('aria-labelledby', control.id);
      panels[index].tabIndex = 0;
    });
    group.addEventListener('keydown', event => {
      const index = controls.indexOf(event.target);
      if (index < 0) return;
      const destinations = {
        ArrowLeft: (index - 1 + controls.length) % controls.length,
        ArrowRight: (index + 1) % controls.length,
        Home: 0,
        End: controls.length - 1,
      };
      if (!Object.hasOwn(destinations, event.key)) return;
      event.preventDefault();
      const next = destinations[event.key];
      select(next);
      controls[next].focus();
    });
  }

  function select(selected) {
    controls.forEach((control, index) => {
      const active = index === selected;
      control.setAttribute(isTablist ? 'aria-selected' : 'aria-pressed', String(active));
      if (isTablist) control.tabIndex = active ? 0 : -1;
      panels[index].hidden = !active;
    });
  }

  controls.forEach((control, index) => {
    control.addEventListener('click', () => select(index));
  });
  select(0);
  feature.classList.add('is-interactive');
}

document.querySelector('a[href="#mind-map-evidence"]')?.addEventListener('click', () => {
  document.getElementById('development-evidence').open = true;
});

const carousel = document.querySelector('[data-campaign-carousel]');
if (carousel) {
  const slides = Array.from(carousel.querySelectorAll('.campaign-slide'));
  const controls = carousel.querySelector('.campaign-controls');
  const counter = carousel.querySelector('.campaign-counter');
  const frames = carousel.querySelector('.campaign-frames');
  let selected = 0;
  let touchStart;
  let swipedAt = -Infinity;

  function selectSlide(index) {
    selected = (index + slides.length) % slides.length;
    slides.forEach((slide, position) => {
      slide.hidden = position !== selected;
    });
    counter.textContent = `${selected + 1} / ${slides.length}`;
  }

  controls.querySelectorAll('[data-slide-step]').forEach(button => {
    button.addEventListener('click', () => selectSlide(selected + Number(button.dataset.slideStep)));
  });

  carousel.addEventListener('keydown', event => {
    if (!['ArrowLeft', 'ArrowRight', 'Home', 'End'].includes(event.key)) return;
    event.preventDefault();
    const slideLinkFocused = frames.contains(document.activeElement);
    if (event.key === 'Home') selectSlide(0);
    if (event.key === 'End') selectSlide(slides.length - 1);
    if (event.key === 'ArrowLeft') selectSlide(selected - 1);
    if (event.key === 'ArrowRight') selectSlide(selected + 1);
    if (slideLinkFocused) slides[selected].querySelector('a').focus({preventScroll: true});
  });

  frames.addEventListener('touchstart', event => {
    touchStart = event.touches.length === 1 ? event.touches[0] : undefined;
  }, {passive: true});
  frames.addEventListener('touchcancel', () => { touchStart = undefined; });
  frames.addEventListener('touchend', event => {
    if (!touchStart) return;
    const finish = Array.from(event.changedTouches).find(touch => touch.identifier === touchStart.identifier);
    if (!finish) return;
    const dx = finish.clientX - touchStart.clientX;
    const dy = finish.clientY - touchStart.clientY;
    touchStart = undefined;
    if (Math.abs(dx) < 45 || Math.abs(dx) <= Math.abs(dy) * 1.25) return;
    swipedAt = performance.now();
    selectSlide(selected + (dx < 0 ? 1 : -1));
  }, {passive: true});
  frames.addEventListener('click', event => {
    if (event.detail && performance.now() - swipedAt < 400) event.preventDefault();
  });

  selectSlide(0);
  controls.hidden = false;
}

const campaignFilm = document.querySelector('.campaign-film video');
if (campaignFilm) {
  const chapter = campaignFilm.closest('details.chapter');
  const storyboard = chapter.querySelectorAll('[data-seek]');
  let selectedTime;
  campaignFilm.addEventListener('loadedmetadata', () => {
    if (selectedTime !== undefined) campaignFilm.currentTime = selectedTime;
  });
  chapter.addEventListener('toggle', () => {
    if (!chapter.open) campaignFilm.pause();
  });
  storyboard.forEach(button => {
    button.addEventListener('click', () => {
      selectedTime = Number(button.dataset.seek);
      if (campaignFilm.readyState >= HTMLMediaElement.HAVE_METADATA) {
        campaignFilm.currentTime = selectedTime;
      } else {
        campaignFilm.preload = 'metadata';
      }
      storyboard.forEach(scene => scene.setAttribute('aria-pressed', String(scene === button)));
    });
  });
}

const calendar = document.getElementById('campaign-calendar');
if (calendar) {
  const filters = calendar.querySelector('.calendar-filters');
  const rows = calendar.querySelectorAll('[data-stage]');
  filters.hidden = false;
  filters.querySelectorAll('button').forEach(button => {
    button.addEventListener('click', () => {
      const stage = button.dataset.calendarFilter;
      let visible = 0;
      rows.forEach(row => {
        row.hidden = stage !== 'All' && row.dataset.stage !== stage;
        if (!row.hidden) visible++;
      });
      filters.querySelectorAll('button').forEach(filter => filter.setAttribute('aria-pressed', String(filter === button)));
      calendar.querySelector('.calendar-status').textContent = `${visible} of ${rows.length} days shown.`;
    });
  });
}

const guide = document.querySelector('#user-guide');
const tabList = guide.querySelector('.guide-index ul');
const tabs = Array.from(tabList.querySelectorAll('a'));
const panels = tabs.map((tab) => document.getElementById(tab.hash.slice(1)));

function keepTabVisible(tab) {
  const listBounds = tabList.getBoundingClientRect();
  const tabBounds = tab.getBoundingClientRect();
  if (tabBounds.left < listBounds.left) {
    tabList.scrollLeft += tabBounds.left - listBounds.left;
  } else if (tabBounds.right > listBounds.right) {
    tabList.scrollLeft += tabBounds.right - listBounds.right;
  }
}

function setTabStop(index) {
  tabs.forEach((tab, position) => {
    tab.tabIndex = position === index ? 0 : -1;
  });
}

function selectTab(index) {
  tabs.forEach((tab, position) => {
    const selected = position === index;
    tab.setAttribute('aria-selected', String(selected));
    panels[position].hidden = !selected;
  });
  setTabStop(index);
  keepTabVisible(tabs[index]);
}

function openTab(index) {
  if (location.hash !== tabs[index].hash) {
    history.pushState(null, '', tabs[index].hash);
  }
  selectTab(index);
}

function syncLocation() {
  const index = tabs.findIndex((tab) => tab.hash === location.hash);
  if (index >= 0) {
    selectTab(index);
    guide.scrollIntoView();
  } else if (!location.hash || location.hash === '#user-guide') {
    selectTab(0);
  }
}

tabList.setAttribute('role', 'tablist');
tabList.setAttribute('aria-label', 'User Guide screens');

tabs.forEach((tab, index) => {
  const panel = panels[index];
  tab.id = `tab-${panel.id}`;
  tab.parentElement.setAttribute('role', 'presentation');
  tab.setAttribute('role', 'tab');
  tab.setAttribute('aria-controls', panel.id);
  panel.setAttribute('role', 'tabpanel');
  panel.setAttribute('aria-labelledby', tab.id);
  panel.tabIndex = 0;

  tab.addEventListener('click', (event) => {
    if (event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
    event.preventDefault();
    openTab(index);
  });

  tab.addEventListener('keydown', (event) => {
    const destinations = {
      ArrowLeft: (index - 1 + tabs.length) % tabs.length,
      ArrowRight: (index + 1) % tabs.length,
      Home: 0,
      End: tabs.length - 1,
    };
    if (event.key === ' ') {
      event.preventDefault();
      openTab(index);
    } else if (Object.hasOwn(destinations, event.key)) {
      event.preventDefault();
      const next = destinations[event.key];
      setTabStop(next);
      tabs[next].focus({ preventScroll: true });
      keepTabVisible(tabs[next]);
    }
  });
});

guide.dataset.tabs = '';
selectTab(0);
syncLocation();
window.addEventListener('hashchange', syncLocation);

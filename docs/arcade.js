import days from './calendar.js';

const portfolio = 'https://elielalaw1.github.io/';
const projects = [
  {
    key: 'orbi',
    title: 'ORBI’s Playground',
    status: 'Presented live · Wisdome Malmö',
    summary: 'We made a character that follows your hand around a dome. I co-created ORBI and worked on the visual direction, gesture mapping and WebGL implementation.',
    image: 'art/orbi.webp',
    alt: 'ORBI projected above the audience at Wisdome Malmö',
  },
  {
    key: 'apex',
    title: 'APEX / VIP',
    status: 'Ongoing research collaboration · Malmö University',
    summary: 'I built mobile Polar H10 recording and a dashboard for reviewing signals and exporting raw CSVs. Recordings are saved locally before they sync.',
    image: 'art/apex.webp',
    alt: 'APEX mobile setup and dashboard from separate synthetic demo runs',
  },
  {
    key: 'sleeve',
    title: 'Sleeve',
    status: 'Individual prototype · Stranded! challenge winner',
    summary: 'I built a wearable camera that saves references for objects you name. A later scan can recognise one of those references and add the object to your logbook.',
    image: 'art/sleeve.webp',
    alt: 'The assembled Sleeve prototype beside the actual logbook interface',
  },
  {
    key: 'likelab',
    title: 'LikeLab',
    status: 'Released on the App Store · Founding Engineer & UX Lead',
    summary: 'I built the creator app, backend and brand dashboard. Creators can apply for campaigns, submit videos and respond to feedback on each video.',
    image: 'art/likelab.webp',
    alt: 'App Store screenshots of LikeLab’s campaign list and creator brief',
  },
  {
    key: 'fitbud',
    title: 'FitBud',
    status: 'Working mobile prototype · Design and development',
    summary: 'I built an app for training, food and check-ins, with strength trends and a coach that answers questions using selected diary summaries.',
    image: 'art/fitbud.webp',
    alt: 'FitBud’s daily overview and contextual coach using fictional demo data',
  },
];

const calendar = document.getElementById('calendar');
const drawing = calendar.getContext('2d');
const colours = ['#2b3629', '#3e5637', '#557e42', '#83ad54', '#c3eb7e'];
const tile = 8;
const topMargin = 20;
if (drawing) {
  for (const [, week, weekday, level] of days) {
    drawing.fillStyle = colours[level];
    drawing.fillRect(week * tile + 1, topMargin + weekday * tile, tile - 2, tile - 2);
  }
  drawing.fillStyle = '#46543a';
  drawing.fillRect(0, 79, calendar.width, 2);
}

const checkpointButtons = Array.from(document.querySelectorAll('[data-project]'));
const player = document.getElementById('player');
const selected = document.getElementById('selected');
const progress = document.getElementById('progress');
const card = document.getElementById('project');
const image = document.getElementById('project-image');
const title = document.getElementById('project-title');
const caseLink = document.getElementById('project-link');
const details = document.getElementById('project-summary');
const status = document.getElementById('project-status');
const discovered = new Set();
let current = 0;

function select(index) {
  current = (index + projects.length) % projects.length;
  for (const [position, button] of checkpointButtons.entries()) {
    button.setAttribute('aria-current', String(position === current));
  }
  const position = checkpointButtons[current].style.getPropertyValue('--column');
  player.style.setProperty('--player-column', position);
  selected.textContent = projects[current].title;
}

function discover() {
  const project = projects[current];
  discovered.add(project.key);
  checkpointButtons[current].dataset.discovered = '';
  progress.textContent = discovered.size === projects.length
    ? 'All 5 projects discovered'
    : `${discovered.size} / ${projects.length} discovered`;
  image.src = project.image;
  image.alt = project.alt;
  title.textContent = project.title;
  details.textContent = project.summary;
  status.textContent = project.status;
  caseLink.href = new URL(`${project.key}.html`, portfolio);
  card.hidden = false;
}

for (const [index, button] of checkpointButtons.entries()) {
  button.addEventListener('click', () => {
    select(index);
    discover();
  });
}

document.getElementById('prev').addEventListener('click', () => select(current - 1));
document.getElementById('next').addEventListener('click', () => select(current + 1));
document.getElementById('discover').addEventListener('click', discover);

const consolePanel = document.querySelector('.console');
consolePanel.addEventListener('keydown', (event) => {
  if (event.altKey || event.ctrlKey || event.metaKey || event.shiftKey) return;
  if (event.key === 'ArrowLeft' || event.key === 'ArrowRight') {
    event.preventDefault();
    select(current + (event.key === 'ArrowLeft' ? -1 : 1));
    checkpointButtons[current].focus({ preventScroll: true });
  }
});
select(0);
player.hidden = false;
progress.hidden = false;
consolePanel.classList.add('ready');

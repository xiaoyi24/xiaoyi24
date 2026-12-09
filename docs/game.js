const boards = [
  ["#######","#S...A#","#.###.#","#.....#","#.###.#","#B...D#","#######"],
  ["#######","#..A..#","#.#.#.#","#S....#","##.##.#","#B...D#","#######"],
  ["#######","#..#D.#","#S..B##","#.#.###","#.....#","##...A#","#######"]
];
const vectors = {up: [-1,0], left: [0,-1], down: [1,0], right: [0,1]};
const keys = {ArrowUp:"up",w:"up",ArrowLeft:"left",a:"left",ArrowDown:"down",s:"down",ArrowRight:"right",d:"right"};
const board = document.querySelector("#board");
const statusLine = document.querySelector("#status");
const next = document.querySelector("#next");
let level = 0, row, col, moves, collected, won, duck;
function paint() {
  duck.style.transform = `translate(${100*col}%,${100*row}%)`;
  document.querySelector("#score").textContent = `${collected.size}/2 chips · ${moves} moves`;
  board.querySelector(".dock").classList.toggle("ready", collected.size === 2);
  board.setAttribute("aria-label", `MicroDuck at row ${row+1}, column ${col+1}. ${collected.size} of 2 chips collected.`);
}
function start() {
  board.replaceChildren(); collected = new Set(); moves = 0; won = false; next.hidden = true;
  document.querySelector("#level").textContent = `Board ${level+1} / ${boards.length}`;
  boards[level].forEach((line,r) => [...line].forEach((tile,c) => {
    const cell = document.createElement("span"); cell.className = "cell";
    if (tile === "#") cell.classList.add("wall");
    if ("AB".includes(tile)) { cell.classList.add("chip"); cell.dataset.chip = tile; }
    if (tile === "D") cell.classList.add("dock");
    if (tile === "S") { row = r; col = c; }
    board.append(cell);
  }));
  duck = document.createElement("img"); duck.className = "duck"; duck.src = "duck.png"; duck.alt = ""; board.append(duck);
  statusLine.textContent = "Two chips to collect."; paint();
}
function slide(direction) {
  if (won) return;
  const [dy,dx] = vectors[direction];
  if (boards[level][row+dy][col+dx] === "#") { statusLine.textContent = "Bumper. Try another direction."; return; }
  moves++;
  while (boards[level][row+dy][col+dx] !== "#") {
    row += dy; col += dx;
    const tile = boards[level][row][col];
    if ("AB".includes(tile) && !collected.has(tile)) {
      collected.add(tile); board.querySelector(`[data-chip="${tile}"]`).classList.remove("chip");
    }
    if (tile === "D" && collected.size === 2) { won = true; break; }
  }
  paint();
  if (won) {
    statusLine.textContent = level === boards.length-1 ? "All boards cleared. Nice docking!" : "Docked! Board cleared.";
    next.textContent = level === boards.length-1 ? "Play again ↺" : "Next board →"; next.hidden = false;
  } else {
    statusLine.textContent = ["Find both gold chips.", "One more chip.", "Dock powered. Slide onto the mint pad."][collected.size];
  }
}
document.addEventListener("keydown", event => {
  if (event.altKey || event.ctrlKey || event.metaKey || !Object.hasOwn(keys,event.key)) return;
  event.preventDefault(); if (!event.repeat) slide(keys[event.key]);
});
document.querySelectorAll("[data-dir]").forEach(b => b.addEventListener("click",() => slide(b.dataset.dir)));
document.querySelector("#reset").addEventListener("click",start);
next.addEventListener("click",() => { level=(level+1)%boards.length; start(); });
start();

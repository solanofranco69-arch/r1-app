// Tiny bit of JS to prove the app is interactive on the device.
const clockEl = document.getElementById("clock");

function tick() {
  const now = new Date();
  const pad = (n) => String(n).padStart(2, "0");
  clockEl.textContent = `${pad(now.getHours())}:${pad(now.getMinutes())}:${pad(now.getSeconds())}`;
}

tick();
setInterval(tick, 1000);

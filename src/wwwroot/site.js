// Hue is random. Lightness is fixed and dark, so the text is always readable on white.
function colourFor(hue) {
  return `hsl(${hue} 70% 27%)`;
}

let hue = 0;
let presses = 0;

document.getElementById("press").addEventListener("click", () => {
  // Move 40 to 319 degrees round the colour wheel, so every press is a visible change.
  hue = (hue + 40 + Math.floor(Math.random() * 280)) % 360;
  document.getElementById("message").style.color = colourFor(hue);

  presses += 1;
  document.getElementById("count").textContent = `Pressed ${presses} ${presses === 1 ? "time" : "times"}`;
});

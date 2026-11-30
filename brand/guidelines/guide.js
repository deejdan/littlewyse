"use strict";

const rootStyles = getComputedStyle(document.documentElement);
const copyFeedback = document.querySelector("#copy-feedback");

function color(token) {
  return rootStyles.getPropertyValue(`--lw-${token}`).trim();
}

function channels(hex) {
  return hex.slice(1).match(/../g).map((part) => Number.parseInt(part, 16));
}

function luminance(hex) {
  const [red, green, blue] = channels(hex).map((channel) => {
    const value = channel / 255;
    return value <= 0.04045 ? value / 12.92 : ((value + 0.055) / 1.055) ** 2.4;
  });
  return 0.2126 * red + 0.7152 * green + 0.0722 * blue;
}

function contrast(foreground, background) {
  const foregroundLuminance = luminance(foreground);
  const backgroundLuminance = luminance(background);
  return (Math.max(foregroundLuminance, backgroundLuminance) + 0.05)
    / (Math.min(foregroundLuminance, backgroundLuminance) + 0.05);
}

for (const swatch of document.querySelectorAll("[data-token]")) {
  const name = swatch.querySelector("h3").textContent;
  const hex = color(swatch.dataset.token);
  const output = swatch.querySelector("[data-hex]");
  const button = swatch.querySelector("[data-copy]");
  output.textContent = hex;
  swatch.querySelector("[data-rgb]").textContent = `RGB ${channels(hex).join(", ")}`;
  button.setAttribute("aria-label", `Copy ${name} hex value`);
  button.hidden = false;
  button.addEventListener("click", async () => {
    try {
      await navigator.clipboard.writeText(hex);
      copyFeedback.textContent = `Copied ${name} ${hex}.`;
    } catch {
      const selection = window.getSelection();
      const range = document.createRange();
      range.selectNodeContents(output);
      selection.removeAllRanges();
      selection.addRange(range);
      copyFeedback.textContent = `Selected ${name} ${hex}. Use your copy shortcut.`;
    }
  });
}

for (const pair of document.querySelectorAll("[data-fg][data-bg]")) {
  const foreground = color(pair.dataset.fg);
  const background = color(pair.dataset.bg);
  pair.style.setProperty("--fg", foreground);
  pair.style.setProperty("--bg", background);
  pair.querySelector("[data-ratio]").textContent = `${contrast(foreground, background).toFixed(2)}:1`;
}

for (const element of document.querySelectorAll("[data-value]")) {
  element.textContent = color(element.dataset.value);
}

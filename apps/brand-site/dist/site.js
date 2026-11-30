"use strict";

const printActivity = document.querySelector(".print-button");
printActivity.hidden = false;
printActivity.addEventListener("click", () => window.print());

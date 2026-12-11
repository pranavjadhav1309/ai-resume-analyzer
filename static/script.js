const input = document.getElementById("resume");
const fileName = document.getElementById("file-name");
const zone = document.querySelector(".drop-zone");

// Show the chosen file's name
input.addEventListener("change", () => {
    if (input.files.length > 0) {
        fileName.textContent = input.files[0].name;
    }
});

// Highlight the box while a file is dragged over it
input.addEventListener("dragenter", () => zone.classList.add("dragging"));
input.addEventListener("dragleave", () => zone.classList.remove("dragging"));
input.addEventListener("drop", () => zone.classList.remove("dragging"));
// Filter the student list while the teacher is typing
const searchInput = document.getElementById("search");

searchInput.addEventListener("input", function () {
    const text = searchInput.value.toLowerCase();
    const rows = document.querySelectorAll(".student-row");

    for (const row of rows) {
        const info = row.querySelector(".student-info").textContent.toLowerCase();

        if (info.includes(text)) {
            row.style.display = "";
        } else {
            row.style.display = "none";
        }
    }
});
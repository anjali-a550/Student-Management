

document.addEventListener("DOMContentLoaded", function () {
    const loadButton = document.getElementById("loadApi");
    const output = document.getElementById("apiResult");

    if (loadButton) {
        loadButton.addEventListener("click", async function () {
            output.textContent = "Loading...";
            try {
                const response = await fetch("/api/students/");
                if (!response.ok) {
                    throw new Error("Server returned " + response.status);
                }
                const students = await response.json();
                output.textContent = JSON.stringify(students, null, 2);
            } catch (error) {
                output.textContent = "API error: " + error.message;
            }
        });
    }
});

async function updateDashboard() {
    try {
        const response = await fetch("/api/live-data");
        const data = await response.json();

        document.getElementById("total").textContent = data.total;
        document.getElementById("attacks").textContent = data.attacks;
        document.getElementById("benign").textContent = data.benign;
        document.getElementById("threat").textContent = data.threat;
        document.getElementById("time").textContent = "Last Update: " + data.time;
        document.getElementById("batch").textContent = "Latest Batch: " + data.batch;
        document.getElementById("message").textContent = data.message;

    } catch (error) {
        document.getElementById("message").textContent =
            "Waiting for Live Detection Server...";
    }
}

setInterval(updateDashboard, 1000);
updateDashboard();
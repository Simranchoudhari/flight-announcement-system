async function checkServer() {
    try {
        const res = await fetch("/whoami");
        const data = await res.json();
        document.getElementById("server-status").innerText = data.server || "Both servers are down";
    } catch (err) {
        document.getElementById("server-status").innerText = "Error connecting to server";
    }
}

async function scheduleAnnouncement() {
    const flight = document.getElementById("flight").value;
    const boarding_state = document.getElementById("boarding_state").value;
    const destination_state = document.getElementById("destination_state").value;
    const time = document.getElementById("time").value;
    const message = document.getElementById("message").value;

    if (!flight || !boarding_state || !destination_state || !time || !message) {
        return alert("Please fill all fields!");
    }

    try {
        const res = await fetch("/schedule_announcement", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ flight, boarding_state, destination_state, time, message })
        });
        const data = await res.json();
        if (data.status === "success") {
            alert("Announcement scheduled!");
            loadAnnouncements();
        } else {
            alert("Error: " + data.error);
        }
    } catch (err) {
        alert("Failed to schedule announcement");
    }
}

async function loadAnnouncements() {
    try {
        const res = await fetch("/get_announcements");
        const data = await res.json();
        const tbody = document.querySelector("#announcements-table tbody");
        tbody.innerHTML = "";
        data.announcements.forEach(a => {
            const row = `<tr>
                <td>${a.flight}</td>
                <td>${a.boarding_state}</td>
                <td>${a.destination_state}</td>
                <td>${a.message}</td>
                <td>${a.time}</td>
            </tr>`;
            tbody.innerHTML += row;
        });
    } catch (err) {
        console.log("Failed to load announcements");
    }
}

// Initialize
setInterval(checkServer, 5000);
checkServer();
loadAnnouncements();

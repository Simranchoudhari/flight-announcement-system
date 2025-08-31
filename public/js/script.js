document.addEventListener('DOMContentLoaded', () => {
    const announcementForm = document.getElementById('announcementForm');
    const announcementAudio = document.getElementById('announcementAudio');
    const messageDiv = document.getElementById('message');
    const showAdminFeaturesBtn = document.getElementById('showAdminFeatures');
    const adminPanel = document.getElementById('adminPanel');

    const addFlightForm = document.getElementById('addFlightForm');
    const flightList = document.getElementById('flightList');
    const addAnnouncementForm = document.getElementById('addAnnouncementForm');
    const announcementTemplateList = document.getElementById('announcementTemplateList');

    showAdminFeaturesBtn.addEventListener('click', () => {
        adminPanel.style.display = adminPanel.style.display === 'none' ? 'block' : 'none';
        if (adminPanel.style.display === 'block') {
            fetchFlights();
            fetchAnnouncementTemplates();
        }
    });

    // --- Announcement Generation ---
    announcementForm.addEventListener('submit', async (e) => {
        e.preventDefault();
        messageDiv.textContent = 'Generating announcement...';
        announcementAudio.src = '';
        announcementAudio.pause();

        const formData = new FormData(announcementForm);
        const data = Object.fromEntries(formData.entries());

        try {
            const response = await fetch('/api/announce', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify(data)
            });

            const result = await response.json();

            if (response.ok) {
                messageDiv.textContent = result.message;
                announcementAudio.src = result.audioUrl;
                announcementAudio.play();
            } else {
                messageDiv.textContent = `Error: ${result.message}`;
            }
        } catch (error) {
            console.error('Fetch error:', error);
            messageDiv.textContent = 'An error occurred. Please try again.';
        }
    });

    // --- Admin Features (Simplified for frontend demo) ---

    // Fetch and display flights
    async function fetchFlights() {
        try {
            const response = await fetch('/admin/flights');
            const flights = await response.json();
            flightList.innerHTML = ''; // Clear existing list
            flights.forEach(flight => {
                const li = document.createElement('li');
                li.innerHTML = `
                    <span>${flight.flightNumber} - ${flight.destination} (${flight.status})</span>
                    <div>
                        <button class="edit-btn" data-id="${flight._id}" data-type="flight">Edit</button>
                        <button class="delete-btn" data-id="${flight._id}" data-type="flight">Delete</button>
                    </div>
                `;
                flightList.appendChild(li);
            });
        } catch (error) {
            console.error('Error fetching flights:', error);
        }
    }

    // Add Flight
    addFlightForm.addEventListener('submit', async (e) => {
        e.preventDefault();
        const formData = new FormData(addFlightForm);
        const data = Object.fromEntries(formData.entries());
        data.scheduledTime = data.scheduledTime ? new Date(data.scheduledTime).toISOString() : undefined; // Format date

        try {
            const response = await fetch('/admin/flights', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify(data)
            });
            const result = await response.json();
            if (response.ok) {
                alert('Flight added successfully!');
                addFlightForm.reset();
                fetchFlights();
            } else {
                alert(`Error adding flight: ${result.message}`);
            }
        } catch (error) {
            console.error('Error adding flight:', error);
            alert('An error occurred while adding flight.');
        }
    });

    // Handle Edit/Delete for Flights (Delegation)
    flightList.addEventListener('click', async (e) => {
        if (e.target.classList.contains('delete-btn') && e.target.dataset.type === 'flight') {
            const id = e.target.dataset.id;
            const username = prompt("Enter admin username:");
            const password = prompt("Enter admin password:");
            if (!username || !password) return alert("Admin credentials required.");

            if (confirm('Are you sure you want to delete this flight?')) {
                try {
                    const response = await fetch(`/admin/flights/${id}`, {
                        method: 'DELETE',
                        headers: { 'Content-Type': 'application/json' },
                        body: JSON.stringify({ username, password })
                    });
                    const result = await response.json();
                    if (response.ok) {
                        alert('Flight deleted!');
                        fetchFlights();
                    } else {
                        alert(`Error deleting flight: ${result.message}`);
                    }
                } catch (error) {
                    console.error('Error deleting flight:', error);
                    alert('An error occurred while deleting flight.');
                }
            }
        }
        // Edit functionality would be more complex, involving populating a form
        // For simplicity, it's omitted but would follow a similar pattern (GET, PUT)
        if (e.target.classList.contains('edit-btn') && e.target.dataset.type === 'flight') {
            alert('Edit functionality not implemented in this basic demo.');
            // You would fetch the flight details for 'id' and populate a form
            // Then send a PUT request to /admin/flights/:id
        }
    });

    // Fetch and display announcement templates
    async function fetchAnnouncementTemplates() {
        try {
            const response = await fetch('/admin/announcements');
            const templates = await response.json();
            announcementTemplateList.innerHTML = '';
            templates.forEach(template => {
                const li = document.createElement('li');
                li.innerHTML = `
                    <span>${template.type} (EN: ${template.templateEnglish.substring(0, 30)}... | HI: ${template.templateHindi.substring(0, 30)}...)</span>
                    <div>
                        <button class="edit-btn" data-id="${template._id}" data-type="announcement">Edit</button>
                        <button class="delete-btn" data-id="${template._id}" data-type="announcement">Delete</button>
                    </div>
                `;
                announcementTemplateList.appendChild(li);
            });
        } catch (error) {
            console.error('Error fetching announcement templates:', error);
        }
    }

    // Add Announcement Template
    addAnnouncementForm.addEventListener('submit', async (e) => {
        e.preventDefault();
        const formData = new FormData(addAnnouncementForm);
        const data = Object.fromEntries(formData.entries());
        data.variables = data.variables.split(',').map(v => v.trim()).filter(v => v.length > 0);

        try {
            const response = await fetch('/admin/announcements', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify(data)
            });
            const result = await response.json();
            if (response.ok) {
                alert('Announcement template added successfully!');
                addAnnouncementForm.reset();
                fetchAnnouncementTemplates();
            } else {
                alert(`Error adding template: ${result.message}`);
            }
        } catch (error) {
            console.error('Error adding announcement template:', error);
            alert('An error occurred while adding template.');
        }
    });

    // Handle Edit/Delete for Announcement Templates
    announcementTemplateList.addEventListener('click', async (e) => {
        if (e.target.classList.contains('delete-btn') && e.target.dataset.type === 'announcement') {
            const id = e.target.dataset.id;
            const username = prompt("Enter admin username:");
            const password = prompt("Enter admin password:");
            if (!username || !password) return alert("Admin credentials required.");

            if (confirm('Are you sure you want to delete this announcement template?')) {
                try {
                    const response = await fetch(`/admin/announcements/${id}`, {
                        method: 'DELETE',
                        headers: { 'Content-Type': 'application/json' },
                        body: JSON.stringify({ username, password })
                    });
                    const result = await response.json();
                    if (response.ok) {
                        alert('Announcement template deleted!');
                        fetchAnnouncementTemplates();
                    } else {
                        alert(`Error deleting template: ${result.message}`);
                    }
                } catch (error) {
                    console.error('Error deleting template:', error);
                    alert('An error occurred while deleting template.');
                }
            }
        }
        if (e.target.classList.contains('edit-btn') && e.target.dataset.type === 'announcement') {
            alert('Edit functionality not implemented in this basic demo.');
        }
    });
});
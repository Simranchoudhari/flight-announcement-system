const express = require('express');
const router = express.Router();
const Flight = require('../models/flight');
const Announcement = require('../models/announcement');
const bcrypt = require('bcryptjs'); // For password hashing (optional, but good practice)

// Basic authentication middleware (for demonstration)
const authenticateAdmin = (req, res, next) => {
    const { username, password } = req.body; // For simplicity, taking from body

    // In a real app, use session/token-based authentication after login
    if (username === process.env.ADMIN_USERNAME && password === process.env.ADMIN_PASSWORD) {
        next();
    } else {
        res.status(401).json({ message: 'Unauthorized access' });
    }
};

// --- Flight Management ---

// Get all flights
router.get('/flights', async (req, res) => {
    try {
        const flights = await Flight.find();
        res.json(flights);
    } catch (error) {
        res.status(500).json({ message: 'Error fetching flights', error: error.message });
    }
});

// Add a new flight (requires authentication)
router.post('/flights', authenticateAdmin, async (req, res) => {
    try {
        const newFlight = new Flight(req.body);
        await newFlight.save();
        res.status(201).json(newFlight);
    } catch (error) {
        res.status(400).json({ message: 'Error adding flight', error: error.message });
    }
});

// Update a flight (requires authentication)
router.put('/flights/:id', authenticateAdmin, async (req, res) => {
    try {
        const updatedFlight = await Flight.findByIdAndUpdate(req.params.id, req.body, { new: true });
        if (!updatedFlight) {
            return res.status(404).json({ message: 'Flight not found' });
        }
        res.json(updatedFlight);
    } catch (error) {
        res.status(400).json({ message: 'Error updating flight', error: error.message });
    }
});

// Delete a flight (requires authentication)
router.delete('/flights/:id', authenticateAdmin, async (req, res) => {
    try {
        const deletedFlight = await Flight.findByIdAndDelete(req.params.id);
        if (!deletedFlight) {
            return res.status(404).json({ message: 'Flight not found' });
        }
        res.json({ message: 'Flight deleted successfully' });
    } catch (error) {
        res.status(500).json({ message: 'Error deleting flight', error: error.message });
    }
});

// --- Announcement Template Management ---

// Get all announcement templates
router.get('/announcements', async (req, res) => {
    try {
        const announcements = await Announcement.find();
        res.json(announcements);
    } catch (error) {
        res.status(500).json({ message: 'Error fetching announcements', error: error.message });
    }
});

// Add a new announcement template (requires authentication)
router.post('/announcements', authenticateAdmin, async (req, res) => {
    try {
        const newAnnouncement = new Announcement(req.body);
        await newAnnouncement.save();
        res.status(201).json(newAnnouncement);
    } catch (error) {
        res.status(400).json({ message: 'Error adding announcement', error: error.message });
    }
});

// Update an announcement template (requires authentication)
router.put('/announcements/:id', authenticateAdmin, async (req, res) => {
    try {
        const updatedAnnouncement = await Announcement.findByIdAndUpdate(req.params.id, req.body, { new: true });
        if (!updatedAnnouncement) {
            return res.status(404).json({ message: 'Announcement not found' });
        }
        res.json(updatedAnnouncement);
    } catch (error) {
        res.status(400).json({ message: 'Error updating announcement', error: error.message });
    }
});

// Delete an announcement template (requires authentication)
router.delete('/announcements/:id', authenticateAdmin, async (req, res) => {
    try {
        const deletedAnnouncement = await Announcement.findByIdAndDelete(req.params.id);
        if (!deletedAnnouncement) {
            return res.status(404).json({ message: 'Announcement not found' });
        }
        res.json({ message: 'Announcement deleted successfully' });
    } catch (error) {
        res.status(500).json({ message: 'Error deleting announcement', error: error.message });
    }
});

module.exports = router;
const express = require('express');
const router = express.Router();
const Flight = require('../models/flight');
const Announcement = require('../models/announcement');
const { generateAnnouncementAudio } = require('../utils/tts');
const { v4: uuidv4 } = require('uuid'); // For unique filenames

// Helper to replace variables in announcement templates
const populateTemplate = (template, data) => {
    let populatedText = template;
    for (const key in data) {
        populatedText = populatedText.replace(new RegExp(`{{${key}}}`, 'g'), data[key]);
    }
    return populatedText;
};

router.post('/announce', async (req, res) => {
    const { flightNumber, destination, type, language } = req.body;

    if (!flightNumber || !destination || !type || !language) {
        return res.status(400).json({ message: 'Missing required fields.' });
    }

    try {
        const flight = await Flight.findOne({ flightNumber, destination });
        if (!flight) {
            return res.status(404).json({ message: 'Flight not found.' });
        }

        const announcementTemplate = await Announcement.findOne({ type });
        if (!announcementTemplate) {
            return res.status(404).json({ message: 'Announcement template not found for this type.' });
        }

        const announcementData = {
            flightNumber: flight.flightNumber,
            destination: flight.destination,
            origin: flight.origin,
            scheduledTime: new Date(flight.scheduledTime).toLocaleTimeString('en-IN', { hour: '2-digit', minute: '2-digit' }),
            status: flight.status
            // Add more variables as needed based on your templates
        };

        let announcementText;
        if (language === 'en') {
            announcementText = populateTemplate(announcementTemplate.templateEnglish, announcementData);
        } else if (language === 'hi') {
            announcementText = populateTemplate(announcementTemplate.templateHindi, announcementData);
        } else {
            return res.status(400).json({ message: 'Unsupported language.' });
        }

        const filename = uuidv4(); // Generate a unique filename
        const audioUrl = await generateAnnouncementAudio(announcementText, language, filename);

        res.json({ message: 'Announcement generated', audioUrl });

    } catch (error) {
        console.error('Error generating announcement:', error);
        res.status(500).json({ message: 'Error generating announcement', error: error.message });
    }
});

module.exports = router;
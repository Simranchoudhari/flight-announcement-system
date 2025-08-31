const mongoose = require('mongoose');

const announcementSchema = new mongoose.Schema({
    type: { type: String, enum: ['departure', 'arrival', 'boarding', 'delay', 'cancellation'], required: true },
    templateEnglish: { type: String, required: true },
    templateHindi: { type: String, required: true },
    variables: [String] // e.g., ['flightNumber', 'destination', 'time']
});

// THIS IS THE CRITICAL CORRECTION:
// Check if the 'Announcement' model already exists. If it does, use it.
// Otherwise, compile and register the new 'Announcement' model.
const Announcement = mongoose.models.Announcement || mongoose.model('Announcement', announcementSchema);

module.exports = Announcement; // Export the model (either existing or newly compiled)
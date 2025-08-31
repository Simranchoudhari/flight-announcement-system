const mongoose = require('mongoose');

// Define the schema for the Flight model
const FlightSchema = new mongoose.Schema({
    flightNumber: {
        type: String,
        required: true,
        unique: true
    },
    destination: {
        type: String,
        required: true
    },
    origin: {
        type: String,
        required: true,
        default: 'Your City'
    },
    departureTime: {
        type: Date,
        required: true,
        default: Date.now
    },
    status: {
        type: String,
        required: true,
        default: 'On Time'
    }
});

// Create and export the Flight model
module.exports = mongoose.model('Flight', FlightSchema);
// Inside your C:\Users\Dell\OneDrive\Desktop\flight-announcement-system\models\flight.js file

const mongoose = require('mongoose');

const flightSchema = new mongoose.Schema({
  flightNumber: { type: String, required: true, unique: true },
  airline: { type: String, required: true },
  origin: { type: String, required: true },
  destination: { type: String, required: true },
  departureTime: { type: Date, required: true },
  status: {
    type: String,
    enum: ['On Time', 'Delayed', 'Cancelled', 'Boarding', 'Departed', 'Arrived'],
    default: 'On Time'
  }
}, { timestamps: true });

// THIS IS THE CRITICAL CORRECTION:
// Check if the model already exists before defining it to prevent OverwriteModelError
const Flight = mongoose.models.Flight || mongoose.model('Flight', flightSchema);

module.exports = Flight;
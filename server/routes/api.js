const express = require('express');
const router = express.Router();

// The correct path should be '../models/flights' with an 's' at the end.
const Flight = require('../models/flights');

// GET all flights
router.get('/', async (req, res) => {
    try {
        const flights = await Flight.find();
        res.json(flights);
    } catch (err) {
        res.status(500).json({ message: err.message });
    }
});

// POST a new flight
router.post('/', async (req, res) => {
    const flight = new Flight({
        flightNumber: req.body.flightNumber,
        departureTime: req.body.departureTime,
        arrivalTime: req.body.arrivalTime,
        origin: req.body.origin,
        destination: req.body.destination,
        status: req.body.status
    });

    try {
        const newFlight = await flight.save();
        res.status(201).json(newFlight);
    } catch (err) {
        res.status(400).json({ message: err.message });
    }
});

// PATCH a flight
router.patch('/:id', async (req, res) => {
    try {
        const flight = await Flight.findById(req.params.id);
        if (flight == null) {
            return res.status(404).json({ message: 'Cannot find flight' });
        }

        if (req.body.status != null) {
            flight.status = req.body.status;
        }

        const updatedFlight = await flight.save();
        res.json(updatedFlight);
    } catch (err) {
        res.status(400).json({ message: err.message });
    }
});

module.exports = router;

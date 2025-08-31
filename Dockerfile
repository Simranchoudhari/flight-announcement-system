# Use an official Node.js runtime as a parent image
FROM node:18-alpine

# Set the working directory inside the container
WORKDIR /usr/src/app

# Copy package.json and package-lock.json first to leverage Docker's build cache.
# This assumes package.json is in your project root, which it should be.
COPY package*.json ./

# Install application dependencies
RUN npm install

# Copy the rest of your application code into the container
# This copies your 'public', 'routes', 'models', 'utils', etc. directories
COPY . .

# IMPORTANT for say.js (tts.js typically uses this for speech synthesis on Linux)
RUN apk add --no-cache espeak

# Create the directory for storing generated audio files and ensure it's writable
# The 'public/audio' path is relative to /usr/src/app, which is correct since public/ is in the root.
RUN mkdir -p public/audio && chmod -R 777 public/audio

# Expose the port that your Node.js application listens on
EXPOSE 3000

# Define environment variables (These are usually picked up from .env or docker-compose)
ENV MONGODB_URI=mongodb://mongodb:27017/flightAnnouncements
ENV PORT=3000

# Command to run the application when the container starts
# CRITICAL FIX: Points to app.js inside the public directory
CMD [ "node", "public/app.js" ]
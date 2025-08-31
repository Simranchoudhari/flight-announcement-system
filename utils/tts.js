const say = require('say');
const path = require('path');
const fs = require('fs');

const AUDIO_DIR = path.join(__dirname, '..', 'public', 'audio');

// Ensure audio directory exists
if (!fs.existsSync(AUDIO_DIR)) {
    fs.mkdirSync(AUDIO_DIR);
}

const generateAnnouncementAudio = (text, language = 'en', filename) => {
    return new Promise((resolve, reject) => {
        const audioFilePath = path.join(AUDIO_DIR, `${filename}.mp3`); // Or .aiff, depending on 'say'
        let voice;

        // Choose voice based on language (might need specific voices installed on your OS)
        if (language === 'hi') {
            // You'll need to find a Hindi voice available on your OS.
            // On macOS, 'Veena' might be available. On Windows/Linux, you might need to install one.
            // For production, consider external TTS APIs (Google Cloud TTS, AWS Polly)
            voice = 'Google Hindi'; // Example, verify available voices
            // If `say` doesn't find it, it will use default.
        } else {
            voice = 'Alex'; // Default English voice on macOS, or 'David', 'Zira' on Windows
        }

        say.export(text, voice, 1, audioFilePath, (err) => {
            if (err) {
                console.error(`Error generating audio for ${language}:`, err);
                // Try again without specifying a voice if the voice wasn't found
                say.export(text, null, 1, audioFilePath, (err) => {
                    if (err) return reject(err);
                    resolve(`/audio/${filename}.mp3`);
                });
            } else {
                resolve(`/audio/${filename}.mp3`);
            }
        });
    });
};

module.exports = { generateAnnouncementAudio };
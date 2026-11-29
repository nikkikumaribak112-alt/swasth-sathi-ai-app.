const question = document.getElementById("question");
const language = document.getElementById("language");
const statusBox = document.getElementById("status");
const answerBox = document.getElementById("answer");
const answerText = document.getElementById("answerText");


document.getElementById("speak").addEventListener("click", () => {

    const SpeechRecognition =
        window.SpeechRecognition ||
        window.webkitSpeechRecognition;

    if (!SpeechRecognition) {
        statusBox.textContent =
            "इस ब्राउज़र में voice input उपलब्ध नहीं है।";
        return;
    }

    const recognition = new SpeechRecognition();

    recognition.lang =
        language.value === "en" ? "en-IN" : "hi-IN";

    recognition.interimResults = false;

    statusBox.textContent = "सुन रहा है...";

    recognition.onresult = event => {
        question.value = event.results[0][0].transcript;

        statusBox.textContent =
            "आपकी बात लिख दी गई है। अब जानकारी प्राप्त करें दबाएँ।";
    };

    recognition.onerror = () => {
        statusBox.textContent =
            "Voice input नहीं चल पाया। कृपया लिखकर भेजें।";
    };

    recognition.start();
});


document.getElementById("send").addEventListener("click", async () => {

    if (!question.value.trim()) {
        statusBox.textContent =
            "पहले अपनी परेशानी लिखें या बोलें.";
        return;
    }

    statusBox.textContent = "जवाब तैयार हो रहा है...";

    try {
        const response = await fetch("/ask", {
            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify({
                text: question.value,
                language: language.value
            })
        });

        const data = await response.json();

        answerText.textContent =
            data.answer + "\n\n" + data.notice;

        answerBox.hidden = false;

        statusBox.textContent = "जवाब तैयार है।";

    } catch (error) {
        statusBox.textContent =
            "सर्वर से संपर्क नहीं हो पाया।";
    }
});


document.getElementById("read").addEventListener("click", () => {

    if (!("speechSynthesis" in window)) {
        statusBox.textContent =
            "इस ब्राउज़र में आवाज़ की सुविधा उपलब्ध नहीं है.";
        return;
    }

    const utterance =
        new SpeechSynthesisUtterance(answerText.textContent);

    utterance.lang =
        language.value === "en" ? "en-IN" : "hi-IN";

    speechSynthesis.speak(utterance);
});
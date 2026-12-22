import importlib
import io
import sys
import unittest
from contextlib import redirect_stdout
from unittest.mock import MagicMock, patch


class SpeechTests(unittest.TestCase):
    def setUp(self):
        self.sr = MagicMock()
        self.sr.Recognizer.return_value = self.recognizer = MagicMock()
        dependencies = {
            "speech_recognition": self.sr,
            "pyttsx3": MagicMock(),
        }
        self.modules = patch.dict(sys.modules, dependencies)
        self.modules.start()
        self.addCleanup(self.modules.stop)
        sys.modules.pop("speech", None)
        self.speech = importlib.import_module("speech")

    def test_missing_microphone_prints_message_and_returns_empty(self):
        self.sr.Microphone.side_effect = OSError("no default input device")
        output = io.StringIO()
        with redirect_stdout(output):
            result = self.speech.recognize_speech()
        self.assertEqual(result, "")
        self.assertIn("No microphone found.", output.getvalue())

    def test_normal_listening_path_unchanged(self):
        self.recognizer.recognize_google.return_value = "Hello"
        self.sr.Microphone.return_value.__enter__.return_value = MagicMock()
        output = io.StringIO()
        with redirect_stdout(output):
            result = self.speech.recognize_speech()
        self.assertEqual(result, "hello")
        self.recognizer.adjust_for_ambient_noise.assert_called_once()
        self.recognizer.listen.assert_called_once()


if __name__ == "__main__":
    unittest.main()

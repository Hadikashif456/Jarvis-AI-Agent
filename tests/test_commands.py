import importlib
import os
import sys
import unittest
from unittest.mock import MagicMock, patch


class CommandTests(unittest.TestCase):
    def setUp(self):
        self.speak = MagicMock()
        speech = MagicMock()
        speech.speak = self.speak
        self.wikipedia = MagicMock()
        self.ddgs = MagicMock()
        dependencies = {
            "speech": speech,
            "wikipedia": self.wikipedia,
            "wolframalpha": MagicMock(),
            "ddgs": self.ddgs,
        }
        self.modules = patch.dict(sys.modules, dependencies)
        self.modules.start()
        self.addCleanup(self.modules.stop)
        self.env = patch.dict(os.environ, {"WOLFRAM_APP_ID": ""})
        self.env.start()
        self.addCleanup(self.env.stop)
        sys.modules.pop("commands", None)
        sys.modules.pop("main", None)
        self.commands = importlib.import_module("commands")
        self.main = importlib.import_module("main")

    def test_exit_and_quit_return_stop_signal(self):
        for command in ("exit", "quit"):
            with self.subTest(command=command):
                self.speak.reset_mock()
                self.assertIs(self.commands.process_command(command), False)
                self.speak.assert_called_once_with("Goodbye Haadi!")

    def test_google_command_continues(self):
        with patch.object(self.commands.webbrowser, "open") as browser:
            self.assertIs(self.commands.process_command("open google"), True)
            browser.assert_called_once_with("https://www.google.com")
        self.speak.assert_called_once_with("Opening Google")

    def test_introduction_continues(self):
        self.assertIs(self.commands.process_command("who are you"), True)
        self.speak.assert_called_once_with("I am Jarvis, your voice assistant.")

    def test_answer_continues(self):
        with patch.object(self.commands, "ask_local_ai", return_value="answer") as answer:
            self.assertIs(self.commands.process_command("question"), True)
            answer.assert_called_once_with("question")
        self.speak.assert_called_once_with("answer")

    def test_question_falls_back_to_duckduckgo(self):
        self.wikipedia.search.return_value = []
        search = self.ddgs.DDGS.return_value.text
        search.return_value = [{"title": "Python", "body": "A programming language."}]

        self.assertIs(self.commands.process_command("what is python"), True)

        search.assert_called_once_with(
            "what is python", max_results=1, backend="duckduckgo"
        )
        self.speak.assert_called_once_with("A programming language.")

    def test_question_without_search_results_says_sorry(self):
        self.wikipedia.search.return_value = []
        self.ddgs.DDGS.return_value.text.side_effect = Exception("No results found.")

        self.assertIs(self.commands.process_command("what is python"), True)

        self.speak.assert_called_once_with("Sorry, I couldn't find an answer.")

    def test_main_returns_after_quit_without_another_listen(self):
        with patch.object(
            self.main, "recognize_speech", side_effect=["", "who are you", "quit"]
        ) as listen:
            self.main.main()
        self.assertEqual(listen.call_count, 3)
        self.assertEqual(self.speak.call_count, 3)
        self.speak.assert_called_with("Goodbye Haadi!")


if __name__ == "__main__":
    unittest.main()

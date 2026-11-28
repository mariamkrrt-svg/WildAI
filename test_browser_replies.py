import unittest
from browse import fallback_reply

class BrowserReplyTests(unittest.TestCase):
    def test_observed_question_and_footer_is_not_a_reply(self):
        prompt = "How can I use version control to keep track of changes to a document?"
        self.assertEqual(fallback_reply(prompt + "\n\nChatGPT is AI and can make mistakes.", prompt), "")

    def test_real_answer_after_question_is_kept(self):
        prompt = "How can I organize my technical notes?"
        answer = "Use a clear folder structure, descriptive titles and a consistent revision process. Keep one source of truth and archive obsolete versions."
        self.assertEqual(fallback_reply(prompt + "\n\n" + answer + "\n\nChatGPT is AI and can make mistakes.", prompt), answer)

    def test_unrelated_landing_page_is_not_a_reply(self):
        self.assertEqual(fallback_reply("Welcome. " * 50, "My submitted question"), "")

if __name__ == "__main__":
    unittest.main()

from chatbot.openai_service import generate_response


class FakeResponses:
    def create(self, **kwargs):
        return type(
            "FakeResponse",
            (),
            {"output_text": "Elementary, my dear Watson."}
        )()


class FakeClient:
    def __init__(self):
        self.responses = FakeResponses()


def test_generate_response_returns_ai_text():
    client = FakeClient()

    result = generate_response(
        client=client,
        system_prompt="You are Sherlock Holmes.",
        conversation_history=[
            {"role": "user", "content": "Who are you?"}
        ],
    )

    assert result == "Elementary, my dear Watson."
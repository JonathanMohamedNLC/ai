import requests

class Pipeline:
    class Valves:
        N8N_WEBHOOK_URL: str = "https://n8n.nlc.health/webhook/f120b723-0431-487f-acd5-ad52c60c2994"

    def __init__(self):
        self.name = "Matchmaker"
        self.valves = self.Valves()

    def pipe(self, user_message: str, model_id: str, messages: list, body: dict) -> str:
        try:
            last_user_message = messages[-1]["content"] if messages else ""
            session_id = body.get("chat_id", "default_session")

            payload = {
                "chatInput": last_user_message,
                "sessionId": session_id
            }

            headers = {"Content-Type": "application/json"}
            response = requests.post(
                self.valves.N8N_WEBHOOK_URL,
                json=payload,
                headers=headers
            )
            response.raise_for_status()

            try:
                n8n_response = response.json().get("response", response.text)
            except ValueError:
                n8n_response = response.text

            return n8n_response

        except Exception as e:
            return f"Error communicating with n8n workflow: {e}"
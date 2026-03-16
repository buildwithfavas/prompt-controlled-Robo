import json
import os
import requests
from dotenv import load_dotenv

# Optional: Groq client
try:
    from groq import Groq
except ImportError:
    Groq = None

load_dotenv()

class LLMInterpreter:
    def __init__(self):
        self.provider = os.getenv("LLM_PROVIDER", "groq").lower()
        self.groq_key = os.getenv("GROQ_API_KEY")
        self.openrouter_key = os.getenv("OPENROUTER_API_KEY")
        
        if self.provider == "groq" and Groq:
            self.client = Groq(api_key=self.groq_key)
        else:
            self.client = None

    def parse_command(self, prompt):
        """
        Convert natural language prompt to structured JSON command.
        """
        system_prompt = """
        You are a robot command parser.
        Convert user instructions into structured JSON commands.
        Available targets: "red_box", "blue_box", "green_box", "stop".
        Available actions: "navigate", "stop".
        
        Example Input: "Go to the red box"
        Example Output: {"action": "navigate", "target": "red_box"}
        
        Return JSON ONLY as a valid raw JSON string. Do not include markdown formatting.
        """
        
        try:
            if self.provider == "groq" and self.client:
                return self._call_groq(system_prompt, prompt)
            elif self.provider == "openrouter" and self.openrouter_key:
                return self._call_openrouter(system_prompt, prompt)
            else:
                print(f"Warning: Provider {self.provider} not fully configured. Using mock.")
                return self._mock_response(prompt)
                
        except Exception as e:
            print(f"Error calling LLM: {e}")
            return self._mock_response(prompt)

    def _call_groq(self, system_prompt, user_prompt):
        response = self.client.chat.completions.create(
            model="llama3-70b-8192",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ],
            response_format={"type": "json_object"}
        )
        return json.loads(response.choices[0].message.content)

    def _call_openrouter(self, system_prompt, user_prompt):
        url = "https://openrouter.ai/api/v1/chat/completions"
        headers = {
            "Authorization": f"Bearer {self.openrouter_key}",
            "Content-Type": "application/json"
        }
        data = {
            "model": "openai/gpt-3.5-turbo",
            "messages": [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ]
        }
        response = requests.post(url, headers=headers, json=data)
        response.raise_for_status()
        content = response.json()['choices'][0]['message']['content']
        return json.loads(content)

    def _mock_response(self, prompt):
        prompt = prompt.lower()
        if "red" in prompt:
            return {"action": "navigate", "target": "red_box"}
        elif "blue" in prompt:
            return {"action": "navigate", "target": "blue_box"}
        elif "green" in prompt:
            return {"action": "navigate", "target": "green_box"}
        else:
            return {"action": "stop", "target": None}

if __name__ == "__main__":
    interpreter = LLMInterpreter()
    print(interpreter.parse_command("Please move to the red box"))

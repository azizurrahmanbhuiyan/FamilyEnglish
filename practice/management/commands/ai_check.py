"""Check that the AI key works: python manage.py ai_check

Sends one tiny test message and prints a clear result, so you know whether Talk, the tutor and the
smart test are using AI or the built-in answers.
"""

import json
import urllib.error
import urllib.request

from django.conf import settings
from django.core.management.base import BaseCommand

from practice.ai import API_URL


class Command(BaseCommand):
    help = "Test the AI key (FE_AI_API_KEY) with one short message."

    def handle(self, *args, **opts):
        key = settings.AI_API_KEY
        if not key:
            self.stdout.write(self.style.ERROR(
                "AI is OFF: FE_AI_API_KEY is empty in .env.\n"
                "Talk uses its built-in listening replies until you add a key, then restart the app."))
            return
        self.stdout.write(f"Key found (ends …{key[-4:]}). Model: {settings.AI_MODEL}. Testing…")
        body = json.dumps({"model": settings.AI_MODEL, "max_tokens": 30,
                           "messages": [{"role": "user", "content": "Say hello to an English learner in five words."}]}).encode()
        req = urllib.request.Request(API_URL, data=body, method="POST", headers={
            "content-type": "application/json", "x-api-key": key, "anthropic-version": "2023-06-01"})
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                data = json.loads(r.read().decode())
            text = "".join(b.get("text", "") for b in data.get("content", []) if b.get("type") == "text")
            self.stdout.write(self.style.SUCCESS(f"AI is ON and working. Reply: {text.strip()}"))
        except urllib.error.HTTPError as e:
            detail = e.read().decode(errors="replace")[:300]
            hint = {401: "The key is wrong or was deleted — create a new one and paste it again.",
                    400: "Often: no credit on the account, or the model name is wrong (FE_AI_MODEL).",
                    403: "The key is not allowed to use this model.",
                    404: "The model name is wrong — check FE_AI_MODEL.",
                    429: "Too many requests or the spending limit was reached.",
                    529: "The AI service is busy — try again in a minute."}.get(e.code, "")
            self.stdout.write(self.style.ERROR(f"AI call failed: HTTP {e.code}. {hint}\n{detail}"))
        except (urllib.error.URLError, TimeoutError) as e:
            self.stdout.write(self.style.ERROR(
                f"Could not reach the AI service ({e}). Your hosting may block outgoing connections to api.anthropic.com."))

# ollama_interface.py
import requests
import json

def query_ollama(prompt, model="llama3"):
    """Send a prompt to Ollama and return the response."""
    try:
        response = requests.post(
            "http://localhost:11434/api/generate",
            json={
                "model": model,
                "prompt": prompt,
                "stream": False
            },
            timeout=30
        )
        if response.status_code == 200:
            return response.json().get("response", "").strip()
        else:
            return f"[Ollama error: {response.status_code}]"
    except Exception as e:
        return f"[Ollama not running: {e}]"

def explain_schedule(assigned, pending, servers):
    """Use Ollama to explain the schedule in natural language."""
    assigned_names = [a.name for a in assigned]
    pending_names = [p.name for p in pending]
    
    prompt = f"""
    You are an AI operations engineer. Explain this resource scheduling result clearly:

    Assigned blocks: {assigned_names}
    Pending blocks: {pending_names}
    Servers: {[s['name'] for s in servers]}

    Keep it concise, professional, and actionable.
    """
    
    return query_ollama(prompt)
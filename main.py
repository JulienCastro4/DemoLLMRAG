import json
import os
import urllib.error
import urllib.request

KNOWLEDGE_BASE = [
	{
		"title": "LNH - Format des séries",
		"text": "Les séries éliminatoires de la LNH se jouent au meilleur de 7 matchs.",
		"keywords": ["séries", "playoffs", "format", "meilleur de 7"],
	},
	{
		"title": "LNH - Trophée Stanley",
		"text": "Le trophée remis au champion de la LNH est la Coupe Stanley.",
		"keywords": ["trophée", "coupe", "stanley", "champion"],
	},
	{
		"title": "LNH - Conférences",
		"text": "La LNH est divisée en deux conférences: Est et Ouest.",
		"keywords": ["conférence", "est", "ouest", "division"],
	},
	{
		"title": "LNH - Périodes de jeu",
		"text": "Un match de la LNH se joue en trois périodes de 20 minutes.",
		"keywords": ["périodes", "durée", "match", "temps"],
	},
	{
		"title": "LNH - Points au classement",
		"text": "Une victoire vaut 2 points; une défaite en prolongation ou tirs de barrage vaut 1 point.",
		"keywords": ["points", "classement", "victoire", "prolongation"],
	},
	{
		"title": "LNH - Équipes canadiennes (exemples)",
		"text": "Exemples d'équipes canadiennes: Canadiens de Montréal, Maple Leafs de Toronto, Oilers d'Edmonton.",
		"keywords": ["canadiennes", "équipes", "montréal", "toronto", "edmonton"],
	},
	{
		"title": "LNH - Équipes américaines (exemples)",
		"text": "Exemples d'équipes américaines: Bruins de Boston, Rangers de New York, Blackhawks de Chicago.",
		"keywords": ["américaines", "équipes", "boston", "new york", "chicago"],
	},
]


def tokenize(text: str) -> set[str]:
	return {token.strip(".,!?;:()[]{}\"'").lower() for token in text.split() if token}


def score_item(query_tokens: set[str], item: dict[str, object]) -> int:
	keywords = set(map(str.lower, item.get("keywords", [])))
	text_tokens = tokenize(str(item.get("text", "")))
	title_tokens = tokenize(str(item.get("title", "")))
	return len(query_tokens & keywords) * 3 + len(query_tokens & title_tokens) * 2 + len(
		query_tokens & text_tokens
	)


def retrieve_context(user_input: str) -> str:
	query_tokens = tokenize(user_input)
	scored = []
	for item in KNOWLEDGE_BASE:
		score = score_item(query_tokens, item)
		if score > 0:
			scored.append((score, item))
	if not scored:
		return ""
	scored.sort(key=lambda x: x[0], reverse=True)
	top_items = [item for _, item in scored[:4]]
	lines = [f"- {item['title']}: {item['text']}" for item in top_items]
	return "Données de base (LNH):\n" + "\n".join(lines)


def call_chat(messages: list[dict[str, str]]) -> str:
	api_base = os.getenv("LLM_API_BASE", "http://localhost:1234/v1")
	api_key = os.getenv("LLM_API_KEY", "local")
	model = os.getenv("LLM_MODEL", "local-model")

	if not api_key:
		raise RuntimeError(
			"LLM_API_KEY manquant. Définis la clé d'API avant d'exécuter la démo."
		)

	url = api_base.rstrip("/") + "/chat/completions"
	payload = {
		"model": model,
		"messages": messages,
		"temperature": 0.2,
	}

	data = json.dumps(payload).encode("utf-8")
	request = urllib.request.Request(url, data=data, method="POST")
	request.add_header("Content-Type", "application/json")
	request.add_header("Authorization", f"Bearer {api_key}")

	try:
		with urllib.request.urlopen(request, timeout=60) as response:
			body = response.read().decode("utf-8")
	except urllib.error.HTTPError as exc:
		detail = exc.read().decode("utf-8")
		raise RuntimeError(f"Erreur API {exc.code}: {detail}") from exc

	result = json.loads(body)
	return result["choices"][0]["message"]["content"].strip()


def build_messages(user_input: str, history: list[dict[str, str]]) -> list[dict[str, str]]:
	context = retrieve_context(user_input)
	system_prompt = (
		"Tu es un assistant utile. Réponds en français. Utilise uniquement les données de base si elles sont pertinentes. "
		"Si l'info n'est pas dans les données, dis-le clairement."
	)
	if context:
		system_prompt += f"\n\n{context}"
	messages = [{"role": "system", "content": system_prompt}]
	messages.extend(history)
	messages.append({"role": "user", "content": user_input})
	return messages


def main() -> None:
	history: list[dict[str, str]] = []
	print("Démo LLM (tape 'exit' pour quitter)")

	while True:
		user_input = input("Vous: ").strip()
		if not user_input:
			continue
		if user_input.lower() in {"exit", "quit"}:
			break

		messages = build_messages(user_input, history)
		reply = call_chat(messages)
		print(f"Assistant: {reply}\n")

		history.append({"role": "user", "content": user_input})
		history.append({"role": "assistant", "content": reply})


if __name__ == "__main__":
	main()

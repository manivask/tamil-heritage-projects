"""
Module 2 Question Bank: Building with the Claude API (24 Verified Questions).
Grounded directly in all 4 .docx files in `Claude_learning/Building with the Claude API/`:
- Accessing the API.docx
- Getting an API key.docx
- Making a request.docx
- Multi-Turn conversations.docx
"""

from typing import List, Dict, Any


def get_claude_api_questions() -> List[Dict[str, Any]]:
    """Return 24 verified Module 2 questions with verbatim citations."""
    return [
        # --- TOPIC: API Architecture & Lifecycle (8 Qs - Accessing the API.docx) ---
        {
            "id": "API-ARCH-01",
            "module": "Building with the Claude API",
            "topic": "API Architecture & Lifecycle",
            "source_file": "Accessing the API.docx",
            "lesson_ref": "Accessing the API: Five-Step Request Flow",
            "difficulty": "Foundational",
            "is_exam_question": False,
            "question": "What are the five distinct phases in the complete request lifecycle when a user interacts with a Claude-powered application?",
            "options": [
                "Compile prompt, encrypt payload, query SQL, render HTML, clear cache",
                "Request to server, request to Anthropic API, model processing, response to server, and response to client",
                "Client directly calls Anthropic API, tokenization, billing check, browser refresh, local storage write",
                "Key creation, fine-tuning, embedding export, UI rendering, webhook retry"
            ],
            "correct_index": 1,
            "explanation": "Every Claude application interaction follows a five-step proxy pattern: client sends request to your server, your server calls the Anthropic API, Claude processes the request, Anthropic returns a response to your server, and your server forwards it to the client.",
            "citation": "Every interaction with Claude follows a predictable pattern with five distinct phases: request to server, request to Anthropic API, model processing, response to server, and response to client."
        },
        {
            "id": "API-ARCH-02",
            "module": "Building with the Claude API",
            "topic": "API Architecture & Lifecycle",
            "source_file": "Accessing the API.docx",
            "lesson_ref": "Accessing the API: Why You Need a Server",
            "difficulty": "Foundational",
            "is_exam_question": True,
            "scenario": "A junior developer suggests calling the Anthropic API directly from the React frontend using `fetch()` to avoid building a backend proxy.",
            "question": "Why must you NEVER make requests to the Anthropic API directly from client-side web or mobile code?",
            "options": [
                "Because browsers cannot parse JSON responses from REST APIs",
                "Because API requests require a secret API key; exposing it in client code creates a serious security vulnerability allowing anyone to extract it and make unauthorized requests",
                "Because the Anthropic API only accepts XML payloads from backend servers",
                "Because client-side code cannot send HTTP POST headers"
            ],
            "correct_index": 1,
            "explanation": "Client-side bundles and network traffic are visible to end users. Routing calls through your own backend server keeps the secret API key secure and prevents unauthorized usage.",
            "citation": "You should never make requests to the Anthropic API directly from client-side code. Here's why: API requests require a secret API key for authentication Exposing this key in client code creates a serious security vulnerability Anyone could extract the key and make unauthorized requests"
        },
        {
            "id": "API-ARCH-03",
            "module": "Building with the Claude API",
            "topic": "API Architecture & Lifecycle",
            "source_file": "Accessing the API.docx",
            "lesson_ref": "Accessing the API: Making API Requests",
            "difficulty": "Foundational",
            "is_exam_question": False,
            "question": "Which four essential fields must be included in every request your server sends to the Anthropic API?",
            "options": [
                "Username, Password, Database URL, and Temperature",
                "API Key, Model, Messages, and Max Tokens",
                "Session Cookie, Client IP, Browser User-Agent, and Timeout",
                "Prompt Template, Embedding Vector, Stop Reason, and Usage"
            ],
            "correct_index": 1,
            "explanation": "Every Anthropic Messages API request requires authentication via API Key, the target Model name, the Messages list, and Max Tokens to cap generation length.",
            "citation": "Every request must include these essential fields: API Key - Identifies your request to Anthropic Model - Name of the model to use (like \"claude-3-sonnet\") Messages - List containing the user's input text Max Tokens - Limit for how many tokens Claude can generate"
        },
        {
            "id": "API-ARCH-04",
            "module": "Building with the Claude API",
            "topic": "API Architecture & Lifecycle",
            "source_file": "Accessing the API.docx",
            "lesson_ref": "Accessing the API: Official SDKs",
            "difficulty": "Foundational",
            "is_exam_question": False,
            "question": "Which official language SDKs does Anthropic provide alongside plain HTTP requests?",
            "options": [
                "Only C and Assembly",
                "Python, TypeScript, JavaScript, Go, and Ruby",
                "Only Python and PHP",
                "Swift, Kotlin, and Dart exclusively"
            ],
            "correct_index": 1,
            "explanation": "Your backend server can communicate with Anthropic over plain HTTP or use official SDKs available for Python, TypeScript, JavaScript, Go, and Ruby.",
            "citation": "When your server contacts the Anthropic API, you can use either an official SDK or make plain HTTP requests. Anthropic provides SDKs for Python, TypeScript, JavaScript, Go, and Ruby."
        },
        {
            "id": "API-ARCH-05",
            "module": "Building with the Claude API",
            "topic": "API Architecture & Lifecycle",
            "source_file": "Accessing the API.docx",
            "lesson_ref": "Accessing the API: Inside Claude's Processing",
            "difficulty": "Intermediate",
            "is_exam_question": False,
            "question": "In what exact order does Claude process an incoming request internally?",
            "options": [
                "Generation, Contextualization, Embedding, Tokenization",
                "Tokenization, Embedding, Contextualization, and Generation",
                "Embedding, Stop Reason check, Tokenization, HTTP Response",
                "Contextualization, Tokenization, Usage Counting, Generation"
            ],
            "correct_index": 1,
            "explanation": "Claude first splits input into tokens (tokenization), maps tokens to numerical meaning vectors (embedding), refines embeddings using surrounding words (contextualization), and computes next-token probabilities (generation).",
            "citation": "Once Anthropic receives your request, Claude processes it through four main stages: tokenization, embedding, contextualization, and generation."
        },
        {
            "id": "API-ARCH-06",
            "module": "Building with the Claude API",
            "topic": "API Architecture & Lifecycle",
            "source_file": "Accessing the API.docx",
            "lesson_ref": "Accessing the API: Embedding & Contextualization",
            "difficulty": "Intermediate",
            "is_exam_question": False,
            "question": "Why is the 'Contextualization' stage critical when a prompt contains ambiguous words such as 'quantum'?",
            "options": [
                "It deletes ambiguous words before generation starts",
                "It refines each token's embedding based on surrounding words to highlight the most likely meaning in context",
                "It converts the word into a clickable hyperlink",
                "It forces Claude to always pick the highest-probability dictionary definition regardless of sentence meaning"
            ],
            "correct_index": 1,
            "explanation": "Initial embeddings represent all possible meanings of a token; contextualization adjusts those numerical representations using neighboring tokens so the right sense is emphasized.",
            "citation": "Claude refines each embedding based on surrounding words to determine the most likely meaning in context. This process adjusts the numerical representations to highlight the appropriate definition."
        },
        {
            "id": "API-ARCH-07",
            "module": "Building with the Claude API",
            "topic": "API Architecture & Lifecycle",
            "source_file": "Accessing the API.docx",
            "lesson_ref": "Accessing the API: When Claude Stops Generating",
            "difficulty": "Intermediate",
            "is_exam_question": True,
            "question": "After generating each token, which three stop conditions does Claude check to decide whether to stop generating?",
            "options": [
                "Client browser closed, RAM full, or JSON syntax valid",
                "Max tokens reached, natural ending (end-of-sequence token), or predefined stop sequence encountered",
                "API key expired, temperature reached zero, or user logged out",
                "10 sentences written, spellcheck complete, or server timeout"
            ],
            "correct_index": 1,
            "explanation": "Token generation halts when Claude reaches the `max_tokens` limit, emits a natural end-of-sequence token, or generates a configured stop sequence.",
            "citation": "After each token, Claude checks several conditions to decide whether to continue: Max tokens reached - Has it hit the limit you specified? Natural ending - Did it generate an end-of-sequence token? Stop sequence - Did it encounter a predefined stop phrase?"
        },
        {
            "id": "API-ARCH-08",
            "module": "Building with the Claude API",
            "topic": "API Architecture & Lifecycle",
            "source_file": "Accessing the API.docx",
            "lesson_ref": "Accessing the API: The API Response",
            "difficulty": "Intermediate",
            "is_exam_question": False,
            "question": "Which three core pieces of structured information does the Anthropic API response include when generation finishes?",
            "options": [
                "Source URLs, GPU Temperature, and Billing Invoice",
                "Message (generated text), Usage (input and output token counts), and Stop Reason (why generation ended)",
                "Client IP, Prompt History, and Model Weights",
                "System Prompt, API Key Hash, and Retry Delay"
            ],
            "correct_index": 1,
            "explanation": "Inspecting `Usage` helps track token budgets and costs, while checking `Stop Reason` lets your application detect truncation (`max_tokens`) vs natural completion.",
            "citation": "When generation completes, the API sends back a structured response containing: Message - The generated text Usage - Count of input and output tokens Stop Reason - Why generation ended"
        },

        # --- TOPIC: API Authentication & Key Management (4 Qs - Getting an API key.docx & Making a request.docx) ---
        {
            "id": "API-AUTH-09",
            "module": "Building with the Claude API",
            "topic": "API Authentication & Key Management",
            "source_file": "Getting an API key.docx",
            "lesson_ref": "Getting an API key: Console Steps",
            "difficulty": "Foundational",
            "is_exam_question": False,
            "question": "Where do developers navigate to generate a secret Anthropic API key, and what key settings are configured during creation?",
            "options": [
                "claude.ai/chat -> Profile -> Export Key",
                "https://console.anthropic.com/ -> 'Get API Keys' -> 'Create Key' -> select a workspace (e.g., 'Default') and enter a descriptive key name",
                "github.com/settings -> SSH Keys -> New Claude Token",
                "pip install anthropic --create-key in the terminal"
            ],
            "correct_index": 1,
            "explanation": "Keys are provisioned in the Anthropic API Console (`https://console.anthropic.com/`) by clicking 'Get API Keys', then 'Create Key', and assigning a workspace and identifying name.",
            "citation": "In your browser, navigate to https://console.anthropic.com/ and log in to your Anthropic account... Click the 'Get API Keys' button... Click the 'Create Key' button... Create the key in workspace 'Default' and enter a name for your key."
        },
        {
            "id": "API-AUTH-10",
            "module": "Building with the Claude API",
            "topic": "API Authentication & Key Management",
            "source_file": "Getting an API key.docx",
            "lesson_ref": "Getting an API key: Step Five",
            "difficulty": "Foundational",
            "is_exam_question": True,
            "scenario": "You generated a new API key in the Anthropic Console, accidentally closed the pop-up dialog before copying it, and now cannot view the full key string.",
            "question": "What should you do if you accidentally close the API key pop-up window before copying your new key?",
            "options": [
                "Re-open the pop-up from browser history to view the secret again",
                "Delete the old key and generate a new one, because the key is only displayed once",
                "Email Anthropic support to have the plain-text key emailed back",
                "Use the key's workspace name as the secret password instead"
            ],
            "correct_index": 1,
            "explanation": "For security, Anthropic displays the full secret key only once at creation time. If lost before copying, revoke/delete that key and create a fresh one.",
            "citation": "This key will only be displayed once, so make sure you copy it! If you accidentally close the window, delete the old key and generate it again."
        },
        {
            "id": "API-AUTH-11",
            "module": "Building with the Claude API",
            "topic": "API Authentication & Key Management",
            "source_file": "Making a request.docx",
            "lesson_ref": "Making a request: Environment Setup",
            "difficulty": "Foundational",
            "is_exam_question": False,
            "question": "Which two Python packages are installed first in the course guide to connect to Claude and load local secrets cleanly?",
            "options": [
                "requests and beautifulsoup4",
                "anthropic and python-dotenv",
                "tensorflow and flask",
                "openai and pydantic"
            ],
            "correct_index": 1,
            "explanation": "Installing `anthropic` provides the official Python SDK, and `python-dotenv` loads `ANTHROPIC_API_KEY` from a local `.env` file into environment variables.",
            "citation": "First, install the necessary dependencies in your Jupyter notebook: %pip install anthropic python-dotenv Next, create a .env file in the same directory as your notebook to store your API key securely: ANTHROPIC_API_KEY=\"your-api-key-here\""
        },
        {
            "id": "API-AUTH-12",
            "module": "Building with the Claude API",
            "topic": "API Authentication & Key Management",
            "source_file": "Making a request.docx",
            "lesson_ref": "Making a request: Secret Hygiene",
            "difficulty": "Intermediate",
            "is_exam_question": True,
            "question": "Why should you store `ANTHROPIC_API_KEY` in a `.env` file AND add `.env` to `.gitignore`?",
            "options": [
                "To make Python execute 10x faster",
                "To keep your API key out of source code and prevent accidentally committing secrets to version control",
                "Because the Anthropic SDK refuses to run unless a `.gitignore` file exists",
                "To automatically share your API key with every GitHub contributor"
            ],
            "correct_index": 1,
            "explanation": "Keeping keys in `.env` and ignoring `.env` in `.gitignore` prevents credential leaks in git repositories while letting `load_dotenv()` supply the key at runtime.",
            "citation": "This approach keeps your API key out of your code and prevents accidentally committing it to version control. Always add .env to your .gitignore file."
        },

        # --- TOPIC: Making API Requests & Parameters (6 Qs - Making a request.docx) ---
        {
            "id": "API-REQ-13",
            "module": "Building with the Claude API",
            "topic": "Making API Requests & Parameters",
            "source_file": "Making a request.docx",
            "lesson_ref": "Making a request: The Create Function",
            "difficulty": "Foundational",
            "is_exam_question": False,
            "question": "What are the three key parameters required by `client.messages.create()` in the Anthropic Python SDK?",
            "options": [
                "api_key, prompt, temperature",
                "model, max_tokens, and messages",
                "endpoint, headers, and stop_reason",
                "system_id, stream, and top_k"
            ],
            "correct_index": 1,
            "explanation": "`client.messages.create()` requires `model` (model identifier), `max_tokens` (upper bound on output tokens), and `messages` (conversation turns).",
            "citation": "The core of making API requests is the client.messages.create() function. This function requires three key parameters: model - The name of the Claude model you want to use max_tokens - A safety limit on response length (not a target) messages - The conversation history you're sending to Claude"
        },
        {
            "id": "API-REQ-14",
            "module": "Building with the Claude API",
            "topic": "Making API Requests & Parameters",
            "source_file": "Making a request.docx",
            "lesson_ref": "Making a request: Understanding max_tokens",
            "difficulty": "Intermediate",
            "is_exam_question": True,
            "scenario": "A developer sets `max_tokens=1000` on a prompt asking 'What is quantum computing? Answer in one sentence' and worries Claude will pad its answer to reach 1,000 tokens.",
            "question": "How does the `max_tokens` parameter actually affect Claude's response length?",
            "options": [
                "Claude forces its answer to expand until it reaches 1000 tokens",
                "`max_tokens` acts strictly as a safety limit (upper bound), not a target; Claude writes what is appropriate and only stops if it hits 1000 tokens",
                "`max_tokens` sets the minimum length of the response",
                "`max_tokens` limits the size of the user's input prompt only"
            ],
            "correct_index": 1,
            "explanation": "Claude does not try to fill `max_tokens`. It stops naturally after finishing its concise answer, and `max_tokens` only truncates generation if the ceiling is reached.",
            "citation": "The max_tokens parameter acts as a safety mechanism. If you set it to 1000, Claude will stop generating after 1000 tokens even if it has more to say. Claude doesn't try to reach this limit - it just writes what it thinks is appropriate and stops if it hits the maximum."
        },
        {
            "id": "API-REQ-15",
            "module": "Building with the Claude API",
            "topic": "Making API Requests & Parameters",
            "source_file": "Making a request.docx",
            "lesson_ref": "Making a request: Understanding Messages",
            "difficulty": "Foundational",
            "is_exam_question": False,
            "question": "In the `messages` list passed to `client.messages.create()`, how is each individual message structured?",
            "options": [
                "As a plain string separated by semicolons",
                "As a dictionary with a `role` (either `'user'` or `'assistant'`) and `content` (the message text)",
                "As a tuple of `(timestamp, model_name)`",
                "As an XML document with `<sender>` tags only"
            ],
            "correct_index": 1,
            "explanation": "Each item in `messages` is a dictionary containing `role` (`'user'` for human input or `'assistant'` for Claude's replies) and `content`.",
            "citation": "There are two types of messages: User messages - Content you want to send to Claude (written by humans) Assistant messages - Responses that Claude has generated Each message is a dictionary with a role (either \"user\" or \"assistant\") and content (the actual text)."
        },
        {
            "id": "API-REQ-16",
            "module": "Building with the Claude API",
            "topic": "Making API Requests & Parameters",
            "source_file": "Making a request.docx",
            "lesson_ref": "Making a request: Extracting the Response",
            "difficulty": "Foundational",
            "is_exam_question": False,
            "question": "In the Anthropic Python SDK, how do you extract the plain generated text from the `message` response object returned by `client.messages.create()`?",
            "options": [
                "message.text",
                "message.content[0].text",
                "message['choices'][0]['text']",
                "message.response.body"
            ],
            "correct_index": 1,
            "explanation": "`client.messages.create()` returns a response object containing metadata and a list of content blocks; the generated text string is accessed via `message.content[0].text`.",
            "citation": "The response object contains a lot of information, but you usually just want the generated text. Access it using: message.content[0].text"
        },
        {
            "id": "API-REQ-17",
            "module": "Building with the Claude API",
            "topic": "Making API Requests & Parameters",
            "source_file": "Making a request.docx",
            "lesson_ref": "Making a request: Client Initialization",
            "difficulty": "Intermediate",
            "is_exam_question": False,
            "question": "Why does `client = Anthropic()` work without passing an explicit `api_key` argument in the course setup?",
            "options": [
                "Because the Anthropic API requires no authentication in Python",
                "Because `load_dotenv()` loads `ANTHROPIC_API_KEY` from `.env` into the process environment, where the `Anthropic()` client reads it automatically",
                "Because Python guesses your key from your operating system username",
                "Because Jupyter notebooks automatically disable authentication"
            ],
            "correct_index": 1,
            "explanation": "Calling `load_dotenv()` populates `ANTHROPIC_API_KEY` in the environment, and the `Anthropic()` SDK client automatically picks up that environment variable.",
            "citation": "Load the environment variables and create your API client: from dotenv import load_dotenv load_dotenv() from anthropic import Anthropic client = Anthropic()"
        },
        {
            "id": "API-REQ-18",
            "module": "Building with the Claude API",
            "topic": "Making API Requests & Parameters",
            "source_file": "Accessing the API.docx",
            "lesson_ref": "Accessing the API & Making a request: Debugging Truncation",
            "difficulty": "Intermediate",
            "is_exam_question": True,
            "scenario": "Your production document summarizer occasionally cuts off mid-sentence on long legal contracts, even though no network error was raised.",
            "question": "Which field in the API response should your server inspect to verify whether truncation occurred due to your token cap?",
            "options": [
                "Verify `Stop Reason` in the API response to see if Claude stopped because `Max tokens reached` rather than a `Natural ending`",
                "Check if `message.content[0].text` contains the word 'end'",
                "Check whether `load_dotenv()` returned `False`",
                "Inspect the client browser's CSS stylesheet"
            ],
            "correct_index": 0,
            "explanation": "Understanding `Stop Reason` lets your application distinguish a natural completion from hitting `max_tokens` (or a stop sequence) so you can raise `max_tokens` or continue generation.",
            "citation": "Understanding this flow helps you: Design secure architectures that protect your API keys Set appropriate token limits for your use case Handle different stop reasons in your application logic"
        },

        # --- TOPIC: Multi-Turn State & Conversations (6 Qs - Multi-Turn conversations.docx) ---
        {
            "id": "API-MULTI-19",
            "module": "Building with the Claude API",
            "topic": "Multi-Turn State & Conversations",
            "source_file": "Multi-Turn conversations.docx",
            "lesson_ref": "Multi-Turn conversations: Stateless API",
            "difficulty": "Foundational",
            "is_exam_question": True,
            "question": "How does the Anthropic Messages API handle conversation memory across separate API requests?",
            "options": [
                "Anthropic automatically stores every user's chat history on its servers and recalls it by IP address",
                "Claude does not store any conversation history; each request is completely independent and stateless",
                "The Python SDK caches prior answers on disk for 30 days automatically",
                "Only the first two turns are remembered automatically"
            ],
            "correct_index": 1,
            "explanation": "The Anthropic API is stateless. Every call to `client.messages.create()` starts fresh unless your application sends the accumulated conversation history in `messages`.",
            "citation": "Claude doesn't store any of your conversation history. Each request you make is completely independent, with no memory of previous exchanges."
        },
        {
            "id": "API-MULTI-20",
            "module": "Building with the Claude API",
            "topic": "Multi-Turn State & Conversations",
            "source_file": "Multi-Turn conversations.docx",
            "lesson_ref": "Multi-Turn conversations: Problem with Stateless Calls",
            "difficulty": "Foundational",
            "is_exam_question": False,
            "scenario": "You send 'What is quantum computing?' in a first API call and receive an answer. Then you make a second API call passing `messages=[{'role': 'user', 'content': 'Write another sentence'}]`, omitting the prior turn.",
            "question": "What will Claude do on the second request?",
            "options": [
                "Automatically expand on quantum computing from your first request",
                "Have no idea what you are referring to and write a sentence about something random because it has no memory of the earlier discussion",
                "Throw a 404 Conversation Not Found HTTP error",
                "Return the exact same quantum computing sentence verbatim"
            ],
            "correct_index": 1,
            "explanation": "Without the prior user and assistant turns in `messages`, Claude has zero context about quantum computing.",
            "citation": "Let's say you ask Claude \"What is quantum computing?\" and get a good response. Then you follow up with \"Write another sentence\" - Claude has no idea what you're referring to. It will write a sentence about something completely random because it has no memory of the quantum computing discussion."
        },
        {
            "id": "API-MULTI-21",
            "module": "Building with the Claude API",
            "topic": "Multi-Turn State & Conversations",
            "source_file": "Multi-Turn conversations.docx",
            "lesson_ref": "Multi-Turn conversations: How Multi-Turn Works",
            "difficulty": "Intermediate",
            "is_exam_question": False,
            "question": "What two things must your application code do to maintain context in a multi-turn conversation with Claude?",
            "options": [
                "Enable cookies and set `max_tokens=100`",
                "Manually maintain a list of all messages in your code and send the complete message history with every request",
                "Create a new API key per turn and restart the server",
                "Use only `'user'` roles and omit Claude's previous answers"
            ],
            "correct_index": 1,
            "explanation": "Client/server application state holds the running `messages` list (including both `'user'` and `'assistant'` turns) and transmits the full history on each subsequent call.",
            "citation": "To maintain conversation context, you need to do two things: Manually maintain a list of all messages in your code Send the complete message history with every request"
        },
        {
            "id": "API-MULTI-22",
            "module": "Building with the Claude API",
            "topic": "Multi-Turn State & Conversations",
            "source_file": "Multi-Turn conversations.docx",
            "lesson_ref": "Multi-Turn conversations: Conversation Flow",
            "difficulty": "Intermediate",
            "is_exam_question": True,
            "question": "In a multi-turn chat loop, what MUST happen immediately after receiving Claude's response and before sending the user's follow-up question?",
            "options": [
                "Clear the `messages` list to empty",
                "Take Claude's response and append it to your `messages` list with `'role': 'assistant'`, then append the follow-up with `'role': 'user'`",
                "Append Claude's response with `'role': 'user'`",
                "Call `load_dotenv()` again"
            ],
            "correct_index": 1,
            "explanation": "Preserving both sides of the dialogue—recording Claude's reply as an `'assistant'` message before adding the next `'user'` message—keeps alternating turn context intact.",
            "citation": "Here's the flow that actually works: Send your initial user message to Claude Take Claude's response and add it to your message list as an assistant message Add your follow-up question as another user message Send the entire conversation history to Claude"
        },
        {
            "id": "API-MULTI-23",
            "module": "Building with the Claude API",
            "topic": "Multi-Turn State & Conversations",
            "source_file": "Multi-Turn conversations.docx",
            "lesson_ref": "Multi-Turn conversations: Helper Functions",
            "difficulty": "Intermediate",
            "is_exam_question": False,
            "question": "Which three helper functions are recommended in the course to make multi-turn conversation management clean and reusable?",
            "options": [
                "`encrypt_key`, `parse_xml`, and `render_html`",
                "`add_user_message(messages, text)`, `add_assistant_message(messages, text)`, and `chat(messages)`",
                "`create_db`, `insert_row`, and `commit_tx`",
                "`init_gpu`, `tokenize_prompt`, and `flush_cache`"
            ],
            "correct_index": 1,
            "explanation": "Wrapping message formatting and API invocation in `add_user_message`, `add_assistant_message`, and `chat` keeps multi-turn orchestration clean and bug-free.",
            "citation": "To make conversation management easier, you can create three helper functions: def add_user_message(messages, text): ... def add_assistant_message(messages, text): ... def chat(messages):"
        },
        {
            "id": "API-MULTI-24",
            "module": "Building with the Claude API",
            "topic": "Multi-Turn State & Conversations",
            "source_file": "Multi-Turn conversations.docx",
            "lesson_ref": "Multi-Turn conversations: Putting It All Together",
            "difficulty": "Intermediate",
            "is_exam_question": True,
            "scenario": "A chatbot developer notices that on Turn 3, Claude ignores its own earlier recommendations from Turn 1, even though the developer appended every user message to `messages`.",
            "question": "Looking at the multi-turn pattern in the course, what did the developer most likely forget to do?",
            "options": [
                "They forgot to add Claude's generated responses into `messages` using `add_assistant_message(messages, answer)`",
                "They forgot to change the model name on every turn",
                "They forgot to put `max_tokens=1`",
                "They forgot to create a second `.env` file for Turn 2"
            ],
            "correct_index": 0,
            "explanation": "If you only append `'user'` messages and skip `add_assistant_message(messages, answer)`, Claude cannot see what it previously said.",
            "citation": "# Add Claude's response to the conversation history add_assistant_message(messages, answer) # Add a follow-up question add_user_message(messages, \"Write another sentence\") # Get the follow-up response with full context final_answer = chat(messages)"
        }
    ]

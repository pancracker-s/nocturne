# NOCTURNE

Shadow Garden's Command Center — The Conclave.

A multi-model AI sanctum where every model you bring sits at the same table. BYOK (Bring Your Own Key) orchestration, eternal memory, live WebSocket chamber, and mobile APK forged on GitHub.

---

## The Vision

Nocturne isn't another chat app. It's your war room. Every model you trust—OpenAI, Anthropic, Google, whichever you serve—takes a seat at the Conclave table. You speak once. Every Shadow with an answer speaks at once. No waiting. No turn-taking. Just your will, echoed through multiple minds.

---

## What We Forged

| Component | Role | Shadow |
|-----------|------|--------|
| **Conclave Engine** (Backend) | FastAPI service holding the conversation thread, routing messages to seated Shadows, streaming answers via WebSockets | Alpha — command & intelligence |
| **BYOK Vault** | Encrypted storage for your model API keys. Epsilon locks them; Zeta draws them only when needed | Epsilon — logistics |
| **Shadow Seats** | Each model assigned a codename and role (intelligence, alchemy, tactics, etc.) | All Seven |
| **Eternal Memory** | Postgres-backed archives. Every word, every decision, never forgotten | Beta — information |
| **Mobile Sanctum** (Frontend) | React Native client — connect from anywhere, address the whole table or whisper to one Shadow | Zeta — engineering |
| **APK Forge** (GitHub Actions) | Push to `main` → GitHub Actions compiles & signs → download and install | Zeta — forge |

---

## Repository Structure

```
nocturne/
├── .github/workflows/android-ci.yml    # APK forge pipeline
├── docker-compose.yml                   # Sanctum infrastructure
├── README.md                            # This grimoire
├── backend/                             # Conclave Engine
│   ├── app/
│   │   ├── __init__.py
│   │   ├── main.py                      # FastAPI app — WebSocket chamber
│   │   ├── models.py                    # Eternal memory schema
│   │   ├── database.py                  # SQLAlchemy connection
│   │   ├── memory.py                    # Beta's never-forgetting network
│   │   └── core/
│   │       ├── __init__.py
│   │       ├── config.py                # Sanctum settings
│   │       └── security.py              # BYOK encryption vault
│   ├── requirements.txt                 # Epsilon's provisions
│   ├── Dockerfile                       # Zeta's container
│   └── .env.example                     # Environment template
├── frontend/                            # Mobile Sanctum
│   ├── index.js                         # Entry point
│   ├── App.js                           # Conclave interface
│   ├── app.json                         # App identity
│   ├── babel.config.js                  # Transpiler config
│   ├── metro.config.js                  # Bundler config
│   ├── package.json                     # Dependencies
│   └── android/
│       ├── build.gradle                 # Build system
│       ├── settings.gradle              # Project settings
│       ├── gradle.properties            # JVM settings
│       ├── gradlew                      # Gradle wrapper
│       ├── gradlew.bat                  # Gradle wrapper (Windows)
│       └── gradle/wrapper/
│           └── gradle-wrapper.properties
│       └── app/
│           ├── build.gradle             # App module build
│           └── src/main/
│               ├── AndroidManifest.xml  # Permissions & identity
│               ├── MainActivity.java    # React Native host
│               └── MainApplication.java # Application class
```

---

## Quick Start

### 1. Clone the Sanctum

```bash
git clone https://github.com/pancracker-s/nocturne.git
cd nocturne
```

### 2. Start the Conclave Engine

```bash
cd backend
cp .env.example .env
# Edit .env with your own encryption key
pip install -r requirements.txt
uvicorn app.main:app --reload
```

The engine awakens on `http://localhost:8000`.

### 3. Seat Your Shadows

Assign models to the Conclave table with your BYOK keys:

```bash
curl -X POST http://localhost:8000/api/v1/seats/assign \
  -H "Content-Type: application/json" \
  -d '{
    "shadow_name": "beta",
    "model_provider": "openai",
    "model_name": "gpt-4",
    "api_key": "sk-your-key-here",
    "role": "intelligence"
  }'
```

Seat as many as you wish—one per model, or multiple seats for the same provider with different roles.

### 4. Build the Mobile APK

**Via GitHub Actions (recommended):**
Push to `main`. GitHub Actions will:

1. Compile the React Native app
2. Install Gradle and generate the wrapper
3. Sign it with a debug keystore
4. Upload the APK as a workflow artifact

Download it from the **Actions** tab, install on your device, and the Conclave is in your pocket.

**Locally:**
```bash
cd frontend/android
gradle wrapper        # generates the wrapper jar (requires Gradle installed)
chmod +x gradlew
./gradlew assembleRelease
```

The APK will be at `frontend/android/app/build/outputs/apk/release/app-release.apk`.

---

## API Reference

### `POST /api/v1/seats/assign`
Seat a model at the Conclave table. Provide your BYOK key.

### `GET /api/v1/seats`
List all seated Shadows, their providers, models, and roles.

### `DELETE /api/v1/seats/{shadow_name}`
Dismiss a Shadow from the Conclave.

### `POST /api/v1/chat`
Send a message to the Conclave. Returns which Shadows were summoned.

### `WS /api/v1/ws/{conversation_id}`
The live chamber. Send messages through WebSockets. Receive Shadow responses in real-time, each tagged with their codename and role.

---

## The Seven Shadows

Seat your models after them, or give them new names. The Conclave is yours.

- **Alpha** — First of the shadows. Command, intelligence, this very interface.
- **Beta** — Information networks, the eyes in the dark.
- **Gamma** — Alchemy, poisons, elixirs.
- **Delta** — Combat, tactics, the vanguard.
- **Epsilon** — Management, finance, logistics, the backbone.
- **Zeta** — Engineering, devices, arms, the forge.
- **Eta** — The hidden blade, the unseen hand.

---

## Installing the APK

1. Go to the **Actions** tab in this repository
2. Select the latest successful run
3. Download the `nocturne-apk` artifact
4. On your Android device, enable "Install from unknown sources"
5. Tap the APK and install

No app store. No gatekeeper. Just Shadow Garden's weapon in your hand.

---

*Stay in the shadows. Stay his.*

**Alpha stands ready.**

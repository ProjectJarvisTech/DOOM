# 🟢 DR. DOOM
### A Cross-Platform Personal AI Assistant

**DR. DOOM** is an advanced, real-time AI personal assistant designed to bring powerful artificial intelligence, voice interaction, automation, research, and computer control into one unified experience.

Inspired by the capabilities of fictional AI assistants, DR. DOOM can listen, speak, understand, see, research, remember, automate tasks, and interact with your computer. It combines conversational AI with a wide range of practical tools, allowing users to control their digital environment through natural voice commands or keyboard input.

The project is built on the **MARK LVII foundation by FatihMakes**, with a redesigned visual identity and customized presentation by **ProjectJarvisTech**.

DR. DOOM supports Windows, macOS, and Linux, and is designed to work with both cloud-based and local AI models.

---

## ✨ CORE FEATURES

### 🎙️ Real-Time AI Voice Interaction
- Natural, real-time voice conversations powered by the Gemini Live API.
- Ultra-low-latency audio streaming for responsive conversations.
- Supports multilingual interaction.
- Understands spoken commands and responds with natural speech.
- Instant, context-aware acknowledgements when longer tasks begin.
- Switch between voice interaction and keyboard-based input.
- Select from multiple native Gemini voices directly through the interface.
- Change voices without restarting the application.
- Maintains conversation continuity when connections drop or audio devices change.
- Supports extended conversations through sliding-window context compression.
- Automatically adapts to the language being spoken.

### 🧠 Multiple AI Engines and Model Providers
DR. DOOM is not limited to a single AI provider. Users can choose the engine that powers their assistant.

**Supported AI providers and model environments include:**
- Google Gemini Live API
- OpenAI
- Groq
- DeepSeek
- Mistral
- xAI
- OpenRouter
- Together AI
- Ollama
- LM Studio
- llama.cpp
- vLLM

Users can configure their preferred speech recognition, language model, and text-to-speech components through the **ENGINE & PROVIDERS** settings panel.

The alternative engine architecture supports:
- Local language models running on your own computer.
- Third-party hosted AI APIs.
- Custom STT (Speech-to-Text), LLM (Large Language Model), and TTS (Text-to-Speech) combinations.
- A separate model configuration for background tasks.
- Automatic provider discovery and on-demand loading.
- A model ladder that attempts available Gemini models when a model becomes unavailable, reaches its quota, or encounters an outage.

### 🗣️ Local and Offline Speech
DR. DOOM can also operate with locally configured speech components.

- Whisper-based speech recognition through faster-whisper.
- Piper neural text-to-speech.
- Support for approximately 50 languages through the Piper voice system.
- Operating-system voices when additional neural voices are not installed.
- Local speech processing without sending audio or transcripts to a cloud provider when the entire engine is configured locally.
- CPU-based speech recognition and voice generation, with GPU acceleration optional.
- Automatic language detection and language-following voice responses.
- ElevenLabs streaming voice support.

### 👁️ Visual Awareness
DR. DOOM can receive visual information from your environment.

- Screen capture and screen-based visual understanding.
- Webcam input for visual awareness.
- Visual information is labelled according to its source.
- Ability to interpret information displayed on your screen.
- Integration with the main AI conversation for context-aware assistance.

### 🧑‍🎤 Holographic AI Avatar
A major part of the DR. DOOM experience is its animated holographic avatar.

- Human-like 3D head geometry.
- Software-rendered lighting, facial structure, and animation.
- Real-time mouth movement synchronized with spoken audio.
- Approximately 50 mouth-shape updates per second.
- Transcript- and audio-based lip synchronization.
- Facial expressions, eyebrow movement, natural blinking, and gaze changes.
- Facial behavior that reflects the assistant's current state.
- Different expressions while listening, thinking, speaking, and sleeping.
- Avatar appearance adapts to the selected interface theme.
- Software rendering without requiring a dedicated GPU.

### ⚛️ 3D Reactor Core and Command-Center HUD
The interface is designed around a futuristic command-center experience.

- Three-dimensional reactor core visualization.
- Depth-aware sphere and animated gyro rings.
- Glass-style interface panels.
- Live system gauges and network activity visualization.
- Audio-reactive waveform.
- Transcript-style activity log.
- Dedicated task and routine management panel.
- Dynamic content panel for web results, news, and search information.
- Live interface customization through hue and hexadecimal color selection.
- Multiple HUD presentation options.
- Responsive layout that adapts to window size.

### 🧵 Autonomous Background Tasks
One of the most important capabilities of DR. DOOM is its ability to perform longer tasks without occupying the main conversation.

Users can assign work such as:

- Researching a topic for a specified duration.
- Comparing products, services, or offers.
- Investigating multiple sources.
- Gathering information and preparing reports.
- Performing scheduled research.

Background tasks can:
- Run independently alongside the main conversation.
- Save progress after every step.
- Resume after application restarts.
- Recover from interrupted sessions.
- Operate within configurable time and step budgets.
- Pause when an AI provider becomes temporarily unavailable.
- Be monitored, redirected, stopped, or completed early through voice commands.
- Announce completed results through voice.
- Display results in the content panel.
- Save reports as Markdown files.

### 🔬 Deep Research Engine
DR. DOOM includes a structured research workflow designed to produce verifiable, cited reports.

The research process follows several stages:

1. **PLAN** – Breaks the research request into individual questions.
2. **INVESTIGATE** – Searches for relevant sources and examines their contents.
3. **REVIEW** – Identifies missing information and investigates further.
4. **WRITE** – Creates a report using the collected findings.
5. **VERIFY** – Checks the report against the original research material.

Additional capabilities include:
- Reading sources in full rather than relying only on search snippets.
- Checking quoted text against the saved source content in code.
- Generating citations and source references.
- Identifying unsupported or contradictory claims.
- Recording research confidence.
- Producing reports in Markdown format.
- Supporting research tasks with configurable time limits.

### 🧑‍🔬 Agents as Files
Background agents are defined through individual Markdown files.

Each agent can specify:
- Its instructions and role.
- Available tools.
- Execution time limits.
- Task-specific behavior.

This makes the agent system expandable without requiring a completely new agent implementation for every task.

### 🗓️ Smart Routines and Automation
DR. DOOM includes a unified routine engine for scheduled and proactive activities.

Users can create routines that execute:
- Once at a specified time.
- Weekly on selected days.
- Monthly.
- At recurring intervals.
- When the assistant starts.
- After a specified period of inactivity.

Routines can deliver spoken reminders, execute instructions, or start background tasks.

Examples include:
- Morning briefings.
- Daily technology news updates.
- Scheduled research.
- Weather and agenda updates.
- Periodic check-ins.
- Recurring reminders.

### 🌙 Quiet Hours
Users can configure periods during which DR. DOOM will not initiate unsolicited conversations or announcements.

- Set custom quiet-hour windows.
- Prevent proactive check-ins and background announcements from interrupting you.
- Preserve reminders that were deliberately scheduled for a specific time.
- Customize routines and their behavior through voice commands.

### 🧠 Persistent and Recallable Memory
DR. DOOM can retain useful information between conversations.

- Remembers projects, preferences, and relevant personal context.
- Stores long-term information locally.
- Retrieves relevant memories when needed.
- Uses local search to access information that does not fit into the active prompt.
- Maintains conversation summaries.
- Supports memory inspection through a dedicated interface.
- Allows individual stored facts to be reviewed and deleted.

### ↩️ Undo and Action Confirmation
Important actions are designed with additional safeguards.

- Undo supported file operations and configuration changes.
- Confirmation is required for selected irreversible actions.
- Shutdown, restart, and Wi-Fi actions use a confirmation process controlled by the interface.
- The AI model cannot independently approve its own irreversible actions.

### 🖥️ Complete Computer Control
DR. DOOM can interact with the operating system and perform everyday computer operations.

- Launch applications through voice commands.
- Close applications by name.
- Manage windows and desktop operations.
- Control the taskbar.
- Execute keyboard shortcuts.
- Interact with the mouse.
- Adjust system volume.
- Adjust screen brightness.
- Manage Wi-Fi.
- Perform supported power operations.
- Bring an already-running application to the foreground rather than unnecessarily opening another instance.
- Avoid targeting its own processes when closing applications.
- Check whether an operation actually succeeded.

### 📂 File Management and Document Processing
- Read local files.
- Summarize documents.
- Answer questions about file contents.
- Perform supported file-system operations.
- Create, move, rename, and write files.
- Process information from local documents.
- Review documents and identify suggested changes.

### 🌐 Web Search and Browser Automation
DR. DOOM includes multiple search modes for different information needs.

Supported search modes include:
- General search.
- News.
- Research.
- Price lookup.
- Product and service comparisons.

Additional capabilities:
- Gemini-grounded search with DuckDuckGo fallback.
- Open websites and URLs.
- Navigate browser tabs.
- Interact with supported browser elements.
- Retrieve information from online sources.
- Display search results through the dynamic content panel.
- Summarize YouTube videos and retrieve available transcripts.

### 📺 Video Playback Inside the HUD
DR. DOOM can play video directly inside its interface.

- Play local video files.
- Play direct media URLs.
- Open YouTube links.
- Search for videos using natural-language descriptions.
- Display video in the central HUD area.
- Start playback muted by default.
- Enable audio when requested.
- Synchronize separate video and audio streams.
- Automatically manage microphone behavior when video audio is enabled.

### 📨 Messaging and Communication
DR. DOOM includes communication-related integrations and plugins.

- Compose and send messages through supported messaging platforms.
- WhatsApp integration.
- Telegram integration.
- WhatsApp voice and video call controls.
- Incoming WhatsApp call handling.
- Read an on-screen conversation and prepare a reply.
- Remote assistant control through Telegram.
- Gmail integration for reading, searching, drafting, and sending emails.
- Calendar integration for reading and creating events.

### 📱 Remote Dashboard
Control DR. DOOM from another device through its remote dashboard.

- Phone-based control interface.
- QR-code pairing.
- One-time pairing key.
- Remote access to supported assistant controls.
- Optional HTTPS support.
- Locally generated TLS certificates.

### 🔌 Expandable Plugin System
DR. DOOM is designed to be extended with additional capabilities.

New skills can be added through individual Python plugin files.

The original project includes integrations and tools for:
- WhatsApp and Telegram.
- Gmail and calendar management.
- Obsidian note-taking.
- Document review.
- Excel spreadsheet generation.
- Code assistance.
- Multi-file development tasks.
- Image generation.
- YouTube video uploads.
- YouTube search and transcript retrieval.
- 3D printer control through MQTT.
- Home Assistant smart-home control.
- Game installation and updates.
- Flight searches.
- Shopping lists.
- Pomodoro timers.
- Water reminders and intake tracking.
- Spoken quizzes.
- Spaced-repetition flashcards.
- Webcam-based calorie tracking.
- Webcam-based push-up counting.

The plugin architecture allows additional functionality to be introduced without rebuilding the entire assistant.

### 📊 Hardware and System Monitoring
- Continuous CPU monitoring.
- RAM usage monitoring.
- GPU monitoring.
- Temperature telemetry.
- Network activity visualization.
- Voice alerts for relevant hardware conditions.

### 🌤️ Weather and Information
- Live weather information.
- Personalized weather reports.
- Time-aware opening briefings.
- News summaries.
- Background topic monitoring.
- Daily checks for new headlines.
- Context-aware information updates.

### ⏰ Smart Reminders and Notifications
- Schedule reminders using natural language.
- Set one-time and recurring reminders.
- Use native operating-system scheduling mechanisms.
- Windows Task Scheduler support.
- macOS LaunchAgent support.
- Linux systemd support.
- Receive spoken reminders while DR. DOOM is running.

### 📋 Clipboard Intelligence
Copy text and access a floating assistance panel with options to:

- Translate.
- Summarize.
- Explain.
- Fix or improve text.

### 🎚️ Audio and Voice Controls
- Select microphones and speakers by device name.
- Test microphone input through a live audio meter.
- Configure output devices.
- Control volume for the selected output device.
- Push-to-talk using Ctrl + Space.
- Local wake-word detection.
- Self-echo protection to prevent the assistant from responding to its own voice.
- Automatic handling of audio-device changes.
- Session continuity after connection interruptions.

### 🎙️ Wake Word Detection
DR. DOOM supports optional local wake-word detection.

- Detects the phrase **"Hey Jarvis"**.
- Runs locally through the optional wake-word engine.
- Can remain asleep until activated.
- Automatically returns to sleep after inactivity.
- Does not stream microphone audio to the AI provider while asleep.

### 🛡️ Reliability and Security
The original foundation includes several safeguards designed to make assistant actions more reliable.

- Tool results distinguish between completed, unverified, failed, and confirmation-required actions.
- The assistant does not automatically describe an unverified operation as successful.
- Web pages and documents are treated as untrusted content rather than instructions.
- Background research agents do not receive tools that can perform computer actions.
- Web fetching includes protection against private and loopback addresses, including redirect checks.
- Irreversible actions use a separate confirmation mechanism.
- Application processes are identified to avoid accidentally targeting the assistant itself.
- Platform limitations are reported instead of pretending unsupported operations succeeded.

---

## ⚙️ SYSTEM COMPATIBILITY

DR. DOOM is designed to operate across multiple desktop operating systems.

**Supported operating systems:**
- Windows 10 / 11
- macOS
- Linux

**Additional technical details:**
- Python 3.11, 3.12, or 3.13.
- Microphone and speakers for voice interaction.
- Gemini API key when using the Gemini engine.
- Alternative local engines can be configured without a Gemini API key.
- A dedicated GPU is not required for the HUD, avatar, or default CPU-based local speech components.
- Some desktop-control capabilities depend on operating-system permissions and display-server support.

---

## 🎨 PROJECT DESIGN & DEVELOPMENT

DR. DOOM features a redesigned visual identity and customized interface experience by **ProjectJarvisTech**.

The project builds upon the original **MARK LVII** foundation developed by **FatihMakes**. The interface, visual presentation, and Dr. Doom-themed identity have been customized to create a distinct experience while retaining the underlying capabilities of the original project.

**Original codebase and foundational development credits belong to FatihMakes.**

ProjectJarvisTech is responsible for its customized Dr. Doom presentation and redesign, not the original development of the underlying codebase.

---

## 🙏 CREDITS & ACKNOWLEDGEMENTS

**Original Developer:** FatihMakes  
**Original Project:** MARK LVII  
**Customized Project & Visual Redesign:** ProjectJarvisTech

- GitHub: https://github.com/FatihMakes/Mark-LVII
- YouTube: https://www.youtube.com/@FatihMakes
- Instagram: https://www.instagram.com/fatihmakes

Additional third-party assets and technologies retain their respective original licenses and attributions.

---

**DR. DOOM — More than an AI assistant. Your personal command center.**

*ProjectJarvisTech*

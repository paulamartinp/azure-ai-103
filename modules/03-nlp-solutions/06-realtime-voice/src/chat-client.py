"""Azure AI VoiceLive Interactive Voice Agent Application.

This module provides an asynchronous real-time voice interface to interact with a
deployed voice agent in Azure using the Azure AI VoiceLive client
and Azure Entra ID authentication (AzureCliCredential).
"""

import os
import asyncio
import base64
import queue
from dotenv import load_dotenv
import pyaudio

# import namespaces
from azure.identity.aio import AzureCliCredential
from azure.ai.voicelive.aio import connect
from azure.ai.voicelive.models import (
    InputAudioFormat,
    Modality,
    OutputAudioFormat,
    RequestSession,
    ServerEventType,
    AudioNoiseReduction,
    AudioEchoCancellation,
    AzureSemanticVadMultilingual,
    AgentConfig,
)


def main():
    """Runs the entry point for the Azure VoiceLive interactive voice agent.

    This function performs the following steps:
        1. Clears the console window.
        2. Loads configuration settings from the .env file.
        3. Initializes the Azure CLI credentials and agent configuration.
        4. Instantiates and executes the VoiceAssistant runner.

    Raises:
        Exception: Catches and displays any runtime errors encountered during setup or execution.
    """
    try:
        # Clear the console
        os.system("cls" if os.name == "nt" else "clear")
        print("[DEBUG] Console cleared successfully.")

        # Get required configuration from environment variables
        load_dotenv()
        endpoint = os.environ.get("AZURE_VOICELIVE_ENDPOINT")
        agent_name = os.environ.get("AZURE_VOICELIVE_AGENT_ID")
        project_name = os.environ.get("AZURE_VOICELIVE_PROJECT_NAME")

        print(
            f"[DEBUG] Loaded configuration. Endpoint: {endpoint} | Agent ID: {agent_name} | Project: {project_name}"
        )

        agent_config = AgentConfig(
            {"agent_name": agent_name, "project_name": project_name}
        )
        print("[DEBUG] AgentConfig created successfully.")

        # Create credential for authentication
        print("[DEBUG] Initializing AzureCliCredential...")
        credential = AzureCliCredential()
        print("[DEBUG] AzureCliCredential initialized successfully.")

        # Create and start the voice assistant
        print("[DEBUG] Instantiating VoiceAssistant...")
        assistant = VoiceAssistant(
            endpoint=endpoint, credential=credential, agent_config=agent_config
        )
        print("[DEBUG] VoiceAssistant instantiated successfully.")

        # Run the assistant
        try:
            print("[DEBUG] Starting event loop via asyncio.run()...")
            asyncio.run(assistant.start())
        except KeyboardInterrupt:
            # Exit if the user enters CTRL+C
            print("\n[DEBUG] KeyboardInterrupt caught. Exiting application.")
            print("\n👋 Goodbye!")

    except Exception as e:
        print(f"\n[ERROR] An error occurred during execution: {e}")


class VoiceAssistant:
    """Main voice assistant that coordinates the conversation flow.

    This class demonstrates the essential pattern for Azure VoiceLive:
        1. Connect to the service
        2. Configure the session
        3. Start audio capture/playback
        4. Process events from the service
    """

    def __init__(self, endpoint, credential, agent_config):
        self.endpoint = endpoint
        self.credential = credential
        self.agent_config = agent_config
        print("[DEBUG] VoiceAssistant initialized with provided configuration.")

    async def start(self):
        """Start the voice assistant connection and stream processing loop."""
        print("\n" + "=" * 60)
        print("🎙️  AZURE VOICELIVE VOICE AGENT")
        print("=" * 60)

        try:
            # STEP 1: Connect Azure VoiceLive to the agent
            print("[DEBUG] Connecting to Azure VoiceLive endpoint...")
            async with connect(
                endpoint=self.endpoint,
                credential=self.credential,
                api_version="2026-01-01-preview",
                agent_name=os.environ.get("AZURE_VOICELIVE_AGENT_ID"),
                project_name=os.environ.get("AZURE_VOICELIVE_PROJECT_NAME"),
            ) as connection:
                self.connection = connection
                print("[DEBUG] Connected to Azure VoiceLive successfully.")

                # STEP 2: Initialize audio processor
                print("[DEBUG] Initializing AudioProcessor...")
                self.audio_processor = AudioProcessor(connection)
                print("[DEBUG] AudioProcessor initialized successfully.")

                # STEP 3: Configure the session
                print("[DEBUG] Configuring VoiceLive session parameters...")
                await self.setup_session()
                print("[DEBUG] VoiceLive session configured successfully.")

                # STEP 4: Start audio systems
                print("[DEBUG] Starting audio playback system...")
                self.audio_processor.start_playback()
                print("[DEBUG] Audio playback system started successfully.")

                print("\n✅ Ready! Start speaking...")
                print("Press Ctrl+C to exit\n")

                # STEP 5: Process events
                print("[DEBUG] Entering event processing loop...")
                await self.process_events()

        finally:
            if hasattr(self, "audio_processor"):
                print("[DEBUG] Shutting down audio processor resources...")
                self.audio_processor.shutdown()

    async def setup_session(self):
        """Configure the session with audio settings."""
        print("[DEBUG] Building RequestSession configuration...")

        session_config = RequestSession(
            # Enable both text and audio
            modalities=[Modality.TEXT, Modality.AUDIO],
            # Audio format (16-bit PCM at 24kHz)
            input_audio_format=InputAudioFormat.PCM16,
            output_audio_format=OutputAudioFormat.PCM16,
            # Voice activity detection (when to detect speech)
            turn_detection=AzureSemanticVadMultilingual(),
            # Prevent echo from speaker feedback
            input_audio_echo_cancellation=AudioEchoCancellation(),
            # Reduce background noise
            input_audio_noise_reduction=AudioNoiseReduction(
                type="azure_deep_noise_suppression"
            ),
        )

        print("[DEBUG] Updating connection session with configuration...")
        await self.connection.session.update(session=session_config)
        print("⚙️  Session configured")

    async def process_events(self):
        """Process events from the VoiceLive service."""
        print("[DEBUG] Listening for incoming events from VoiceLive stream...")
        async for event in self.connection:
            await self.handle_event(event)

    async def handle_event(self, event):
        """Handle different event types from the service."""
        print(f"[DEBUG] Received event type: {event.type}")

        # Session is ready - start capturing audio
        if event.type == ServerEventType.SESSION_UPDATED:
            agent_name = getattr(event.session, "agent", None)
            name_str = agent_name.name if agent_name else "Unknown"
            print(f"📡 Connected to agent: {name_str}")
            print("[DEBUG] Starting audio capture from microphone...")
            self.audio_processor.start_capture()

        # User speech was transcribed
        elif (
            event.type
            == ServerEventType.CONVERSATION_ITEM_INPUT_AUDIO_TRANSCRIPTION_COMPLETED
        ):
            transcript = event.get("transcript", "")
            print(f"👤 You: {transcript}")
            print(
                f"[DEBUG] Input audio transcription completed. Length: {len(transcript)}"
            )

        # Agent is responding with audio transcript
        elif event.type == ServerEventType.RESPONSE_AUDIO_TRANSCRIPT_DONE:
            transcript = event.get("transcript", "")
            print(f"🤖 Agent: {transcript}")
            print(
                f"[DEBUG] Response audio transcript complete. Length: {len(transcript)}"
            )

        # User started speaking (interrupt any playing audio)
        elif event.type == ServerEventType.INPUT_AUDIO_BUFFER_SPEECH_STARTED:
            print(
                "[DEBUG] Speech started detected. Clearing playback queue for interruption..."
            )
            self.audio_processor.clear_playback_queue()
            print("🎤 Listening...")

        # User stopped speaking
        elif event.type == ServerEventType.INPUT_AUDIO_BUFFER_SPEECH_STOPPED:
            print("[DEBUG] Speech stopped detected. Waiting for agent response...")
            print("🤔 Thinking...")

        # Receiving audio response chunks
        elif event.type == ServerEventType.RESPONSE_AUDIO_DELTA:
            delta = event.delta
            self.audio_processor.queue_audio(delta)

        # Audio response complete
        elif event.type == ServerEventType.RESPONSE_AUDIO_DONE:
            print("[DEBUG] Response audio processing finished.")
            print("✓ Response complete\n")

        # Handle errors
        elif event.type == ServerEventType.ERROR:
            err_msg = getattr(event.error, "message", str(event.error))
            print(f"[ERROR] VoiceLive service error: {err_msg}")


class AudioProcessor:
    """Handles audio input (microphone) and output (speakers).

    Key responsibilities:
    - Capture audio from microphone and send to VoiceLive
    - Receive audio from VoiceLive and play through speakers
    """

    def __init__(self, connection):
        print("[DEBUG] Initializing PyAudio instance...")
        self.connection = connection
        self.audio = pyaudio.PyAudio()

        # Audio settings: 24kHz, 16-bit PCM, mono
        self.format = pyaudio.paInt16
        self.channels = 1
        self.rate = 24000
        self.chunk_size = 1200  # 50ms chunks

        # Streams for input and output
        self.input_stream = None
        self.output_stream = None
        self.playback_queue = queue.Queue()
        print("[DEBUG] AudioProcessor attributes and queue initialized.")

    def start_capture(self):
        """Start capturing audio from the microphone."""
        print("[DEBUG] Setting up microphone input stream callback...")

        def capture_callback(in_data, frame_count, time_info, status):
            # Convert audio to base64 and send to VoiceLive
            audio_base64 = base64.b64encode(in_data).decode("utf-8")
            asyncio.run_coroutine_threadsafe(
                self.connection.input_audio_buffer.append(audio=audio_base64), self.loop
            )
            return (None, pyaudio.paContinue)

        # Store event loop for use in callback thread
        self.loop = asyncio.get_event_loop()

        self.input_stream = self.audio.open(
            format=self.format,
            channels=self.channels,
            rate=self.rate,
            input=True,
            frames_per_buffer=self.chunk_size,
            stream_callback=capture_callback,
        )
        print("[DEBUG] Microphone input stream opened successfully.")
        print("🎤 Microphone started")

    def start_playback(self):
        """Start audio playback system."""
        print("[DEBUG] Setting up speaker output stream callback...")
        remaining = bytes()

        def playback_callback(in_data, frame_count, time_info, status):
            nonlocal remaining

            # Calculate bytes needed
            bytes_needed = frame_count * pyaudio.get_sample_size(pyaudio.paInt16)
            output = remaining[:bytes_needed]
            remaining = remaining[bytes_needed:]

            # Get more audio from queue if needed
            while len(output) < bytes_needed:
                try:
                    audio_data = self.playback_queue.get_nowait()
                    if audio_data is None:  # End signal
                        break
                    output += audio_data
                except queue.Empty:
                    # Pad with silence if no audio available
                    output += bytes(bytes_needed - len(output))
                    break

            # Keep any extra for next callback
            if len(output) > bytes_needed:
                remaining = output[bytes_needed:]
                output = output[:bytes_needed]

            return (output, pyaudio.paContinue)

        self.output_stream = self.audio.open(
            format=self.format,
            channels=self.channels,
            rate=self.rate,
            output=True,
            frames_per_buffer=self.chunk_size,
            stream_callback=playback_callback,
        )
        print("[DEBUG] Speaker output stream opened successfully.")
        print("🔊 Speakers ready")

    def queue_audio(self, audio_data):
        """Add audio data to the playback queue."""
        self.playback_queue.put(audio_data)

    def clear_playback_queue(self):
        """Clear any pending audio (used when user interrupts)."""
        print("[DEBUG] Clearing playback queue due to interruption...")
        while not self.playback_queue.empty():
            try:
                self.playback_queue.get_nowait()
            except queue.Empty:
                break
        print("[DEBUG] Playback queue cleared.")

    def shutdown(self):
        """Clean up audio resources."""
        print("[DEBUG] Beginning audio resources cleanup...")
        if self.input_stream:
            print("[DEBUG] Stopping and closing input stream...")
            self.input_stream.stop_stream()
            self.input_stream.close()

        if self.output_stream:
            print(
                "[DEBUG] Sending end signal to playback queue, stopping and closing output stream..."
            )
            self.playback_queue.put(None)  # Signal end
            self.output_stream.stop_stream()
            self.output_stream.close()

        print("[DEBUG] Terminating PyAudio instance...")
        self.audio.terminate()
        print("🔇 Audio stopped")


if __name__ == "__main__":
    main()

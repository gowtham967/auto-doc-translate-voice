from translator import translate_document
from voice_playback import speak_text, listen_command

# Example document text
document_text = """
Hello, this is a sample document.
It will be translated and played back using voice commands.
"""

# Step 1: Translate document
translated_text = translate_document(document_text, target_language="fr")
print("Translated Text:\n", translated_text)

# Step 2: Voice playback
speak_text(translated_text)

# Step 3: Voice command loop
print("Say 'repeat' to hear again or 'exit' to quit.")
while True:
    command = listen_command()
    if "repeat" in command:
        speak_text(translated_text)
    elif "exit" in command:
        print("Exiting playback.")
        break
    else:
        print("Command not recognized. Say 'repeat' or 'exit'.")

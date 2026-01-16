import os
from groq import Groq

# SETUP: API Key
client = Groq(api_key="YOUR_KEY_HERE")

def save_report(filename, report_content):
    # 1. Create a folder named 'audits' if it doesn't exist
    if not os.path.exists("audits"):
        os.makedirs("audits")
        print("Created 'audits' folder.")

    # 2. Define the name for our report file
    report_filename = f"audits/{filename}_audit.md"

    # 3. Write the AI's response into that file
    with open(report_filename, "w", encoding="utf-8") as f:
        f.write(report_content)
    
    print(f"✅ Report saved successfully to: {report_filename}")

def get_ai_audit(filename, code_content):
    print(f"\n--- Analyzing: {filename} ---")
    system_message = "You are a Senior Performance Engineer. Analyze the provided code for algorithmic efficiency (Big O), memory leaks, and clean code. Suggest improvements."

    chat_completion = client.chat.completions.create(
        messages=[
            {"role": "system", "content": system_message},
            {"role": "user", "content": f"Please audit this file: {filename}\n\nCode:\n{code_content}"}
        ],
        model="llama-3.3-70b-versatile",
    )
    return chat_completion.choices[0].message.content

def start_audit_process():
    # We will now scan and audit ALL code files found
    for root, dirs, files in os.walk("."):
        for file in files:
            # Audit any Python, Java, or C++ files (but skip our main.py and the audits folder)
            if file.endswith(('.py', '.java', '.cpp')) and file != "main.py" and "audits" not in root:
                file_path = os.path.join(root, file)
                
                with open(file_path, 'r', encoding='utf-8') as f:
                    content = f.read()
                
                # Get the audit
                report = get_ai_audit(file, content)
                
                # SAVE the audit to a file
                save_report(file, report)

print("🚀 Starting AI Code Architect...")
start_audit_process()
print("\n--- All audits complete! ---")
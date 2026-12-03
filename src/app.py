import tkinter as tk
from tkinter import ttk, messagebox
from pathlib import Path
import subprocess
import threading
import urllib.request
import urllib.error
import json
import re
import time
import sys


ROOT = Path(__file__).resolve().parent
MODEL = ROOT / "Models" / "Qwen2.5-1.5B-Defence-Q4_K_M-v1.gguf"
GLOSSARY = ROOT / "Knowledge" / "DAP2020_Glossary_43_v1.json"
RUNTIME = ROOT / "Windows_Runtime" / "bin"
HOST = "127.0.0.1"
PORT = 8080


def find_executable(name):
    matches = list(RUNTIME.rglob(name))
    if not matches:
        raise FileNotFoundError(f"{name} not found in Windows_Runtime/bin")
    return matches[0]


class DefenceAssistantApp:

    def __init__(self, root):
        self.root = root
        self.root.title("Offline Defence Document Assistant")
        self.root.geometry("900x700")
        self.root.minsize(700, 550)

        self.server_process = None
        self.server_ready = False
        self.busy = False

        for path in [MODEL, GLOSSARY]:
            if not path.exists():
                raise FileNotFoundError(path)

        with open(GLOSSARY, "r", encoding="utf-8") as f:
            entries = json.load(f)

        self.glossary = {
            item["acronym"].strip().upper(): item
            for item in entries
        }

        self.build_interface()
        self.root.protocol("WM_DELETE_WINDOW", self.close_app)

        threading.Thread(
            target=self.start_server,
            daemon=True
        ).start()

    def build_interface(self):
        header = ttk.Frame(self.root, padding=15)
        header.pack(fill="x")

        ttk.Label(
            header,
            text="OFFLINE DEFENCE ASSISTANT",
            font=("Segoe UI", 18, "bold")
        ).pack(anchor="w")

        ttk.Label(
            header,
            text="Local Qwen model | DAP 2020 verified glossary",
            font=("Segoe UI", 10)
        ).pack(anchor="w", pady=(4, 0))

        self.status = tk.StringVar(value="Starting local model...")
        ttk.Label(
            self.root,
            textvariable=self.status,
            padding=(15, 4)
        ).pack(anchor="w")

        notebook = ttk.Notebook(self.root)
        notebook.pack(fill="both", expand=True, padx=15, pady=10)

        self.lookup_tab = ttk.Frame(notebook, padding=15)
        self.ask_tab = ttk.Frame(notebook, padding=15)

        notebook.add(self.lookup_tab, text="Verified Acronym Lookup")
        notebook.add(self.ask_tab, text="Ask the AI")

        # Acronym lookup
        ttk.Label(
            self.lookup_tab,
            text="Enter an acronym from DAP 2020 Appendix T:"
        ).pack(anchor="w")

        self.acronym_entry = ttk.Entry(
            self.lookup_tab,
            font=("Segoe UI", 12)
        )
        self.acronym_entry.pack(fill="x", pady=8)
        self.acronym_entry.bind(
            "<Return>",
            lambda event: self.lookup()
        )

        ttk.Button(
            self.lookup_tab,
            text="Verify Acronym",
            command=self.lookup
        ).pack(anchor="w")

        self.lookup_output = tk.Text(
            self.lookup_tab,
            height=15,
            wrap="word",
            font=("Segoe UI", 11)
        )
        self.lookup_output.pack(fill="both", expand=True, pady=12)
        self.lookup_output.configure(state="disabled")

        # AI question tab
        ttk.Label(
            self.ask_tab,
            text="Ask a question about public defence procurement:"
        ).pack(anchor="w")

        self.question_entry = tk.Text(
            self.ask_tab,
            height=4,
            wrap="word",
            font=("Segoe UI", 11)
        )
        self.question_entry.pack(fill="x", pady=8)

        self.ask_button = ttk.Button(
            self.ask_tab,
            text="Ask Local AI",
            command=self.ask_ai
        )
        self.ask_button.pack(anchor="w")

        self.ai_output = tk.Text(
            self.ask_tab,
            wrap="word",
            font=("Segoe UI", 11)
        )
        self.ai_output.pack(fill="both", expand=True, pady=12)

        ttk.Label(
            self.ask_tab,
            text=(
                "AI-generated answers are not official or source-verified. "
                "Verify policy claims against the cited documents."
            ),
            wraplength=800
        ).pack(anchor="w")

        footer = ttk.Label(
            self.root,
            text="Runs locally. No cloud API is used.",
            padding=10
        )
        footer.pack(anchor="w")

    def show_lookup(self, text):
        self.lookup_output.configure(state="normal")
        self.lookup_output.delete("1.0", "end")
        self.lookup_output.insert("end", text)
        self.lookup_output.configure(state="disabled")

    def lookup(self):
        acronym = self.acronym_entry.get().strip().upper()

        if not acronym:
            messagebox.showwarning(
                "Input required",
                "Please enter an acronym."
            )
            return

        entry = self.glossary.get(acronym)

        if entry is None:
            self.show_lookup(
                "NOT VERIFIED\n\n"
                "No matching expansion was found in the "
                "local DAP 2020 Appendix T glossary.\n\n"
                "This does not prove the acronym has no meaning "
                "in other documents."
            )
            return

        text = (
            "SOURCE-VERIFIED RESULT\n\n"
            f"Acronym: {entry['acronym']}\n\n"
            f"Expansion: {entry['expansion']}\n\n"
            f"Source: {entry['source']}\n"
            f"PDF page: {entry['pdf_page']}\n"
            f"Printed page: {entry['printed_page']}\n\n"
            "Note: The cited glossary entry provides the expansion, "
            "not a separate definition."
        )

        self.show_lookup(text)

    def start_server(self):
        try:
            executable = find_executable("llama-server.exe")

            command = [
                str(executable),
                "-m", str(MODEL),
                "--host", HOST,
                "--port", str(PORT),
                "-c", "1024",
                "-t", "4"
            ]

            self.server_process = subprocess.Popen(
                command,
                cwd=str(executable.parent),
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
                creationflags=getattr(
                    subprocess,
                    "CREATE_NO_WINDOW",
                    0
                )
            )

            for _ in range(90):
                if self.server_process.poll() is not None:
                    raise RuntimeError(
                        "Local model server stopped unexpectedly."
                    )

                try:
                    request = urllib.request.Request(
                        f"http://{HOST}:{PORT}/health"
                    )
                    with urllib.request.urlopen(
                        request,
                        timeout=2
                    ) as response:
                        if response.status == 200:
                            self.server_ready = True
                            self.root.after(
                                0,
                                lambda: self.status.set(
                                    "Local model ready — offline mode"
                                )
                            )
                            return
                except Exception:
                    time.sleep(2)

            raise RuntimeError("Local model server timed out.")

        except Exception as error:
            self.root.after(
                0,
                lambda: self.status.set(
                    f"Model startup error: {error}"
                )
            )

    def ask_ai(self):
        if self.busy:
            return

        question = self.question_entry.get("1.0", "end").strip()

        if not question:
            messagebox.showwarning(
                "Question required",
                "Please enter a question."
            )
            return

        if not self.server_ready:
            messagebox.showinfo(
                "Model starting",
                "Please wait for the local model to become ready."
            )
            return

        self.busy = True
        self.ask_button.configure(state="disabled")
        self.ai_output.delete("1.0", "end")
        self.ai_output.insert("end", "Generating local response...")

        threading.Thread(
            target=self.generate_answer,
            args=(question,),
            daemon=True
        ).start()

    def generate_answer(self, question):
        try:
            prompt = (
                "You are an assistant for public Indian defence "
                "procurement documents. Do not invent official facts "
                "or citations. If uncertain, say so.\n\n"
                f"Question: {question}\nAnswer:"
            )

            payload = {
                "prompt": prompt,
                "n_predict": 180,
                "temperature": 0
            }

            data = json.dumps(payload).encode("utf-8")

            request = urllib.request.Request(
                f"http://{HOST}:{PORT}/v1/completions",
                data=data,
                headers={"Content-Type": "application/json"},
                method="POST"
            )

            with urllib.request.urlopen(
                request,
                timeout=300
            ) as response:
                result = json.loads(response.read().decode("utf-8"))

            answer = result["choices"][0]["text"].strip()

            self.root.after(
                0,
                lambda: self.display_answer(answer)
            )

        except Exception as error:
            self.root.after(
                0,
                lambda: self.display_answer(
                    f"Generation error: {error}"
                )
            )

    def display_answer(self, answer):
        self.ai_output.delete("1.0", "end")
        self.ai_output.insert("end", answer)
        self.busy = False
        self.ask_button.configure(state="normal")

    def close_app(self):
        if self.server_process and self.server_process.poll() is None:
            self.server_process.terminate()

            try:
                self.server_process.wait(timeout=10)
            except subprocess.TimeoutExpired:
                self.server_process.kill()

        self.root.destroy()


def main():
    root = tk.Tk()
    app = DefenceAssistantApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()

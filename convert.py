import os
import sys
from dotenv import load_dotenv, set_key
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from pathlib import Path
from groq import Groq
from colorama import Fore, Style, init

init(autoreset=True)

ENV_FILE = ".env"
load_dotenv(ENV_FILE)

def banner():
    console = Console()
    console.print(
        Panel.fit(
            "[bold white]Universal Source Code Translator[/bold white]\n\n"
            "[cyan]Python[/cyan] → [green]C[/green] • "
            "[yellow]C++[/yellow] • "
            "[magenta]Java[/magenta] • "
            "[blue]JavaScript[/blue]\n\n"
            "[white]Created by :[/white] [bold green]Shreyansh Shrivas[/bold green]\n"
            "[white]GitHub     :[/white] [cyan]https://github.com/62vf[/cyan]",
            title="[bold bright_blue] PolyTrans v1.0 [/bold bright_blue]",
            border_style="bright_blue",
        )
    )

def configure_api():
    api = input("Enter Groq API Key: ").strip()
    set_key(ENV_FILE,"GROQ_API_KEY",api)
    # reload environment variables
    load_dotenv(ENV_FILE,override=True)
    print(Fore.GREEN+"API saved!!")

def guide_api():
    print(Fore.CYAN +"\n========== GROQ API SETUP GUIDE ==========\n")
    print(Fore.YELLOW +"Step 1:"+ Fore.WHITE +" Open Groq Console")
    print(Fore.BLUE +"https://console.groq.com\n")
    print(Fore.YELLOW +"Step 2:"+ Fore.WHITE +" Login with your account\n")
    print(Fore.YELLOW +"Step 3:"+ Fore.WHITE +" Go to API Keys section\n")
    print(Fore.YELLOW +"Step 4:"+ Fore.WHITE +" Click 'Create API Key'\n")
    print(Fore.YELLOW +"Step 5:"+ Fore.WHITE +" Copy your key")
    print(Fore.GREEN +"\nExample:")
    print(Fore.WHITE +"gsk_xxxxxxxxxxxxxxxxxxxxxxxxx\n")
    print(Fore.YELLOW +"Step 6:"+ Fore.WHITE +" Return to PolyTrans")
    print(Fore.WHITE +" Select → Configure API")
    print(Fore.WHITE +" Paste your Groq API Key\n")
    print(Fore.GREEN +" Setup Complete!")
    print(Fore.CYAN +"\n==========================================\n"+ Style.RESET_ALL)

def about_developer():
    print(Fore.CYAN +"\n========== ABOUT DEVELOPER ==========\n")
    print(Fore.GREEN +" Developer : "+ Fore.WHITE +"Shreyansh Shrivas")
    print(Fore.GREEN +" Project   : "+ Fore.WHITE +"PolyTrans v1.0")
    print(Fore.GREEN +" Built With : "+ Fore.WHITE +"Python + Groq AI + Rich CLI")
    print(Fore.GREEN +" Purpose   : "+ Fore.WHITE +"Universal Source Code Translator")
    print(Fore.GREEN +" GitHub    : "+ Fore.CYAN +"https://github.com/62vf")
    print(Fore.GREEN +" AI Model  : "+ Fore.WHITE +"Llama 3.3 70B")
    print(Fore.YELLOW +"\nFeatures:")
    features = [
        "Python → C/C++/Java/JavaScript conversion",
        "AI powered source translation",
        "Secure API storage using .env",
        "CLI based interface",
        "Automatic output file generation"
    ]
    for item in features:
        print(Fore.WHITE +" "+item)
    print(Fore.CYAN +"\n====================================\n"+ Style.RESET_ALL)

def convert():
    api = os.getenv("GROQ_API_KEY")
    if not api:
        print(Fore.RED+"API key missing. Configure it first.")
        return

    client = Groq(api_key=api)

    python_file = input("Enter Python file path: ").strip()

    language = input(
        "Convert to (c/cpp/java/javascript): "
    ).lower()

    try:
        with open(python_file, "r", encoding="utf-8") as f:
            python_code = f.read()

    except FileNotFoundError:
        print(Fore.RED+"File not found!!")
        return

    extensions = {
        "c":"c",
        "cpp":"cpp",
        "c++":"cpp",
        "java":"java",
        "javascript":"js",
        "js":"js"
    }

    if language not in extensions:
        print(Fore.RED+"Unsupported language")
        return

    output_file = Path(python_file).with_suffix("." + extensions[language])
    prompt = f"""
Convert this Python code into {language}.

Rules:
- Only return code
- No markdown
- No explanation
- Make it complete
"""

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role":"system",
                "content":prompt
            },
            {
                "role":"user",
                "content":python_code
            }
        ],
        temperature=0
    )

    code = response.choices[0].message.content

    if code.startswith("```"):
        code = code.split("```")[1]

    with open(output_file,"w",encoding="utf-8") as f:
        f.write(code)
    print(Fore.GREEN+f"Saved: {output_file}")

def main():
    while True:
        menu = Table(title="MAIN MENU",border_style="cyan")

        menu.add_row("1.","Convert Python File")
        menu.add_row("2.","Configure API")
        menu.add_row("3.","Guide to get API")
        menu.add_row("4.","About Developer")
        menu.add_row("5.","Exit")

        Console().print(menu)

        choice = input("\nSelect: ")
        match choice:
            case "1":
                convert()
            case "2":
                configure_api()
            case "3":
                guide_api()
            case "4":
                about_developer()
            case "5":
                print(Fore.YELLOW+"Thanks For Using!!")
                break



banner()
main()
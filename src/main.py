"""
Main module for the Conspiracy Generator.

This module provides the console interface and main interaction loop
for generating and exploring conspiracy narratives.
"""

import sys
import os
from typing import Optional

from .conspiracy_generator import ConspiracyGenerator, MockLLMProvider
from .story_node import EventType
from .utils import ASCIIVisualizer, list_saved_conspiracies


# ANSI color codes for terminal output
class Colors:
    """ANSI color codes for terminal styling."""
    HEADER = '\033[95m'
    BLUE = '\033[94m'
    CYAN = '\033[96m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    ENDC = '\033[0m'
    BOLD = '\033[1m'
    UNDERLINE = '\033[4m'


def clear_screen():
    """Clear the terminal screen.
    
    Detects the operating system and uses the appropriate command
    to clear the console output.
    """
    os.system('cls' if os.name == 'nt' else 'clear')


def print_header():
    """Print the application header.
    
    Displays the ASCII art banner for the Conspiracy Generator
    application in cyan color.
    """
    header = """
╔══════════════════════════════════════════════════════════════════════════════╗
║                                                                              ║
║   ██████╗ ██████╗ ███╗   ██╗███████╗██████╗ ██╗██████╗  █████╗  ██████╗██╗   ║
║  ██╔════╝██╔═══██╗████╗  ██║██╔════╝██╔══██╗██║██╔══██╗██╔══██╗██╔════╝╚██╗  ║
║  ██║     ██║   ██║██╔██╗ ██║███████╗██████╔╝██║██████╔╝███████║██║      ██║  ║
║  ██║     ██║   ██║██║╚██╗██║╚════██║██╔═══╝ ██║██╔══██╗██╔══██║██║      ██║  ║
║  ╚██████╗╚██████╔╝██║ ╚████║███████║██║     ██║██║  ██║██║  ██║╚██████╗██╔╝  ║
║   ╚═════╝ ╚═════╝ ╚═╝  ╚═══╝╚══════╝╚═╝     ╚═╝╚═╝  ╚═╝╚═╝  ╚═╝ ╚═════╝╚═╝   ║
║                                                                              ║
║                    G E N E R A T O R                                         ║
║                                                                              ║
║  Uncover the truth. Connect the dots. Trust no one.                          ║
║                                                                              ║
╚══════════════════════════════════════════════════════════════════════════════╝
"""
    print(f"{Colors.CYAN}{header}{Colors.ENDC}")


def print_help():
    """Print available commands.
    
    Displays a formatted table of all available console commands
    and their usage instructions.
    """
    help_text = """
┌─────────────────────────────────────────────────────────────────┐
│                      AVAILABLE COMMANDS                          │
├─────────────────────────────────────────────────────────────────┤
│  new <topic>       - Start a new conspiracy about <topic>       │
│  expand            - Expand the timeline with new events        │
│  twist             - Add a major plot twist                     │
│  character [name]  - Introduce a new character                  │
│  event <type>      - Add an event (revelation, betrayal, etc.)  │
│  summary           - View current conspiracy summary            │
│  narrative         - View the full narrative                    │
│  map               - View ASCII conspiracy map                  │
│  characters        - List all characters                        │
│  timeline          - View the timeline                          │
│  save <filename>   - Save the current conspiracy                │
│  load <filename>   - Load a saved conspiracy                    │
│  list              - List saved conspiracies                    │
│  help              - Show this help message                     │
│  clear             - Clear the screen                           │
│  quit / exit       - Exit the program                           │
├─────────────────────────────────────────────────────────────────┤
│  EVENT TYPES: revelation, betrayal, meeting, assassination,     │
│               cover_up, discovery, escape, recruitment, sabotage│
└─────────────────────────────────────────────────────────────────┘
"""
    print(f"{Colors.GREEN}{help_text}{Colors.ENDC}")


def print_narrative(text: str):
    """Print narrative text with styling.
    
    Args:
        text: The narrative text to display.
    """
    print(f"\n{Colors.YELLOW}{'─' * 60}{Colors.ENDC}")
    print(f"{Colors.BOLD}{text}{Colors.ENDC}")
    print(f"{Colors.YELLOW}{'─' * 60}{Colors.ENDC}\n")


def print_info(text: str):
    """Print informational message.
    
    Args:
        text: The informational message to display.
    """
    print(f"{Colors.CYAN}ℹ {text}{Colors.ENDC}")


def print_success(text: str):
    """Print success message.
    
    Args:
        text: The success message to display.
    """
    print(f"{Colors.GREEN}✓ {text}{Colors.ENDC}")


def print_error(text: str):
    """Print error message.
    
    Args:
        text: The error message to display.
    """
    print(f"{Colors.RED}✗ {text}{Colors.ENDC}")


def print_warning(text: str):
    """Print warning message.
    
    Args:
        text: The warning message to display.
    """
    print(f"{Colors.YELLOW}⚠ {text}{Colors.ENDC}")


class ConsoleApp:
    """
    Console application for the Conspiracy Generator.
    
    Provides an interactive text-based interface for generating
    and exploring conspiracy narratives.
    """

    def __init__(self):
        """Initialize the console application."""
        self.generator = ConspiracyGenerator()
        self.running = True
        self.has_active_conspiracy = False

    def run(self):
        """Run the main application loop.
        
        Starts the interactive console session, displaying the header
        and processing user commands until the user exits.
        """
        clear_screen()
        print_header()
        print_info("Welcome to the Conspiracy Generator!")
        print_info("Type 'help' for available commands or 'new <topic>' to begin.")
        print()

        while self.running:
            try:
                # Get user input
                prompt = f"{Colors.BOLD}conspiracy>{Colors.ENDC} "
                user_input = input(prompt).strip()
                
                if not user_input:
                    continue
                
                # Parse and execute command
                self.process_command(user_input)
                
            except KeyboardInterrupt:
                print("\n")
                print_warning("Use 'quit' to exit properly.")
            except EOFError:
                self.running = False
                print("\nGoodbye!")

    def process_command(self, user_input: str):
        """
        Process a user command.
        
        Args:
            user_input: The raw user input.
        """
        parts = user_input.split(maxsplit=1)
        command = parts[0].lower()
        args = parts[1] if len(parts) > 1 else ""

        # Command dispatch
        commands = {
            "new": self.cmd_new,
            "expand": self.cmd_expand,
            "twist": self.cmd_twist,
            "character": self.cmd_character,
            "event": self.cmd_event,
            "summary": self.cmd_summary,
            "narrative": self.cmd_narrative,
            "map": self.cmd_map,
            "characters": self.cmd_characters,
            "timeline": self.cmd_timeline,
            "save": self.cmd_save,
            "load": self.cmd_load,
            "list": self.cmd_list,
            "help": lambda _: print_help(),
            "clear": lambda _: clear_screen(),
            "quit": self.cmd_quit,
            "exit": self.cmd_quit,
        }

        if command in commands:
            commands[command](args)
        else:
            print_error(f"Unknown command: {command}")
            print_info("Type 'help' for available commands.")

    def require_active_conspiracy(self) -> bool:
        """
        Check if there's an active conspiracy.
        
        Returns:
            True if conspiracy is active, False otherwise.
        """
        if not self.has_active_conspiracy:
            print_error("No active conspiracy. Start one with 'new <topic>'")
            return False
        return True

    def cmd_new(self, args: str):
        """Start a new conspiracy.
        
        Args:
            args: The topic for the new conspiracy.
        """
        if not args:
            print_error("Please provide a topic. Example: new moon landing")
            return
        
        print_info(f"Generating conspiracy about: {args}")
        print()
        
        narrative = self.generator.start_new_conspiracy(args)
        self.has_active_conspiracy = True
        
        print_narrative(narrative)
        print_success("Conspiracy initialized. The truth awaits...")

    def cmd_expand(self, args: str):
        """Expand the timeline.
        
        Args:
            args: Direction to expand ('past' or 'future'). Defaults to 'past'.
        """
        if not self.require_active_conspiracy():
            return
        
        direction = args.lower() if args else "past"
        if direction not in ["past", "future"]:
            direction = "past"
        
        print_info(f"Expanding timeline into the {direction}...")
        print()
        
        expansion = self.generator.expand_timeline(direction)
        print_narrative(expansion)
        print_success("Timeline expanded. New connections revealed...")

    def cmd_twist(self, args: str):
        """Add a plot twist.
        
        Args:
            args: Unused argument (kept for command interface consistency).
        """
        if not self.require_active_conspiracy():
            return
        
        print_info("Generating plot twist...")
        print()
        
        twist = self.generator.add_twist()
        print_narrative(twist)
        print_success("PLOT TWIST! Nothing is as it seems...")

    def cmd_character(self, args: str):
        """Introduce a new character.
        
        Args:
            args: Optional name for the new character.
        """
        if not self.require_active_conspiracy():
            return
        
        name = args if args else None
        character = self.generator.introduce_character(name=name)
        
        print()
        print_success(f"New character introduced: {character.name}")
        print(f"\n{character.backstory}")
        print()

    def cmd_event(self, args: str):
        """Add an event.
        
        Args:
            args: Event type (e.g., 'revelation', 'betrayal'). Defaults to 'revelation'.
        """
        if not self.require_active_conspiracy():
            return
        
        # Parse event type
        event_type_str = args.lower().replace(" ", "_") if args else "revelation"
        
        try:
            event_type = EventType(event_type_str)
        except ValueError:
            print_error(f"Unknown event type: {args}")
            print_info("Valid types: revelation, betrayal, meeting, assassination, "
                      "cover_up, discovery, escape, recruitment, sabotage, twist")
            return
        
        event = self.generator.add_event(event_type)
        print()
        print_narrative(event.description)
        print_success(f"Event added: {event.title}")

    def cmd_summary(self, args: str):
        """Show conspiracy summary.
        
        Args:
            args: Unused argument (kept for command interface consistency).
        """
        if not self.require_active_conspiracy():
            return
        
        summary = self.generator.get_summary()
        print(f"\n{Colors.CYAN}{summary}{Colors.ENDC}\n")

    def cmd_narrative(self, args: str):
        """Show full narrative.
        
        Args:
            args: Unused argument (kept for command interface consistency).
        """
        if not self.require_active_conspiracy():
            return
        
        narrative = self.generator.get_full_narrative()
        print_narrative(narrative)

    def cmd_map(self, args: str):
        """Show ASCII conspiracy map.
        
        Args:
            args: Unused argument (kept for command interface consistency).
        """
        if not self.require_active_conspiracy():
            return
        
        visualization = self.generator.visualize()
        print(f"\n{Colors.GREEN}{visualization}{Colors.ENDC}\n")

    def cmd_characters(self, args: str):
        """List all characters.
        
        Args:
            args: Unused argument (kept for command interface consistency).
        """
        if not self.require_active_conspiracy():
            return
        
        characters = self.generator.characters.get_all_characters()
        
        if not characters:
            print_info("No characters yet.")
            return
        
        visualization = ASCIIVisualizer.visualize_character_map(characters)
        print(f"\n{Colors.CYAN}{visualization}{Colors.ENDC}\n")

    def cmd_timeline(self, args: str):
        """Show the timeline.
        
        Args:
            args: Unused argument (kept for command interface consistency).
        """
        if not self.require_active_conspiracy():
            return
        
        timeline = self.generator.graph.get_main_timeline()
        if not timeline:
            print_info("No timeline events yet.")
            return
        
        visualization = ASCIIVisualizer.visualize_timeline(timeline)
        print(f"\n{Colors.GREEN}{visualization}{Colors.ENDC}\n")

    def cmd_save(self, args: str):
        """Save the conspiracy.
        
        Args:
            args: Filename to save to. Defaults to 'conspiracy.json'.
        """
        if not self.require_active_conspiracy():
            return
        
        filename = args if args else "conspiracy.json"
        if not filename.endswith(".json"):
            filename += ".json"
        
        filepath = os.path.join("saves", filename)
        
        if self.generator.save(filepath):
            print_success(f"Conspiracy saved to {filepath}")
        else:
            print_error("Failed to save conspiracy.")

    def cmd_load(self, args: str):
        """Load a conspiracy.
        
        Args:
            args: Filename to load from.
        """
        if not args:
            print_error("Please provide a filename. Example: load conspiracy.json")
            return
        
        filename = args
        if not filename.endswith(".json"):
            filename += ".json"
        
        filepath = os.path.join("saves", filename)
        
        if self.generator.load(filepath):
            self.has_active_conspiracy = True
            print_success(f"Conspiracy loaded from {filepath}")
            self.cmd_summary("")
        else:
            print_error(f"Failed to load conspiracy from {filepath}")

    def cmd_list(self, args: str):
        """List saved conspiracies.
        
        Args:
            args: Unused argument (kept for command interface consistency).
        """
        files = list_saved_conspiracies()
        
        if not files:
            print_info("No saved conspiracies found.")
            return
        
        print("\nSaved conspiracies:")
        for f in files:
            print(f"  - {os.path.basename(f)}")
        print()

    def cmd_quit(self, args: str):
        """Exit the application.
        
        Args:
            args: Unused argument (kept for command interface consistency).
        """
        print()
        print_info("The truth will wait for another day...")
        print("Goodbye!")
        self.running = False


def main():
    """Main entry point for the console application.
    
    Creates and runs the ConsoleApp instance to start the interactive
    conspiracy generator session.
    """
    app = ConsoleApp()
    app.run()


if __name__ == "__main__":
    main()

"""
Utility module for the Conspiracy Generator.

This module provides helper functions for randomization, history tracking,
saving/loading conspiracy threads, and ASCII visualization.
"""

import json
import os
import random
from typing import Dict, List, Optional, Any
from pathlib import Path
from datetime import datetime

from .character import Character, CharacterRegistry, Allegiance, Motivation
from .story_node import StoryNode, Timeline, ConspiracyGraph, EventType, ConnectionType


# Predefined pools for random generation
FIRST_NAMES = [
    "Victor", "Helena", "Marcus", "Elena", "Sebastian", "Natasha",
    "Alexander", "Isabella", "Dmitri", "Sophia", "Maximilian", "Aurora",
    "Nikolai", "Valentina", "Constantine", "Anastasia", "Theodore", "Celeste"
]

LAST_NAMES = [
    "Blackwood", "Thornton", "Vance", "Sterling", "Cross", "Winter",
    "Ashford", "Ravensdale", "Grimaldi", "Frost", "Nightingale", "Stone",
    "Hawthorne", "Crane", "Shadow", "Darkholm", "Cipher", "Everett"
]

ROLES = [
    "informant", "mastermind", "double agent", "assassin", "whistleblower",
    "handler", "analyst", "operative", "sleeper agent", "puppet master",
    "enforcer", "cryptographer", "scientist", "politician", "journalist"
]

TRAITS = [
    "cunning", "paranoid", "charismatic", "ruthless", "brilliant",
    "mysterious", "calculating", "desperate", "idealistic", "pragmatic",
    "obsessive", "secretive", "manipulative", "loyal", "treacherous"
]

LOCATIONS = [
    "abandoned warehouse", "underground bunker", "Swiss bank vault",
    "secret laboratory", "embassy", "offshore platform", "monastery",
    "penthouse suite", "catacombs", "remote island", "nuclear facility",
    "private jet", "submarine", "safe house", "encrypted server room"
]

EVENT_DESCRIPTIONS = {
    EventType.REVELATION: [
        "A hidden document surfaces revealing the truth about",
        "An encrypted message is decoded, exposing",
        "A dying confession reveals the shocking reality of"
    ],
    EventType.BETRAYAL: [
        "A trusted ally reveals their true allegiance by",
        "Years of loyalty crumble as",
        "The ultimate betrayal unfolds when"
    ],
    EventType.MEETING: [
        "A clandestine meeting takes place to discuss",
        "Key players converge in secret to plan",
        "Under cover of darkness, conspirators gather regarding"
    ],
    EventType.ASSASSINATION: [
        "A carefully planned elimination removes",
        "The target is silenced before they can reveal",
        "A professional hit erases all traces of"
    ],
    EventType.COVER_UP: [
        "Evidence is systematically destroyed concerning",
        "A massive cover-up operation begins to hide",
        "All witnesses are silenced regarding"
    ],
    EventType.DISCOVERY: [
        "An unexpected discovery changes everything about",
        "A hidden truth comes to light concerning",
        "Investigation reveals a startling connection to"
    ],
    EventType.ESCAPE: [
        "A daring escape is made from",
        "Against all odds, freedom is achieved from",
        "The impossible escape succeeds, leaving behind"
    ],
    EventType.RECRUITMENT: [
        "A new asset is brought into the fold for",
        "Recruitment begins for the next phase of",
        "A valuable ally is convinced to join regarding"
    ],
    EventType.SABOTAGE: [
        "Critical infrastructure is compromised affecting",
        "Sabotage cripples the operation known as",
        "A mole within destroys plans for"
    ],
    EventType.TWIST: [
        "Everything believed to be true is turned upside down when",
        "A shocking revelation changes the entire narrative of",
        "Nothing is as it seems as the truth emerges about"
    ]
}


def generate_random_name() -> str:
    """Generate a random full name for a character.

    Returns:
        str: A randomly generated full name combining a first and last name.
    """
    return f"{random.choice(FIRST_NAMES)} {random.choice(LAST_NAMES)}"


def generate_random_role() -> str:
    """Generate a random role for a character.

    Returns:
        str: A randomly selected role from the predefined ROLES list.
    """
    return random.choice(ROLES)


def generate_random_traits(count: int = 3) -> List[str]:
    """Generate random traits for a character.

    Args:
        count: Number of traits to generate. Defaults to 3.

    Returns:
        List[str]: List of randomly selected unique traits.
    """
    return random.sample(TRAITS, min(count, len(TRAITS)))


def generate_random_location() -> str:
    """Generate a random location for an event.

    Returns:
        str: A randomly selected location from the predefined LOCATIONS list.
    """
    return random.choice(LOCATIONS)


def generate_random_character(timeline_index: int = 0) -> Character:
    """Generate a complete random character.

    Args:
        timeline_index: The timeline index when character is introduced. Defaults to 0.

    Returns:
        Character: A randomly generated Character instance with random name,
            role, traits, motivation, and allegiance.
    """
    return Character(
        name=generate_random_name(),
        role=generate_random_role(),
        traits=generate_random_traits(),
        motivation=random.choice(list(Motivation)),
        allegiance=random.choice(list(Allegiance)),
        introduction_timeline=timeline_index
    )


def generate_event_description(event_type: EventType, topic: str) -> str:
    """Generate a description for an event based on its type and topic.

    Args:
        event_type: The type of event (e.g., REVELATION, BETRAYAL).
        topic: The topic or subject of the conspiracy.

    Returns:
        str: A generated event description combining a template with the topic.
    """
    templates = EVENT_DESCRIPTIONS.get(event_type, EVENT_DESCRIPTIONS[EventType.REVELATION])
    template = random.choice(templates)
    return f"{template} {topic}."


def save_conspiracy(
    graph: ConspiracyGraph,
    characters: CharacterRegistry,
    filepath: str
) -> bool:
    """Save a conspiracy to a JSON file.

    Args:
        graph: The conspiracy graph to save.
        characters: The character registry to save.
        filepath: Path to save the file.

    Returns:
        bool: True if saved successfully, False otherwise.
    """
    try:
        data = {
            "version": "1.0",
            "saved_at": datetime.now().isoformat(),
            "conspiracy": graph.to_dict(),
            "characters": characters.to_list()
        }
        
        # Ensure directory exists
        Path(filepath).parent.mkdir(parents=True, exist_ok=True)
        
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
        return True
    except (IOError, OSError) as e:
        print(f"Error saving conspiracy: {e}")
        return False


def load_conspiracy(filepath: str) -> Optional[Dict[str, Any]]:
    """Load a conspiracy from a JSON file.

    Args:
        filepath: Path to the saved file.

    Returns:
        Optional[Dict[str, Any]]: Dictionary containing the conspiracy graph,
            characters, saved_at timestamp, and version. Returns None if loading fails.
    """
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            data = json.load(f)
        
        graph = ConspiracyGraph.from_dict(data["conspiracy"])
        registry = CharacterRegistry()
        registry.from_list(data["characters"])
        
        return {
            "graph": graph,
            "characters": registry,
            "saved_at": data.get("saved_at"),
            "version": data.get("version")
        }
    except (IOError, OSError, json.JSONDecodeError, KeyError) as e:
        print(f"Error loading conspiracy: {e}")
        return None


def list_saved_conspiracies(directory: str = "saves") -> List[str]:
    """List all saved conspiracy files in a directory.

    Args:
        directory: Directory to search for saved files. Defaults to "saves".

    Returns:
        List[str]: List of file paths to JSON conspiracy files.
    """
    try:
        path = Path(directory)
        if not path.exists():
            return []
        return [str(f) for f in path.glob("*.json")]
    except (IOError, OSError):
        return []


class HistoryTracker:
    """
    Tracks the history of actions and changes in a conspiracy narrative.
    
    Allows for undo/redo functionality and viewing action history.
    """

    def __init__(self, max_history: int = 100):
        """Initialize the history tracker.

        Args:
            max_history: Maximum number of history entries to keep. Defaults to 100.
        """
        self._history: List[Dict[str, Any]] = []
        self._redo_stack: List[Dict[str, Any]] = []
        self._max_history = max_history

    def record(
        self,
        action: str,
        data: Dict[str, Any],
        description: str = ""
    ) -> None:
        """Record an action in history.

        Args:
            action: Type of action (e.g., "add_character", "add_node").
            data: Data associated with the action.
            description: Human-readable description of the action. Defaults to "".
        """
        entry = {
            "action": action,
            "data": data,
            "description": description,
            "timestamp": datetime.now().isoformat()
        }
        self._history.append(entry)
        
        # Clear redo stack when new action is recorded
        self._redo_stack.clear()
        
        # Trim history if needed
        if len(self._history) > self._max_history:
            self._history = self._history[-self._max_history:]

    def get_last(self) -> Optional[Dict[str, Any]]:
        """Get the last recorded action.

        Returns:
            Optional[Dict[str, Any]]: The last action entry, or None if history is empty.
        """
        return self._history[-1] if self._history else None

    def get_history(self, count: int = 10) -> List[Dict[str, Any]]:
        """Get recent history entries.

        Args:
            count: Number of entries to return. Defaults to 10.

        Returns:
            List[Dict[str, Any]]: List of recent history entries.
        """
        return self._history[-count:]

    def can_undo(self) -> bool:
        """Check if undo is possible.

        Returns:
            bool: True if there's history to undo, False otherwise.
        """
        return len(self._history) > 0

    def can_redo(self) -> bool:
        """Check if redo is possible.

        Returns:
            bool: True if there are entries in redo stack, False otherwise.
        """
        return len(self._redo_stack) > 0

    def pop_for_undo(self) -> Optional[Dict[str, Any]]:
        """Pop the last action for undo operation.

        Returns:
            Optional[Dict[str, Any]]: The action to undo, or None if history is empty.
        """
        if self._history:
            entry = self._history.pop()
            self._redo_stack.append(entry)
            return entry
        return None

    def pop_for_redo(self) -> Optional[Dict[str, Any]]:
        """Pop from redo stack for redo operation.

        Returns:
            Optional[Dict[str, Any]]: The action to redo, or None if redo stack is empty.
        """
        if self._redo_stack:
            entry = self._redo_stack.pop()
            self._history.append(entry)
            return entry
        return None

    def clear(self) -> None:
        """Clear all history and redo stack."""
        self._history.clear()
        self._redo_stack.clear()

    def count(self) -> int:
        """Get the number of history entries.

        Returns:
            int: Number of entries in history.
        """
        return len(self._history)


class ASCIIVisualizer:
    """
    Generates ASCII art visualizations of conspiracy narratives.
    
    Creates text-based maps showing characters, events, relationships,
    and timelines for display in the console.
    """

    # Box drawing characters for visual appeal
    HORIZONTAL = "─"
    VERTICAL = "│"
    TOP_LEFT = "┌"
    TOP_RIGHT = "┐"
    BOTTOM_LEFT = "└"
    BOTTOM_RIGHT = "┘"
    T_DOWN = "┬"
    T_UP = "┴"
    T_RIGHT = "├"
    T_LEFT = "┤"
    CROSS = "┼"
    ARROW_RIGHT = "→"
    ARROW_LEFT = "←"
    ARROW_DOWN = "↓"
    ARROW_UP = "↑"
    BULLET = "●"
    HOLLOW_BULLET = "○"
    STAR = "★"

    @staticmethod
    def create_box(title: str, content: List[str], width: int = 40) -> str:
        """Create a box with title and content.

        Args:
            title: Title to display in the box header.
            content: List of content lines.
            width: Width of the box. Defaults to 40.

        Returns:
            str: ASCII box as a string with borders and formatted content.
        """
        v = ASCIIVisualizer
        
        # Calculate actual width needed
        actual_width = max(
            len(title) + 4,
            max((len(line) for line in content), default=0) + 4,
            width
        )
        
        lines = []
        
        # Top border with title
        title_line = f"{v.TOP_LEFT}{v.HORIZONTAL} {title} "
        title_line += v.HORIZONTAL * (actual_width - len(title_line) - 1)
        title_line += v.TOP_RIGHT
        lines.append(title_line)
        
        # Content lines
        for line in content:
            padded = line.ljust(actual_width - 4)
            lines.append(f"{v.VERTICAL} {padded} {v.VERTICAL}")
        
        # Bottom border
        lines.append(
            f"{v.BOTTOM_LEFT}{v.HORIZONTAL * (actual_width - 2)}{v.BOTTOM_RIGHT}"
        )
        
        return "\n".join(lines)

    @staticmethod
    def visualize_timeline(timeline: Timeline, max_nodes: int = 10) -> str:
        """Create an ASCII visualization of a timeline.

        Args:
            timeline: The timeline to visualize.
            max_nodes: Maximum number of nodes to show. Defaults to 10.

        Returns:
            str: ASCII timeline visualization with events and connections.
        """
        v = ASCIIVisualizer
        
        if not timeline.nodes:
            return f"  {v.BULLET} No events in timeline"
        
        lines = []
        lines.append(f"\n{'=' * 50}")
        lines.append(f"  TIMELINE: {timeline.name}")
        lines.append(f"{'=' * 50}")
        
        nodes_to_show = timeline.nodes[:max_nodes]
        
        for i, node in enumerate(nodes_to_show):
            # Node marker
            if node.is_twist:
                marker = f"{v.STAR}"
            elif node.is_revealed:
                marker = v.BULLET
            else:
                marker = v.HOLLOW_BULLET
            
            # Connection line
            if i < len(nodes_to_show) - 1:
                connector = f"  {v.VERTICAL}"
            else:
                connector = ""
            
            # Event type indicator
            type_indicator = node.event_type.value[:3].upper()
            
            lines.append(f"  {marker} [{type_indicator}] {node.title}")
            lines.append(f"  {v.VERTICAL}    └─ {node.location}")
            if connector:
                lines.append(connector)
                lines.append(f"  {v.ARROW_DOWN}")
        
        if len(timeline.nodes) > max_nodes:
            remaining = len(timeline.nodes) - max_nodes
            lines.append(f"\n  ... and {remaining} more events")
        
        return "\n".join(lines)

    @staticmethod
    def visualize_character_map(
        characters: List[Character],
        max_chars: int = 6
    ) -> str:
        """Create an ASCII visualization of characters.

        Args:
            characters: List of characters to visualize.
            max_chars: Maximum number of characters to show. Defaults to 6.

        Returns:
            str: ASCII character map showing dossiers for each character.
        """
        v = ASCIIVisualizer
        
        if not characters:
            return "  No characters in the conspiracy"
        
        chars_to_show = characters[:max_chars]
        
        lines = []
        lines.append(f"\n{'=' * 50}")
        lines.append("  CHARACTER DOSSIERS")
        lines.append(f"{'=' * 50}")
        
        for char in chars_to_show:
            status = "●" if char.is_alive else "✗"
            allegiance = char.allegiance.value[:8].upper()
            
            lines.append(f"\n  {status} {char.name}")
            lines.append(f"  {v.VERTICAL} Role: {char.role}")
            lines.append(f"  {v.VERTICAL} Allegiance: {allegiance}")
            lines.append(f"  {v.VERTICAL} Motivation: {char.motivation.value}")
            if char.traits:
                traits = ", ".join(char.traits[:3])
                lines.append(f"  {v.VERTICAL} Traits: {traits}")
            lines.append(f"  {v.BOTTOM_LEFT}{v.HORIZONTAL * 30}")
        
        if len(characters) > max_chars:
            remaining = len(characters) - max_chars
            lines.append(f"\n  ... and {remaining} more characters")
        
        return "\n".join(lines)

    @staticmethod
    def visualize_conspiracy_map(
        graph: ConspiracyGraph,
        characters: CharacterRegistry
    ) -> str:
        """Create a comprehensive ASCII map of the entire conspiracy.

        Args:
            graph: The conspiracy graph containing timelines and events.
            characters: The character registry with all characters.

        Returns:
            str: ASCII conspiracy map including statistics, timeline,
                characters, and connections.
        """
        v = ASCIIVisualizer
        
        lines = []
        
        # Header
        header = f"""
╔══════════════════════════════════════════════════════════════╗
║                    CONSPIRACY MAP                            ║
║                    {graph.title[:40]:<40} ║
╚══════════════════════════════════════════════════════════════╝
"""
        lines.append(header)
        
        # Statistics
        total_nodes = len(graph.get_all_nodes())
        total_chars = characters.count()
        total_twists = sum(
            len(t.get_twists()) for t in graph.timelines.values()
        )
        
        stats_content = [
            f"Timelines: {len(graph.timelines)}",
            f"Events: {total_nodes}",
            f"Characters: {total_chars}",
            f"Plot Twists: {total_twists}"
        ]
        lines.append(v.create_box("STATISTICS", stats_content, 30))
        
        # Main timeline
        main_timeline = graph.get_main_timeline()
        if main_timeline:
            lines.append(v.visualize_timeline(main_timeline))
        
        # Characters
        all_chars = characters.get_all_characters()
        if all_chars:
            lines.append(v.visualize_character_map(all_chars))
        
        # Connections summary
        if total_nodes > 0:
            lines.append(f"\n{'=' * 50}")
            lines.append("  CONNECTIONS")
            lines.append(f"{'=' * 50}")
            
            all_nodes = graph.get_all_nodes()
            for node in all_nodes[:5]:
                if node.connections:
                    lines.append(f"\n  {node.title}")
                    for conn_id, conn_type in list(node.connections.items())[:3]:
                        target = graph.find_node(conn_id)
                        if target:
                            arrow = v.ARROW_RIGHT
                            lines.append(
                                f"    {arrow} [{conn_type.value}] {target.title}"
                            )
        
        return "\n".join(lines)

    @staticmethod
    def visualize_relationship_web(
        characters: List[Character],
        max_relations: int = 10
    ) -> str:
        """Create an ASCII visualization of character relationships.

        Args:
            characters: List of characters to include in the visualization.
            max_relations: Maximum relationships to show. Defaults to 10.

        Returns:
            str: ASCII relationship web showing connections between characters.
        """
        v = ASCIIVisualizer
        
        lines = []
        lines.append(f"\n{'=' * 50}")
        lines.append("  RELATIONSHIP WEB")
        lines.append(f"{'=' * 50}")
        
        # Create a mapping of character IDs to names
        id_to_name = {c.id: c.name for c in characters}
        
        count = 0
        for char in characters:
            if char.relationships and count < max_relations:
                for rel_id, rel_desc in char.relationships.items():
                    if count >= max_relations:
                        break
                    target_name = id_to_name.get(rel_id, "Unknown")
                    lines.append(f"\n  {char.name}")
                    lines.append(f"    {v.ARROW_RIGHT} {rel_desc}")
                    lines.append(f"       {v.VERTICAL}")
                    lines.append(f"       {v.BOTTOM_LEFT}{v.HORIZONTAL}> {target_name}")
                    count += 1
        
        if count == 0:
            lines.append("\n  No relationships established yet")
        
        return "\n".join(lines)

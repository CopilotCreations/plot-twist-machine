"""
Conspiracy Generator module.

This module provides the main generator logic that integrates with an LLM
for generating elaborate, twist-filled conspiracy narratives.
"""

import os
import random
from typing import Dict, List, Optional, Any
from abc import ABC, abstractmethod

from .character import Character, CharacterRegistry, Allegiance, Motivation
from .story_node import (
    StoryNode, Timeline, ConspiracyGraph,
    EventType, ConnectionType
)
from .utils import (
    generate_random_character, generate_random_location,
    generate_event_description, generate_random_name,
    generate_random_role, generate_random_traits,
    HistoryTracker, ASCIIVisualizer
)


class LLMProvider(ABC):
    """
    Abstract base class for LLM providers.
    
    Implementations should provide methods for generating conspiracy narratives,
    character descriptions, and plot twists.
    """

    @abstractmethod
    def generate_narrative(
        self,
        topic: str,
        context: Dict[str, Any],
        max_tokens: int = 500
    ) -> str:
        """
        Generate a narrative based on the topic and context.
        
        Args:
            topic: The main topic or theme.
            context: Additional context including characters, events, etc.
            max_tokens: Maximum tokens for the response.
            
        Returns:
            Generated narrative text.
        """
        pass

    @abstractmethod
    def generate_character_description(
        self,
        character: Character,
        role_context: str
    ) -> str:
        """
        Generate a detailed description for a character.
        
        Args:
            character: The character to describe.
            role_context: Context about the character's role.
            
        Returns:
            Generated character description.
        """
        pass

    @abstractmethod
    def generate_twist(
        self,
        current_narrative: str,
        characters: List[Character]
    ) -> str:
        """
        Generate a plot twist for the current narrative.
        
        Args:
            current_narrative: The current state of the narrative.
            characters: Characters involved in the conspiracy.
            
        Returns:
            Generated plot twist.
        """
        pass

    @abstractmethod
    def rewrite_narrative(
        self,
        original: str,
        new_element: str,
        context: Dict[str, Any]
    ) -> str:
        """
        Rewrite a narrative to incorporate new elements.
        
        Args:
            original: The original narrative.
            new_element: New element to incorporate.
            context: Additional context.
            
        Returns:
            Rewritten narrative.
        """
        pass


class MockLLMProvider(LLMProvider):
    """
    Mock LLM provider for testing and demonstration purposes.
    
    Generates plausible conspiracy narratives using templates and randomization.
    This allows the application to function without an actual LLM API.
    """

    # Templates for generating narratives
    NARRATIVE_TEMPLATES = [
        "In the shadows of {location}, a secret meeting took place that would change everything. "
        "{character1} had discovered evidence linking {topic} to a much larger conspiracy. "
        "The documents revealed a network spanning decades, with tentacles reaching into the highest "
        "levels of power. But someone was watching. Someone who knew the truth would destroy everything "
        "they had built.",
        
        "The trail led {character1} to an abandoned {location}. Inside, encrypted files detailed "
        "a systematic cover-up regarding {topic}. Each page revealed another layer of deception. "
        "The conspiracy ran deeper than anyone could have imagined, connecting seemingly unrelated "
        "events across multiple timelines. And at the center of it all: a shadowy figure pulling strings.",
        
        "Nobody believed {character1} when they first raised concerns about {topic}. But the "
        "evidence was undeniable. Hidden cameras. Forged documents. Manufactured witnesses. "
        "Someone had gone to extraordinary lengths to bury the truth. The question wasn't "
        "what they were hiding—it was why they were so desperate to keep it hidden."
    ]

    TWIST_TEMPLATES = [
        "But what no one knew was that {character} had been playing everyone from the start. "
        "Their apparent loyalty was a facade, masking a deeper agenda tied to {topic}. "
        "The betrayal would shake the very foundation of everything.",
        
        "The documents were fake—planted to lead investigators away from the real truth. "
        "The actual conspiracy regarding {topic} was far more sinister, involving {character} "
        "in ways no one could have predicted.",
        
        "It was then that {character} revealed the shocking truth: they had died years ago. "
        "The person everyone thought they knew was an imposter, part of an elaborate scheme "
        "connected to {topic}. Nothing was as it seemed.",
        
        "The evidence pointed to {topic}, but that was just the surface. {character} uncovered "
        "that this was merely a distraction from a much larger operation—one that threatened "
        "everything humanity believed about reality itself."
    ]

    CHARACTER_TEMPLATES = [
        "{name} emerged from the shadows of the intelligence community. A {role} with connections "
        "spanning multiple agencies, their true allegiances remained a mystery. {traits}. "
        "Their motivation: {motivation}.",
        
        "Known only by their codename, {name} operated in the gray zones between nations. "
        "As a {role}, they had access to secrets that could topple governments. {traits}. "
        "What drove them was simple: {motivation}.",
        
        "{name} had spent decades cultivating the perfect cover. To the world, they were "
        "just another {role}. But behind closed doors, they orchestrated events that "
        "would reshape history. {traits}. Their obsession: {motivation}."
    ]

    EXPANSION_TEMPLATES = [
        "The timeline expanded to reveal events from {years} years ago. {character} had been "
        "involved even then, laying the groundwork for what was to come. In {location}, "
        "a meeting took place that would set everything in motion. The connections were "
        "becoming clear now—{topic} was just the tip of the iceberg.",
        
        "New evidence emerged linking {topic} to events in {location}. {character} had "
        "discovered records showing a pattern spanning {years} years. Each piece of the "
        "puzzle revealed a larger design, a conspiracy so vast that its architects "
        "must have planned for generations.",
        
        "The investigation led to {location}, where {character} uncovered documents "
        "predating {years} years. The conspiracy around {topic} wasn't new—it was ancient, "
        "passed down through secret societies and hidden in plain sight. The implications "
        "were staggering."
    ]

    def generate_narrative(
        self,
        topic: str,
        context: Dict[str, Any],
        max_tokens: int = 500
    ) -> str:
        """
        Generate a narrative using templates and context.
        
        Args:
            topic: The main topic.
            context: Context including characters and events.
            max_tokens: Ignored in mock implementation.
            
        Returns:
            Generated narrative.
        """
        template = random.choice(self.NARRATIVE_TEMPLATES)
        
        # Get character name from context or generate one
        characters = context.get("characters", [])
        char_name = characters[0].name if characters else generate_random_name()
        
        location = context.get("location", generate_random_location())
        
        narrative = template.format(
            topic=topic,
            character1=char_name,
            location=location
        )
        
        return narrative

    def generate_character_description(
        self,
        character: Character,
        role_context: str
    ) -> str:
        """
        Generate a character description using templates.
        
        Args:
            character: The character to describe.
            role_context: Context about the character's role.
            
        Returns:
            Generated description.
        """
        template = random.choice(self.CHARACTER_TEMPLATES)
        
        traits_text = "Known for being " + ", ".join(character.traits) if character.traits else ""
        
        description = template.format(
            name=character.name,
            role=character.role,
            traits=traits_text,
            motivation=character.motivation.value
        )
        
        if role_context:
            description += f" Their involvement in {role_context} would prove crucial."
        
        return description

    def generate_twist(
        self,
        current_narrative: str,
        characters: List[Character]
    ) -> str:
        """
        Generate a plot twist using templates.
        
        Args:
            current_narrative: The current narrative (used for context).
            characters: Characters to potentially involve.
            
        Returns:
            Generated twist narrative.
        """
        template = random.choice(self.TWIST_TEMPLATES)
        
        # Pick a character for the twist
        if characters:
            char = random.choice(characters)
            char_name = char.name
        else:
            char_name = generate_random_name()
        
        # Extract topic from narrative or use generic
        topic = "the conspiracy" if not current_narrative else "these events"
        
        twist = template.format(
            character=char_name,
            topic=topic
        )
        
        return twist

    def rewrite_narrative(
        self,
        original: str,
        new_element: str,
        context: Dict[str, Any]
    ) -> str:
        """
        Rewrite narrative by appending new context.
        
        Args:
            original: Original narrative.
            new_element: New element to add.
            context: Additional context.
            
        Returns:
            Updated narrative.
        """
        transition_phrases = [
            "\n\nBut this new revelation changed everything. ",
            "\n\nThe discovery of this new element rewrote the entire narrative. ",
            "\n\nWith this new information, the conspiracy took on a different shape. ",
            "\n\nNothing could have prepared them for what came next. "
        ]
        
        transition = random.choice(transition_phrases)
        rewritten = original + transition + new_element
        
        return rewritten

    def expand_timeline(
        self,
        topic: str,
        character: Character,
        years: int = None
    ) -> str:
        """
        Generate an expanded timeline narrative.
        
        Args:
            topic: The conspiracy topic.
            character: Character involved.
            years: How many years back to go.
            
        Returns:
            Generated expansion narrative.
        """
        template = random.choice(self.EXPANSION_TEMPLATES)
        
        if years is None:
            years = random.choice([5, 10, 20, 50, 100])
        
        expansion = template.format(
            topic=topic,
            character=character.name,
            location=generate_random_location(),
            years=years
        )
        
        return expansion


class ConspiracyGenerator:
    """
    Main conspiracy generator that orchestrates narrative creation.
    
    Integrates character management, story nodes, and LLM providers
    to create dynamic, evolving conspiracy narratives.
    """

    def __init__(self, llm_provider: Optional[LLMProvider] = None):
        """
        Initialize the conspiracy generator.
        
        Args:
            llm_provider: LLM provider for text generation.
                         Uses MockLLMProvider if not specified.
        """
        self.llm = llm_provider or MockLLMProvider()
        self.characters = CharacterRegistry()
        self.graph = ConspiracyGraph("Untitled Conspiracy")
        self.history = HistoryTracker()
        self.current_topic: str = ""
        self.narrative_parts: List[str] = []

    def start_new_conspiracy(self, topic: str, title: Optional[str] = None) -> str:
        """
        Start a new conspiracy based on a topic.
        
        Args:
            topic: The main topic or theme.
            title: Optional title for the conspiracy.
            
        Returns:
            The initial narrative.
        """
        # Reset state
        self.characters = CharacterRegistry()
        self.graph = ConspiracyGraph(title or f"The {topic.title()} Conspiracy")
        self.history = HistoryTracker()
        self.current_topic = topic
        self.narrative_parts = []
        
        # Create main timeline
        main_timeline = self.graph.create_timeline(
            "Main Timeline",
            f"Primary events regarding {topic}"
        )
        
        # Generate initial character
        protagonist = self.introduce_character(
            role="investigator",
            is_protagonist=True
        )
        
        # Generate initial narrative
        context = {
            "characters": [protagonist],
            "location": generate_random_location()
        }
        
        initial_narrative = self.llm.generate_narrative(topic, context)
        self.narrative_parts.append(initial_narrative)
        
        # Create initial story node
        initial_node = StoryNode(
            title=f"The {topic.title()} Discovery",
            description=initial_narrative,
            event_type=EventType.DISCOVERY,
            character_ids=[protagonist.id],
            location=context["location"]
        )
        
        self.graph.add_node_to_timeline(initial_node)
        
        # Record in history
        self.history.record(
            "start_conspiracy",
            {"topic": topic, "title": self.graph.title},
            f"Started new conspiracy about {topic}"
        )
        
        return initial_narrative

    def introduce_character(
        self,
        name: Optional[str] = None,
        role: Optional[str] = None,
        is_protagonist: bool = False
    ) -> Character:
        """
        Introduce a new character into the conspiracy.
        
        Args:
            name: Character name (generated if not provided).
            role: Character role (generated if not provided).
            is_protagonist: Whether this is a protagonist.
            
        Returns:
            The created character.
        """
        # Get current timeline index
        main_timeline = self.graph.get_main_timeline()
        timeline_index = main_timeline.count() if main_timeline else 0
        
        # Create character
        character = generate_random_character(timeline_index)
        
        if name:
            character.name = name
        if role:
            character.role = role
        
        if is_protagonist:
            character.motivation = Motivation.TRUTH
            character.allegiance = Allegiance.INDEPENDENT
        
        # Generate backstory
        character.backstory = self.llm.generate_character_description(
            character,
            self.current_topic
        )
        
        # Add to registry
        self.characters.add_character(character)
        
        # Record in history
        self.history.record(
            "introduce_character",
            {"character_id": character.id, "name": character.name},
            f"Introduced {character.name}"
        )
        
        return character

    def expand_timeline(self, direction: str = "past") -> str:
        """
        Expand the timeline with new events.
        
        Args:
            direction: "past" or "future" expansion.
            
        Returns:
            Narrative describing the expansion.
        """
        # Get a character to involve
        characters = self.characters.get_living_characters()
        if not characters:
            character = self.introduce_character()
        else:
            character = random.choice(characters)
        
        # Generate expansion narrative
        years = random.choice([5, 10, 20, 50]) if direction == "past" else 0
        
        if isinstance(self.llm, MockLLMProvider):
            expansion = self.llm.expand_timeline(
                self.current_topic,
                character,
                years
            )
        else:
            context = {
                "characters": [character],
                "direction": direction,
                "years": years
            }
            expansion = self.llm.generate_narrative(
                f"{self.current_topic} ({direction} events)",
                context
            )
        
        self.narrative_parts.append(expansion)
        
        # Create story node for expansion
        event_type = EventType.DISCOVERY if direction == "past" else EventType.REVELATION
        
        expansion_node = StoryNode(
            title=f"Timeline Expansion: {years} Years {'Ago' if direction == 'past' else 'Later'}",
            description=expansion,
            event_type=event_type,
            character_ids=[character.id],
            location=generate_random_location()
        )
        
        main_timeline = self.graph.get_main_timeline()
        if main_timeline:
            if direction == "past":
                main_timeline.insert_node(0, expansion_node)
            else:
                main_timeline.add_node(expansion_node)
        
        # Record in history
        self.history.record(
            "expand_timeline",
            {"direction": direction, "years": years},
            f"Expanded timeline {direction} by {years} years"
        )
        
        return expansion

    def add_twist(self) -> str:
        """
        Add a plot twist to the current narrative.
        
        Returns:
            Narrative describing the twist.
        """
        # Get current narrative
        current_narrative = "\n".join(self.narrative_parts) if self.narrative_parts else ""
        
        # Get characters for the twist
        characters = self.characters.get_living_characters()
        
        # Generate twist
        twist = self.llm.generate_twist(current_narrative, characters)
        self.narrative_parts.append(twist)
        
        # Potentially change a character's allegiance
        if characters:
            twisted_char = random.choice(characters)
            new_allegiance = random.choice([
                Allegiance.DOUBLE_AGENT,
                Allegiance.SHADOW_ORGANIZATION,
                Allegiance.REBEL
            ])
            twisted_char.change_allegiance(new_allegiance)
            twisted_char.add_secret(f"True allegiance: {new_allegiance.value}")
        else:
            twisted_char = self.introduce_character(role="mysterious figure")
        
        # Create twist node
        twist_node = StoryNode(
            title="Major Plot Twist",
            description=twist,
            event_type=EventType.TWIST,
            character_ids=[twisted_char.id],
            location=generate_random_location(),
            is_twist=True
        )
        
        self.graph.add_node_to_timeline(twist_node)
        
        # Connect to previous nodes
        main_timeline = self.graph.get_main_timeline()
        if main_timeline and main_timeline.count() > 1:
            prev_node = main_timeline.nodes[-2]
            twist_node.connect_to(prev_node.id, ConnectionType.CONTRADICTS)
        
        # Record in history
        self.history.record(
            "add_twist",
            {"character_id": twisted_char.id},
            "Added major plot twist"
        )
        
        return twist

    def add_event(
        self,
        event_type: EventType,
        description: Optional[str] = None
    ) -> StoryNode:
        """
        Add a new event to the conspiracy.
        
        Args:
            event_type: Type of event to add.
            description: Optional description (generated if not provided).
            
        Returns:
            The created story node.
        """
        # Generate description if not provided
        if not description:
            description = generate_event_description(event_type, self.current_topic)
        
        # Get or create a character to involve
        characters = self.characters.get_living_characters()
        if characters:
            involved_char = random.choice(characters)
        else:
            involved_char = self.introduce_character()
        
        # Create the event node
        event_node = StoryNode(
            title=f"{event_type.value.replace('_', ' ').title()}",
            description=description,
            event_type=event_type,
            character_ids=[involved_char.id],
            location=generate_random_location()
        )
        
        self.graph.add_node_to_timeline(event_node)
        self.narrative_parts.append(description)
        
        # Record in history
        self.history.record(
            "add_event",
            {"event_type": event_type.value, "node_id": event_node.id},
            f"Added {event_type.value} event"
        )
        
        return event_node

    def add_relationship(
        self,
        char1_name: str,
        char2_name: str,
        relationship: str
    ) -> bool:
        """
        Add a relationship between two characters.
        
        Args:
            char1_name: First character's name.
            char2_name: Second character's name.
            relationship: Description of the relationship.
            
        Returns:
            True if relationship was added, False if characters not found.
        """
        char1 = self.characters.find_by_name(char1_name)
        char2 = self.characters.find_by_name(char2_name)
        
        if not char1 or not char2:
            return False
        
        char1.add_relationship(char2.id, relationship)
        char2.add_relationship(char1.id, f"Connected to {char1.name}: {relationship}")
        
        # Record in history
        self.history.record(
            "add_relationship",
            {"char1": char1_name, "char2": char2_name, "relationship": relationship},
            f"Added relationship between {char1_name} and {char2_name}"
        )
        
        return True

    def get_full_narrative(self) -> str:
        """
        Get the complete narrative so far.
        
        Returns:
            The full narrative as a string.
        """
        return "\n\n".join(self.narrative_parts)

    def get_summary(self) -> str:
        """
        Get a summary of the current conspiracy state.
        
        Returns:
            Summary string.
        """
        lines = []
        lines.append(self.graph.get_summary())
        lines.append("\n")
        lines.append(f"Topic: {self.current_topic}")
        lines.append(f"Narrative Parts: {len(self.narrative_parts)}")
        lines.append(f"History Entries: {self.history.count()}")
        
        # Character summary
        characters = self.characters.get_all_characters()
        if characters:
            lines.append(f"\nCharacters ({len(characters)}):")
            for char in characters[:5]:
                status = "alive" if char.is_alive else "deceased"
                lines.append(f"  - {char.name} ({char.role}) - {status}")
            if len(characters) > 5:
                lines.append(f"  ... and {len(characters) - 5} more")
        
        return "\n".join(lines)

    def visualize(self) -> str:
        """
        Generate ASCII visualization of the conspiracy.
        
        Returns:
            ASCII art visualization.
        """
        return ASCIIVisualizer.visualize_conspiracy_map(
            self.graph,
            self.characters
        )

    def save(self, filepath: str) -> bool:
        """
        Save the current conspiracy to a file.
        
        Args:
            filepath: Path to save to.
            
        Returns:
            True if saved successfully.
        """
        from .utils import save_conspiracy
        return save_conspiracy(self.graph, self.characters, filepath)

    def load(self, filepath: str) -> bool:
        """
        Load a conspiracy from a file.
        
        Args:
            filepath: Path to load from.
            
        Returns:
            True if loaded successfully.
        """
        from .utils import load_conspiracy
        
        result = load_conspiracy(filepath)
        if result:
            self.graph = result["graph"]
            self.characters = result["characters"]
            self.current_topic = self.graph.title
            self.narrative_parts = []
            
            # Rebuild narrative parts from nodes
            for node in self.graph.get_all_nodes():
                self.narrative_parts.append(node.description)
            
            return True
        return False

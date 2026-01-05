"""
Unit tests for the Conspiracy Generator module.

Tests cover ConspiracyGenerator class and LLM provider implementations.
"""

import pytest
import tempfile
import os
from unittest.mock import MagicMock, patch

from src.conspiracy_generator import (
    ConspiracyGenerator, MockLLMProvider, LLMProvider
)
from src.character import Character, CharacterRegistry, Allegiance, Motivation
from src.story_node import StoryNode, Timeline, ConspiracyGraph, EventType


class TestMockLLMProvider:
    """Tests for the MockLLMProvider class."""

    def test_provider_creation(self):
        """Test creating a mock LLM provider.

        Verifies that a MockLLMProvider instance can be created successfully
        and is not None.
        """
        provider = MockLLMProvider()
        assert provider is not None

    def test_generate_narrative(self):
        """Test narrative generation.

        Verifies that the provider generates a non-empty narrative
        containing the specified topic when given characters and context.
        """
        provider = MockLLMProvider()
        
        context = {
            "characters": [Character(name="Test Agent", role="spy")],
            "location": "secret bunker"
        }
        
        narrative = provider.generate_narrative("moon landing", context)
        
        assert narrative is not None
        assert len(narrative) > 0
        assert "moon landing" in narrative

    def test_generate_narrative_no_characters(self):
        """Test narrative generation without characters.

        Verifies that the provider can generate a valid narrative
        even when no characters are provided in the context.
        """
        provider = MockLLMProvider()
        
        narrative = provider.generate_narrative("test topic", {})
        
        assert narrative is not None
        assert len(narrative) > 0

    def test_generate_character_description(self):
        """Test character description generation.

        Verifies that the provider generates a description containing
        the character's name and role when given a Character object.
        """
        provider = MockLLMProvider()
        
        char = Character(
            name="Agent X",
            role="operative",
            traits=["cunning", "paranoid"],
            motivation=Motivation.TRUTH
        )
        
        description = provider.generate_character_description(char, "the conspiracy")
        
        assert description is not None
        assert "Agent X" in description
        assert "operative" in description

    def test_generate_character_description_with_context(self):
        """Test character description with role context.

        Verifies that the generated description incorporates the
        conspiracy context provided as a parameter.
        """
        provider = MockLLMProvider()
        
        char = Character(name="Test", role="informant")
        
        description = provider.generate_character_description(char, "secret operation")
        
        assert "secret operation" in description

    def test_generate_twist(self):
        """Test twist generation.

        Verifies that the provider generates a non-empty plot twist
        when given a narrative and list of characters.
        """
        provider = MockLLMProvider()
        
        characters = [
            Character(name="Agent A", role="spy"),
            Character(name="Agent B", role="handler")
        ]
        
        twist = provider.generate_twist("Some narrative", characters)
        
        assert twist is not None
        assert len(twist) > 0

    def test_generate_twist_no_characters(self):
        """Test twist generation without characters.

        Verifies that the provider can generate a valid twist
        even when an empty character list is provided.
        """
        provider = MockLLMProvider()
        
        twist = provider.generate_twist("Some narrative", [])
        
        assert twist is not None
        assert len(twist) > 0

    def test_rewrite_narrative(self):
        """Test narrative rewriting.

        Verifies that the rewritten narrative contains both the original
        text and the new element, and is longer than the original.
        """
        provider = MockLLMProvider()
        
        original = "Original narrative text."
        new_element = "A new discovery changes everything."
        
        rewritten = provider.rewrite_narrative(original, new_element, {})
        
        assert original in rewritten
        assert new_element in rewritten
        assert len(rewritten) > len(original)

    def test_expand_timeline(self):
        """Test timeline expansion.

        Verifies that the expansion contains the specified year count
        and character name when expanding a timeline.
        """
        provider = MockLLMProvider()
        
        char = Character(name="Test", role="investigator")
        
        expansion = provider.expand_timeline("test topic", char, years=20)
        
        assert expansion is not None
        assert "20" in expansion
        assert "Test" in expansion


class TestConspiracyGenerator:
    """Tests for the ConspiracyGenerator class."""

    def test_generator_creation(self):
        """Test creating a generator.

        Verifies that a new ConspiracyGenerator has all required
        attributes initialized: llm, characters, graph, and history.
        """
        generator = ConspiracyGenerator()
        
        assert generator.llm is not None
        assert generator.characters is not None
        assert generator.graph is not None
        assert generator.history is not None

    def test_generator_with_custom_provider(self):
        """Test generator with custom LLM provider.

        Verifies that a custom LLM provider can be injected
        into the generator at creation time.
        """
        custom_provider = MockLLMProvider()
        generator = ConspiracyGenerator(llm_provider=custom_provider)
        
        assert generator.llm == custom_provider

    def test_start_new_conspiracy(self):
        """Test starting a new conspiracy.

        Verifies that starting a conspiracy initializes the topic,
        creates narrative parts, adds at least one character,
        and establishes a main timeline.
        """
        generator = ConspiracyGenerator()
        
        narrative = generator.start_new_conspiracy("moon landing")
        
        assert narrative is not None
        assert len(narrative) > 0
        assert generator.current_topic == "moon landing"
        assert len(generator.narrative_parts) > 0  # Has active narrative
        assert generator.characters.count() >= 1
        assert generator.graph.get_main_timeline() is not None

    def test_start_new_conspiracy_with_title(self):
        """Test starting a conspiracy with custom title.

        Verifies that the graph title is set to the provided
        custom title when starting a new conspiracy.
        """
        generator = ConspiracyGenerator()
        
        generator.start_new_conspiracy("test", title="Custom Title")
        
        assert generator.graph.title == "Custom Title"

    def test_start_new_conspiracy_resets_state(self):
        """Test that starting a new conspiracy resets state.

        Verifies that starting a new conspiracy clears previous
        characters and updates the topic to the new value.
        """
        generator = ConspiracyGenerator()
        
        generator.start_new_conspiracy("first topic")
        generator.introduce_character()
        
        generator.start_new_conspiracy("second topic")
        
        # Should have only the initial character
        assert generator.characters.count() == 1
        assert generator.current_topic == "second topic"

    def test_introduce_character(self):
        """Test introducing a character.

        Verifies that introducing a character increments the character
        count and assigns a non-empty backstory to the new character.
        """
        generator = ConspiracyGenerator()
        generator.start_new_conspiracy("test")
        
        initial_count = generator.characters.count()
        char = generator.introduce_character()
        
        assert generator.characters.count() == initial_count + 1
        assert char.backstory is not None
        assert len(char.backstory) > 0

    def test_introduce_character_with_name(self):
        """Test introducing a character with specific name.

        Verifies that the character is created with the exact
        name provided as a parameter.
        """
        generator = ConspiracyGenerator()
        generator.start_new_conspiracy("test")
        
        char = generator.introduce_character(name="Custom Name")
        
        assert char.name == "Custom Name"

    def test_introduce_character_with_role(self):
        """Test introducing a character with specific role.

        Verifies that the character is created with the exact
        role provided as a parameter.
        """
        generator = ConspiracyGenerator()
        generator.start_new_conspiracy("test")
        
        char = generator.introduce_character(role="mastermind")
        
        assert char.role == "mastermind"

    def test_introduce_protagonist(self):
        """Test introducing a protagonist character.

        Verifies that a protagonist is created with TRUTH motivation
        and INDEPENDENT allegiance.
        """
        generator = ConspiracyGenerator()
        generator.start_new_conspiracy("test")
        
        char = generator.introduce_character(is_protagonist=True)
        
        assert char.motivation == Motivation.TRUTH
        assert char.allegiance == Allegiance.INDEPENDENT

    def test_expand_timeline(self):
        """Test expanding the timeline.

        Verifies that expanding into the past returns a non-empty
        expansion and adds to the narrative parts.
        """
        generator = ConspiracyGenerator()
        generator.start_new_conspiracy("test")
        
        expansion = generator.expand_timeline("past")
        
        assert expansion is not None
        assert len(expansion) > 0
        assert len(generator.narrative_parts) >= 2

    def test_expand_timeline_future(self):
        """Test expanding timeline into the future.

        Verifies that expanding into the future returns a
        non-None expansion result.
        """
        generator = ConspiracyGenerator()
        generator.start_new_conspiracy("test")
        
        expansion = generator.expand_timeline("future")
        
        assert expansion is not None

    def test_add_twist(self):
        """Test adding a plot twist.

        Verifies that adding a twist returns a non-empty string
        and creates at least one twist node in the main timeline.
        """
        generator = ConspiracyGenerator()
        generator.start_new_conspiracy("test")
        
        twist = generator.add_twist()
        
        assert twist is not None
        assert len(twist) > 0
        
        # Should have at least one twist node
        main_timeline = generator.graph.get_main_timeline()
        twists = main_timeline.get_twists()
        assert len(twists) >= 1

    def test_add_twist_changes_allegiance(self):
        """Test that twist can change character allegiance.

        Verifies that adding a twist adds to the narrative parts.
        Note: Allegiance changes are probabilistic, so we only verify
        that the twist was added to the narrative.
        """
        generator = ConspiracyGenerator()
        generator.start_new_conspiracy("test")
        
        # Record initial allegiances
        initial_chars = generator.characters.get_all_characters()
        
        generator.add_twist()
        
        # At least one character should have a secret about allegiance
        any_has_secret = any(
            any("allegiance" in s.lower() for s in c.secrets)
            for c in generator.characters.get_all_characters()
        )
        # This is probabilistic, so we just check the twist was added
        assert len(generator.narrative_parts) >= 2

    def test_add_event(self):
        """Test adding an event.

        Verifies that an event is created with the correct type
        and added to the main timeline.
        """
        generator = ConspiracyGenerator()
        generator.start_new_conspiracy("test")
        
        event = generator.add_event(EventType.BETRAYAL)
        
        assert event is not None
        assert event.event_type == EventType.BETRAYAL
        
        main_timeline = generator.graph.get_main_timeline()
        assert main_timeline.count() >= 2

    def test_add_event_with_description(self):
        """Test adding an event with custom description.

        Verifies that the event is created with the exact
        description provided as a parameter.
        """
        generator = ConspiracyGenerator()
        generator.start_new_conspiracy("test")
        
        custom_desc = "A custom event description."
        event = generator.add_event(EventType.DISCOVERY, description=custom_desc)
        
        assert event.description == custom_desc

    def test_add_relationship(self):
        """Test adding a relationship between characters.

        Verifies that adding a relationship creates bidirectional
        links between both characters.
        """
        generator = ConspiracyGenerator()
        generator.start_new_conspiracy("test")
        
        char1 = generator.introduce_character(name="Agent A")
        char2 = generator.introduce_character(name="Agent B")
        
        result = generator.add_relationship("Agent A", "Agent B", "rivals")
        
        assert result is True
        assert char2.id in char1.relationships
        assert char1.id in char2.relationships

    def test_add_relationship_not_found(self):
        """Test adding relationship with non-existent character.

        Verifies that attempting to add a relationship with characters
        that don't exist returns False.
        """
        generator = ConspiracyGenerator()
        generator.start_new_conspiracy("test")
        
        result = generator.add_relationship("Nonexistent", "Also Nonexistent", "test")
        
        assert result is False

    def test_get_full_narrative(self):
        """Test getting the full narrative.

        Verifies that the full narrative combines multiple parts
        separated by double newlines.
        """
        generator = ConspiracyGenerator()
        generator.start_new_conspiracy("test")
        generator.expand_timeline()
        generator.add_twist()
        
        narrative = generator.get_full_narrative()
        
        assert narrative is not None
        assert len(narrative) > 0
        assert "\n\n" in narrative

    def test_get_summary(self):
        """Test getting a summary.

        Verifies that the summary contains the topic and
        character information.
        """
        generator = ConspiracyGenerator()
        generator.start_new_conspiracy("test topic")
        
        summary = generator.get_summary()
        
        assert "test topic" in summary
        assert "Characters" in summary

    def test_visualize(self):
        """Test visualization.

        Verifies that the visualization output contains
        the expected header text.
        """
        generator = ConspiracyGenerator()
        generator.start_new_conspiracy("test")
        
        visualization = generator.visualize()
        
        assert visualization is not None
        assert "CONSPIRACY MAP" in visualization

    def test_save_and_load(self):
        """Test saving and loading a conspiracy.

        Verifies that a conspiracy can be saved to a file and loaded
        into a new generator with preserved state including characters.
        """
        generator = ConspiracyGenerator()
        generator.start_new_conspiracy("save test")
        generator.introduce_character(name="Saved Character")
        
        with tempfile.TemporaryDirectory() as tmpdir:
            filepath = os.path.join(tmpdir, "test.json")
            
            save_result = generator.save(filepath)
            assert save_result is True
            
            # Load into new generator
            new_generator = ConspiracyGenerator()
            load_result = new_generator.load(filepath)
            
            assert load_result is True
            assert new_generator.graph.title == generator.graph.title
            assert new_generator.characters.find_by_name("Saved Character") is not None

    def test_load_nonexistent(self):
        """Test loading from non-existent file.

        Verifies that attempting to load from a file that doesn't
        exist returns False without raising an exception.
        """
        generator = ConspiracyGenerator()
        result = generator.load("nonexistent_file.json")
        
        assert result is False

    def test_has_active_conspiracy(self):
        """Test checking for active conspiracy via narrative parts.

        Verifies that narrative_parts is empty before starting a
        conspiracy and populated after starting one.
        """
        generator = ConspiracyGenerator()
        
        # Initially no active conspiracy
        assert len(generator.narrative_parts) == 0
        
        generator.start_new_conspiracy("test")
        
        assert len(generator.narrative_parts) > 0

    def has_active_conspiracy(self) -> bool:
        """Helper to check if generator has active conspiracy.

        Returns:
            bool: True if there are narrative parts, False otherwise.
        """
        return len(self.narrative_parts) > 0


class TestLLMProviderInterface:
    """Tests for the LLMProvider abstract interface."""

    def test_llm_provider_is_abstract(self):
        """Test that LLMProvider cannot be instantiated directly.

        Verifies that attempting to instantiate the abstract base
        class raises a TypeError.
        """
        with pytest.raises(TypeError):
            LLMProvider()

    def test_mock_provider_implements_interface(self):
        """Test that MockLLMProvider implements the interface.

        Verifies that MockLLMProvider has all required methods
        from the LLMProvider interface and that they are callable.
        """
        provider = MockLLMProvider()
        
        # Should have all required methods
        assert hasattr(provider, 'generate_narrative')
        assert hasattr(provider, 'generate_character_description')
        assert hasattr(provider, 'generate_twist')
        assert hasattr(provider, 'rewrite_narrative')
        
        # Methods should be callable
        assert callable(provider.generate_narrative)
        assert callable(provider.generate_character_description)
        assert callable(provider.generate_twist)
        assert callable(provider.rewrite_narrative)

"""
Unit tests for the Character module.

Tests cover Character class, CharacterRegistry, and related enums.
"""

import pytest
from src.character import (
    Character, CharacterRegistry,
    Allegiance, Motivation
)


class TestAllegiance:
    """Tests for the Allegiance enum."""

    def test_allegiance_values(self):
        """Test that all allegiance values are defined.

        Verifies that each Allegiance enum member has the expected
        string value assignment.
        """
        assert Allegiance.GOVERNMENT.value == "government"
        assert Allegiance.SHADOW_ORGANIZATION.value == "shadow_organization"
        assert Allegiance.INDEPENDENT.value == "independent"
        assert Allegiance.REBEL.value == "rebel"
        assert Allegiance.UNKNOWN.value == "unknown"
        assert Allegiance.DOUBLE_AGENT.value == "double_agent"

    def test_allegiance_from_string(self):
        """Test creating allegiance from string value.

        Verifies that Allegiance enum members can be instantiated
        from their corresponding string values.
        """
        assert Allegiance("government") == Allegiance.GOVERNMENT
        assert Allegiance("unknown") == Allegiance.UNKNOWN


class TestMotivation:
    """Tests for the Motivation enum."""

    def test_motivation_values(self):
        """Test that all motivation values are defined.

        Verifies that each Motivation enum member has the expected
        string value assignment.
        """
        assert Motivation.POWER.value == "power"
        assert Motivation.WEALTH.value == "wealth"
        assert Motivation.REVENGE.value == "revenge"
        assert Motivation.TRUTH.value == "truth"
        assert Motivation.PROTECTION.value == "protection"
        assert Motivation.CHAOS.value == "chaos"
        assert Motivation.REDEMPTION.value == "redemption"
        assert Motivation.SURVIVAL.value == "survival"


class TestCharacter:
    """Tests for the Character class."""

    def test_character_creation_minimal(self):
        """Test creating a character with minimal arguments.

        Verifies that a Character can be created with only required
        arguments (name and role), and that default values are
        correctly assigned for optional attributes.
        """
        char = Character(name="John Doe", role="investigator")
        
        assert char.name == "John Doe"
        assert char.role == "investigator"
        assert char.traits == []
        assert char.motivation == Motivation.TRUTH
        assert char.allegiance == Allegiance.UNKNOWN
        assert char.is_alive is True
        assert char.id is not None

    def test_character_creation_full(self):
        """Test creating a character with all arguments.

        Verifies that a Character can be created with all available
        parameters and that each attribute is correctly stored.
        """
        char = Character(
            name="Jane Smith",
            role="mastermind",
            traits=["cunning", "brilliant"],
            motivation=Motivation.POWER,
            allegiance=Allegiance.SHADOW_ORGANIZATION,
            backstory="A mysterious past.",
            secrets=["knows the truth"],
            is_alive=True,
            introduction_timeline=5
        )
        
        assert char.name == "Jane Smith"
        assert char.role == "mastermind"
        assert "cunning" in char.traits
        assert "brilliant" in char.traits
        assert char.motivation == Motivation.POWER
        assert char.allegiance == Allegiance.SHADOW_ORGANIZATION
        assert char.backstory == "A mysterious past."
        assert "knows the truth" in char.secrets
        assert char.introduction_timeline == 5

    def test_add_trait(self):
        """Test adding a trait to a character.

        Verifies that traits can be added to a character and that
        duplicate traits are not added multiple times.
        """
        char = Character(name="Test", role="test")
        char.add_trait("mysterious")
        
        assert "mysterious" in char.traits
        
        # Adding duplicate trait should not duplicate
        char.add_trait("mysterious")
        assert char.traits.count("mysterious") == 1

    def test_remove_trait(self):
        """Test removing a trait from a character.

        Verifies that traits can be removed from a character and
        that removing a non-existent trait returns False.
        """
        char = Character(name="Test", role="test", traits=["cunning", "clever"])
        
        result = char.remove_trait("cunning")
        assert result is True
        assert "cunning" not in char.traits
        
        # Removing non-existent trait
        result = char.remove_trait("nonexistent")
        assert result is False

    def test_add_relationship(self):
        """Test adding relationships between characters.

        Verifies that relationships can be added between characters
        using their IDs and that existing relationships can be updated.
        """
        char1 = Character(name="Agent A", role="spy")
        char2 = Character(name="Agent B", role="handler")
        
        char1.add_relationship(char2.id, "handler")
        
        assert char2.id in char1.relationships
        assert char1.relationships[char2.id] == "handler"
        
        # Update relationship
        char1.add_relationship(char2.id, "former handler")
        assert char1.relationships[char2.id] == "former handler"

    def test_add_secret(self):
        """Test adding secrets to a character.

        Verifies that secrets can be added to a character and that
        duplicate secrets are not added multiple times.
        """
        char = Character(name="Test", role="test")
        char.add_secret("true identity")
        
        assert "true identity" in char.secrets
        
        # Adding duplicate secret should not duplicate
        char.add_secret("true identity")
        assert char.secrets.count("true identity") == 1

    def test_change_allegiance(self):
        """Test changing a character's allegiance.

        Verifies that a character's allegiance can be changed from
        its default value to a new Allegiance enum value.
        """
        char = Character(name="Test", role="test")
        assert char.allegiance == Allegiance.UNKNOWN
        
        char.change_allegiance(Allegiance.DOUBLE_AGENT)
        assert char.allegiance == Allegiance.DOUBLE_AGENT

    def test_kill_and_revive(self):
        """Test killing and reviving a character.

        Verifies that a character's is_alive status can be toggled
        using the kill() and revive() methods.
        """
        char = Character(name="Test", role="test")
        assert char.is_alive is True
        
        char.kill()
        assert char.is_alive is False
        
        char.revive()  # Plot twist!
        assert char.is_alive is True

    def test_to_dict(self):
        """Test serializing character to dictionary.

        Verifies that a Character object can be converted to a
        dictionary representation with all attributes properly
        serialized, including enum values as strings.
        """
        char = Character(
            name="Test",
            role="spy",
            traits=["cunning"],
            motivation=Motivation.REVENGE,
            allegiance=Allegiance.REBEL
        )
        
        data = char.to_dict()
        
        assert data["name"] == "Test"
        assert data["role"] == "spy"
        assert data["traits"] == ["cunning"]
        assert data["motivation"] == "revenge"
        assert data["allegiance"] == "rebel"
        assert data["is_alive"] is True

    def test_from_dict(self):
        """Test deserializing character from dictionary.

        Verifies that a Character object can be created from a
        dictionary representation with all attributes properly
        restored, including string values converted back to enums.
        """
        data = {
            "id": "abc123",
            "name": "Loaded Character",
            "role": "informant",
            "traits": ["paranoid"],
            "motivation": "truth",
            "allegiance": "independent",
            "backstory": "test backstory",
            "relationships": {"def456": "ally"},
            "secrets": ["secret1"],
            "is_alive": False,
            "introduction_timeline": 3
        }
        
        char = Character.from_dict(data)
        
        assert char.id == "abc123"
        assert char.name == "Loaded Character"
        assert char.role == "informant"
        assert "paranoid" in char.traits
        assert char.motivation == Motivation.TRUTH
        assert char.allegiance == Allegiance.INDEPENDENT
        assert char.is_alive is False
        assert char.introduction_timeline == 3

    def test_get_summary(self):
        """Test getting character summary.

        Verifies that get_summary() returns a string containing
        key character information including name, role, status,
        allegiance, and motivation.
        """
        char = Character(
            name="Agent X",
            role="spy",
            traits=["cunning", "clever", "ruthless"],
            allegiance=Allegiance.GOVERNMENT,
            motivation=Motivation.PROTECTION
        )
        
        summary = char.get_summary()
        
        assert "Agent X" in summary
        assert "spy" in summary
        assert "alive" in summary
        assert "government" in summary
        assert "protection" in summary

    def test_str_repr(self):
        """Test string representations.

        Verifies that __str__ and __repr__ methods return appropriate
        string representations containing the character's name and role.
        """
        char = Character(name="Test Agent", role="operative")
        
        assert str(char) == "Test Agent (operative)"
        assert "Test Agent" in repr(char)
        assert "operative" in repr(char)


class TestCharacterRegistry:
    """Tests for the CharacterRegistry class."""

    def test_registry_creation(self):
        """Test creating an empty registry.

        Verifies that a new CharacterRegistry is initialized with
        zero characters.
        """
        registry = CharacterRegistry()
        assert registry.count() == 0

    def test_add_character(self):
        """Test adding characters to registry.

        Verifies that characters can be added to the registry and
        retrieved by their ID.
        """
        registry = CharacterRegistry()
        char = Character(name="Test", role="test")
        
        registry.add_character(char)
        
        assert registry.count() == 1
        assert registry.get_character(char.id) == char

    def test_get_character_not_found(self):
        """Test getting a non-existent character.

        Verifies that get_character() returns None when the
        requested character ID does not exist in the registry.
        """
        registry = CharacterRegistry()
        
        result = registry.get_character("nonexistent")
        assert result is None

    def test_find_by_name(self):
        """Test finding character by name.

        Verifies that characters can be found by name (case-insensitive)
        and that None is returned when no match is found.
        """
        registry = CharacterRegistry()
        char = Character(name="John Smith", role="agent")
        registry.add_character(char)
        
        found = registry.find_by_name("John Smith")
        assert found == char
        
        # Case insensitive
        found = registry.find_by_name("john smith")
        assert found == char
        
        # Not found
        found = registry.find_by_name("Jane Doe")
        assert found is None

    def test_get_all_characters(self):
        """Test getting all characters.

        Verifies that get_all_characters() returns a list containing
        all characters that have been added to the registry.
        """
        registry = CharacterRegistry()
        char1 = Character(name="Agent A", role="spy")
        char2 = Character(name="Agent B", role="handler")
        
        registry.add_character(char1)
        registry.add_character(char2)
        
        all_chars = registry.get_all_characters()
        
        assert len(all_chars) == 2
        assert char1 in all_chars
        assert char2 in all_chars

    def test_get_living_characters(self):
        """Test getting only living characters.

        Verifies that get_living_characters() returns only characters
        whose is_alive attribute is True.
        """
        registry = CharacterRegistry()
        alive = Character(name="Alive", role="spy")
        dead = Character(name="Dead", role="target")
        dead.kill()
        
        registry.add_character(alive)
        registry.add_character(dead)
        
        living = registry.get_living_characters()
        
        assert len(living) == 1
        assert alive in living
        assert dead not in living

    def test_get_by_allegiance(self):
        """Test filtering characters by allegiance.

        Verifies that get_by_allegiance() returns only characters
        with the specified Allegiance enum value.
        """
        registry = CharacterRegistry()
        gov_agent = Character(name="Gov", role="agent", allegiance=Allegiance.GOVERNMENT)
        rebel = Character(name="Rebel", role="fighter", allegiance=Allegiance.REBEL)
        
        registry.add_character(gov_agent)
        registry.add_character(rebel)
        
        gov_chars = registry.get_by_allegiance(Allegiance.GOVERNMENT)
        
        assert len(gov_chars) == 1
        assert gov_agent in gov_chars

    def test_remove_character(self):
        """Test removing a character from registry.

        Verifies that characters can be removed by ID and that
        removing a non-existent character returns False.
        """
        registry = CharacterRegistry()
        char = Character(name="Test", role="test")
        registry.add_character(char)
        
        result = registry.remove_character(char.id)
        
        assert result is True
        assert registry.count() == 0
        
        # Remove non-existent
        result = registry.remove_character("nonexistent")
        assert result is False

    def test_clear(self):
        """Test clearing the registry.

        Verifies that clear() removes all characters from the
        registry, resulting in a count of zero.
        """
        registry = CharacterRegistry()
        registry.add_character(Character(name="A", role="a"))
        registry.add_character(Character(name="B", role="b"))
        
        registry.clear()
        
        assert registry.count() == 0

    def test_to_list_from_list(self):
        """Test serialization and deserialization.

        Verifies that a registry can be serialized to a list of
        dictionaries using to_list() and that a new registry can
        be populated from that list using from_list().
        """
        registry = CharacterRegistry()
        char1 = Character(name="Agent A", role="spy")
        char2 = Character(name="Agent B", role="handler")
        registry.add_character(char1)
        registry.add_character(char2)
        
        # Serialize
        data = registry.to_list()
        assert len(data) == 2
        
        # Deserialize into new registry
        new_registry = CharacterRegistry()
        new_registry.from_list(data)
        
        assert new_registry.count() == 2
        assert new_registry.find_by_name("Agent A") is not None
        assert new_registry.find_by_name("Agent B") is not None

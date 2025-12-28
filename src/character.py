"""
Character module for the Conspiracy Generator.

This module defines characters involved in conspiracies, including their traits,
motivations, allegiances, and relationships with other characters.
"""

from dataclasses import dataclass, field
from typing import List, Dict, Optional
from enum import Enum
import uuid


class Allegiance(Enum):
    """Enumeration of possible character allegiances."""
    GOVERNMENT = "government"
    SHADOW_ORGANIZATION = "shadow_organization"
    INDEPENDENT = "independent"
    REBEL = "rebel"
    UNKNOWN = "unknown"
    DOUBLE_AGENT = "double_agent"


class Motivation(Enum):
    """Enumeration of character motivations."""
    POWER = "power"
    WEALTH = "wealth"
    REVENGE = "revenge"
    TRUTH = "truth"
    PROTECTION = "protection"
    CHAOS = "chaos"
    REDEMPTION = "redemption"
    SURVIVAL = "survival"


@dataclass
class Character:
    """
    Represents a character in the conspiracy narrative.
    
    Characters have traits, motivations, allegiances, and relationships
    that evolve throughout the narrative.
    
    Attributes:
        name: The character's name.
        role: The character's role in the conspiracy (e.g., "informant", "mastermind").
        traits: List of personality traits.
        motivation: Primary motivation driving the character.
        allegiance: The character's current allegiance.
        backstory: Brief backstory of the character.
        relationships: Dictionary mapping character IDs to relationship descriptions.
        secrets: List of secrets the character holds.
        id: Unique identifier for the character.
        is_alive: Whether the character is still active in the narrative.
        introduction_timeline: The timeline index when character was introduced.
    """
    name: str
    role: str
    traits: List[str] = field(default_factory=list)
    motivation: Motivation = Motivation.TRUTH
    allegiance: Allegiance = Allegiance.UNKNOWN
    backstory: str = ""
    relationships: Dict[str, str] = field(default_factory=dict)
    secrets: List[str] = field(default_factory=list)
    id: str = field(default_factory=lambda: str(uuid.uuid4())[:8])
    is_alive: bool = True
    introduction_timeline: int = 0

    def add_trait(self, trait: str) -> None:
        """
        Add a personality trait to the character.
        
        Args:
            trait: The trait to add.
        """
        if trait not in self.traits:
            self.traits.append(trait)

    def remove_trait(self, trait: str) -> bool:
        """
        Remove a personality trait from the character.
        
        Args:
            trait: The trait to remove.
            
        Returns:
            True if trait was removed, False if not found.
        """
        if trait in self.traits:
            self.traits.remove(trait)
            return True
        return False

    def add_relationship(self, character_id: str, relationship: str) -> None:
        """
        Add or update a relationship with another character.
        
        Args:
            character_id: The ID of the related character.
            relationship: Description of the relationship.
        """
        self.relationships[character_id] = relationship

    def add_secret(self, secret: str) -> None:
        """
        Add a secret to the character.
        
        Args:
            secret: The secret to add.
        """
        if secret not in self.secrets:
            self.secrets.append(secret)

    def change_allegiance(self, new_allegiance: Allegiance) -> None:
        """
        Change the character's allegiance.
        
        Args:
            new_allegiance: The new allegiance.
        """
        self.allegiance = new_allegiance

    def kill(self) -> None:
        """Mark the character as deceased."""
        self.is_alive = False

    def revive(self) -> None:
        """Mark the character as alive (plot twist!)."""
        self.is_alive = True

    def to_dict(self) -> Dict:
        """
        Convert character to dictionary for serialization.
        
        Returns:
            Dictionary representation of the character.
        """
        return {
            "id": self.id,
            "name": self.name,
            "role": self.role,
            "traits": self.traits,
            "motivation": self.motivation.value,
            "allegiance": self.allegiance.value,
            "backstory": self.backstory,
            "relationships": self.relationships,
            "secrets": self.secrets,
            "is_alive": self.is_alive,
            "introduction_timeline": self.introduction_timeline
        }

    @classmethod
    def from_dict(cls, data: Dict) -> "Character":
        """
        Create a Character from a dictionary.
        
        Args:
            data: Dictionary containing character data.
            
        Returns:
            Character instance.
        """
        return cls(
            id=data.get("id", str(uuid.uuid4())[:8]),
            name=data["name"],
            role=data["role"],
            traits=data.get("traits", []),
            motivation=Motivation(data.get("motivation", "truth")),
            allegiance=Allegiance(data.get("allegiance", "unknown")),
            backstory=data.get("backstory", ""),
            relationships=data.get("relationships", {}),
            secrets=data.get("secrets", []),
            is_alive=data.get("is_alive", True),
            introduction_timeline=data.get("introduction_timeline", 0)
        )

    def get_summary(self) -> str:
        """
        Get a brief summary of the character.
        
        Returns:
            String summary of the character.
        """
        status = "alive" if self.is_alive else "deceased"
        traits_str = ", ".join(self.traits[:3]) if self.traits else "mysterious"
        return (
            f"{self.name} ({self.role}) - {status}\n"
            f"  Traits: {traits_str}\n"
            f"  Allegiance: {self.allegiance.value}\n"
            f"  Motivation: {self.motivation.value}"
        )

    def __str__(self) -> str:
        """String representation of the character."""
        return f"{self.name} ({self.role})"

    def __repr__(self) -> str:
        """Detailed representation of the character."""
        return f"Character(id={self.id}, name={self.name}, role={self.role})"


class CharacterRegistry:
    """
    Registry for managing all characters in a conspiracy narrative.
    
    Provides methods for adding, finding, and managing characters
    across the narrative.
    """

    def __init__(self):
        """Initialize an empty character registry."""
        self._characters: Dict[str, Character] = {}

    def add_character(self, character: Character) -> None:
        """
        Add a character to the registry.
        
        Args:
            character: The character to add.
        """
        self._characters[character.id] = character

    def get_character(self, character_id: str) -> Optional[Character]:
        """
        Get a character by ID.
        
        Args:
            character_id: The character's ID.
            
        Returns:
            The character if found, None otherwise.
        """
        return self._characters.get(character_id)

    def find_by_name(self, name: str) -> Optional[Character]:
        """
        Find a character by name.
        
        Args:
            name: The character's name.
            
        Returns:
            The character if found, None otherwise.
        """
        for character in self._characters.values():
            if character.name.lower() == name.lower():
                return character
        return None

    def get_all_characters(self) -> List[Character]:
        """
        Get all characters in the registry.
        
        Returns:
            List of all characters.
        """
        return list(self._characters.values())

    def get_living_characters(self) -> List[Character]:
        """
        Get all living characters.
        
        Returns:
            List of living characters.
        """
        return [c for c in self._characters.values() if c.is_alive]

    def get_by_allegiance(self, allegiance: Allegiance) -> List[Character]:
        """
        Get all characters with a specific allegiance.
        
        Args:
            allegiance: The allegiance to filter by.
            
        Returns:
            List of characters with the specified allegiance.
        """
        return [c for c in self._characters.values() if c.allegiance == allegiance]

    def remove_character(self, character_id: str) -> bool:
        """
        Remove a character from the registry.
        
        Args:
            character_id: The ID of the character to remove.
            
        Returns:
            True if character was removed, False if not found.
        """
        if character_id in self._characters:
            del self._characters[character_id]
            return True
        return False

    def clear(self) -> None:
        """Clear all characters from the registry."""
        self._characters.clear()

    def count(self) -> int:
        """
        Get the number of characters in the registry.
        
        Returns:
            Number of characters.
        """
        return len(self._characters)

    def to_list(self) -> List[Dict]:
        """
        Convert all characters to a list of dictionaries.
        
        Returns:
            List of character dictionaries.
        """
        return [c.to_dict() for c in self._characters.values()]

    def from_list(self, data: List[Dict]) -> None:
        """
        Load characters from a list of dictionaries.
        
        Args:
            data: List of character dictionaries.
        """
        self.clear()
        for char_data in data:
            character = Character.from_dict(char_data)
            self.add_character(character)

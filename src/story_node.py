"""
Story Node module for the Conspiracy Generator.

This module defines conspiracy nodes, plot elements, relationships,
and timeline structures for building complex conspiracy narratives.
"""

from dataclasses import dataclass, field
from typing import List, Dict, Optional, Set
from enum import Enum
from datetime import datetime
import uuid


class EventType(Enum):
    """Types of events in a conspiracy narrative."""
    REVELATION = "revelation"
    BETRAYAL = "betrayal"
    MEETING = "meeting"
    ASSASSINATION = "assassination"
    COVER_UP = "cover_up"
    DISCOVERY = "discovery"
    ESCAPE = "escape"
    RECRUITMENT = "recruitment"
    SABOTAGE = "sabotage"
    TWIST = "twist"


class ConnectionType(Enum):
    """Types of connections between story nodes."""
    CAUSES = "causes"
    PREVENTS = "prevents"
    REVEALS = "reveals"
    HIDES = "hides"
    PARALLEL = "parallel"
    CONTRADICTS = "contradicts"


@dataclass
class StoryNode:
    """
    Represents a single node/event in the conspiracy narrative.
    
    Each node contains event details, involved characters, connections
    to other nodes, and timeline information.
    
    Attributes:
        title: Brief title of the event.
        description: Detailed description of what happened.
        event_type: The type of event.
        character_ids: IDs of characters involved in this event.
        location: Where the event takes place.
        timeline_index: Position in the narrative timeline.
        connections: Dictionary of connected node IDs and connection types.
        evidence: List of evidence or clues associated with this event.
        is_revealed: Whether this event has been revealed to the protagonist.
        is_twist: Whether this event represents a major plot twist.
        id: Unique identifier for the node.
        created_at: When this node was created.
    """
    title: str
    description: str
    event_type: EventType = EventType.REVELATION
    character_ids: List[str] = field(default_factory=list)
    location: str = "Unknown"
    timeline_index: int = 0
    connections: Dict[str, ConnectionType] = field(default_factory=dict)
    evidence: List[str] = field(default_factory=list)
    is_revealed: bool = True
    is_twist: bool = False
    id: str = field(default_factory=lambda: str(uuid.uuid4())[:8])
    created_at: str = field(default_factory=lambda: datetime.now().isoformat())

    def add_character(self, character_id: str) -> None:
        """
        Add a character to this event.
        
        Args:
            character_id: ID of the character to add.
        """
        if character_id not in self.character_ids:
            self.character_ids.append(character_id)

    def remove_character(self, character_id: str) -> bool:
        """
        Remove a character from this event.
        
        Args:
            character_id: ID of the character to remove.
            
        Returns:
            True if removed, False if not found.
        """
        if character_id in self.character_ids:
            self.character_ids.remove(character_id)
            return True
        return False

    def connect_to(self, node_id: str, connection_type: ConnectionType) -> None:
        """
        Create a connection to another node.
        
        Args:
            node_id: ID of the node to connect to.
            connection_type: Type of connection.
        """
        self.connections[node_id] = connection_type

    def disconnect_from(self, node_id: str) -> bool:
        """
        Remove a connection to another node.
        
        Args:
            node_id: ID of the node to disconnect from.
            
        Returns:
            True if disconnected, False if not connected.
        """
        if node_id in self.connections:
            del self.connections[node_id]
            return True
        return False

    def add_evidence(self, evidence: str) -> None:
        """
        Add evidence to this event.
        
        Args:
            evidence: Description of the evidence.
        """
        if evidence not in self.evidence:
            self.evidence.append(evidence)

    def reveal(self) -> None:
        """Mark this event as revealed."""
        self.is_revealed = True

    def hide(self) -> None:
        """Mark this event as hidden."""
        self.is_revealed = False

    def mark_as_twist(self) -> None:
        """Mark this event as a major plot twist."""
        self.is_twist = True

    def to_dict(self) -> Dict:
        """
        Convert node to dictionary for serialization.
        
        Returns:
            Dictionary representation of the node.
        """
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "event_type": self.event_type.value,
            "character_ids": self.character_ids,
            "location": self.location,
            "timeline_index": self.timeline_index,
            "connections": {k: v.value for k, v in self.connections.items()},
            "evidence": self.evidence,
            "is_revealed": self.is_revealed,
            "is_twist": self.is_twist,
            "created_at": self.created_at
        }

    @classmethod
    def from_dict(cls, data: Dict) -> "StoryNode":
        """
        Create a StoryNode from a dictionary.
        
        Args:
            data: Dictionary containing node data.
            
        Returns:
            StoryNode instance.
        """
        connections = {
            k: ConnectionType(v) for k, v in data.get("connections", {}).items()
        }
        return cls(
            id=data.get("id", str(uuid.uuid4())[:8]),
            title=data["title"],
            description=data["description"],
            event_type=EventType(data.get("event_type", "revelation")),
            character_ids=data.get("character_ids", []),
            location=data.get("location", "Unknown"),
            timeline_index=data.get("timeline_index", 0),
            connections=connections,
            evidence=data.get("evidence", []),
            is_revealed=data.get("is_revealed", True),
            is_twist=data.get("is_twist", False),
            created_at=data.get("created_at", datetime.now().isoformat())
        )

    def get_summary(self) -> str:
        """
        Get a brief summary of the event.
        
        Returns:
            String summary of the event.
        """
        twist_marker = " [TWIST!]" if self.is_twist else ""
        revealed_marker = "" if self.is_revealed else " [HIDDEN]"
        return (
            f"[{self.timeline_index}] {self.title}{twist_marker}{revealed_marker}\n"
            f"    Type: {self.event_type.value}\n"
            f"    Location: {self.location}"
        )

    def __str__(self) -> str:
        """String representation of the node."""
        return f"{self.title} ({self.event_type.value})"

    def __repr__(self) -> str:
        """Detailed representation of the node."""
        return f"StoryNode(id={self.id}, title={self.title})"


@dataclass
class Timeline:
    """
    Represents a timeline of events in the conspiracy.
    
    A conspiracy may have multiple timelines (past, present, alternate reality, etc.)
    
    Attributes:
        name: Name of the timeline.
        description: Description of the timeline.
        nodes: List of story nodes in this timeline.
        id: Unique identifier for the timeline.
    """
    name: str
    description: str = ""
    nodes: List[StoryNode] = field(default_factory=list)
    id: str = field(default_factory=lambda: str(uuid.uuid4())[:8])

    def add_node(self, node: StoryNode) -> None:
        """
        Add a node to the timeline.
        
        Args:
            node: The story node to add.
        """
        node.timeline_index = len(self.nodes)
        self.nodes.append(node)

    def insert_node(self, index: int, node: StoryNode) -> None:
        """
        Insert a node at a specific position in the timeline.
        
        Args:
            index: Position to insert at.
            node: The story node to insert.
        """
        node.timeline_index = index
        self.nodes.insert(index, node)
        # Update timeline indices for subsequent nodes
        for i in range(index + 1, len(self.nodes)):
            self.nodes[i].timeline_index = i

    def remove_node(self, node_id: str) -> bool:
        """
        Remove a node from the timeline.
        
        Args:
            node_id: ID of the node to remove.
            
        Returns:
            True if removed, False if not found.
        """
        for i, node in enumerate(self.nodes):
            if node.id == node_id:
                self.nodes.pop(i)
                # Update timeline indices
                for j in range(i, len(self.nodes)):
                    self.nodes[j].timeline_index = j
                return True
        return False

    def get_node(self, node_id: str) -> Optional[StoryNode]:
        """
        Get a node by ID.
        
        Args:
            node_id: ID of the node to find.
            
        Returns:
            The node if found, None otherwise.
        """
        for node in self.nodes:
            if node.id == node_id:
                return node
        return None

    def get_nodes_by_type(self, event_type: EventType) -> List[StoryNode]:
        """
        Get all nodes of a specific event type.
        
        Args:
            event_type: The type to filter by.
            
        Returns:
            List of matching nodes.
        """
        return [n for n in self.nodes if n.event_type == event_type]

    def get_twists(self) -> List[StoryNode]:
        """
        Get all twist events in the timeline.
        
        Returns:
            List of twist nodes.
        """
        return [n for n in self.nodes if n.is_twist]

    def get_revealed_nodes(self) -> List[StoryNode]:
        """
        Get all revealed nodes.
        
        Returns:
            List of revealed nodes.
        """
        return [n for n in self.nodes if n.is_revealed]

    def count(self) -> int:
        """
        Get the number of nodes in the timeline.
        
        Returns:
            Number of nodes.
        """
        return len(self.nodes)

    def to_dict(self) -> Dict:
        """
        Convert timeline to dictionary for serialization.
        
        Returns:
            Dictionary representation of the timeline.
        """
        return {
            "id": self.id,
            "name": self.name,
            "description": self.description,
            "nodes": [n.to_dict() for n in self.nodes]
        }

    @classmethod
    def from_dict(cls, data: Dict) -> "Timeline":
        """
        Create a Timeline from a dictionary.
        
        Args:
            data: Dictionary containing timeline data.
            
        Returns:
            Timeline instance.
        """
        timeline = cls(
            id=data.get("id", str(uuid.uuid4())[:8]),
            name=data["name"],
            description=data.get("description", "")
        )
        for node_data in data.get("nodes", []):
            timeline.nodes.append(StoryNode.from_dict(node_data))
        return timeline


class ConspiracyGraph:
    """
    Graph structure for managing the entire conspiracy narrative.
    
    Manages multiple timelines, tracks relationships between nodes,
    and provides visualization capabilities.
    """

    def __init__(self, title: str = "Untitled Conspiracy"):
        """
        Initialize a new conspiracy graph.
        
        Args:
            title: Title of the conspiracy.
        """
        self.title = title
        self.timelines: Dict[str, Timeline] = {}
        self.main_timeline: Optional[str] = None
        self.id = str(uuid.uuid4())[:8]

    def create_timeline(self, name: str, description: str = "") -> Timeline:
        """
        Create a new timeline.
        
        Args:
            name: Name of the timeline.
            description: Description of the timeline.
            
        Returns:
            The created timeline.
        """
        timeline = Timeline(name=name, description=description)
        self.timelines[timeline.id] = timeline
        if self.main_timeline is None:
            self.main_timeline = timeline.id
        return timeline

    def get_timeline(self, timeline_id: str) -> Optional[Timeline]:
        """
        Get a timeline by ID.
        
        Args:
            timeline_id: ID of the timeline.
            
        Returns:
            The timeline if found, None otherwise.
        """
        return self.timelines.get(timeline_id)

    def get_main_timeline(self) -> Optional[Timeline]:
        """
        Get the main timeline.
        
        Returns:
            The main timeline if set, None otherwise.
        """
        if self.main_timeline:
            return self.timelines.get(self.main_timeline)
        return None

    def add_node_to_timeline(
        self,
        node: StoryNode,
        timeline_id: Optional[str] = None
    ) -> None:
        """
        Add a node to a timeline.
        
        Args:
            node: The node to add.
            timeline_id: ID of the timeline (uses main if not specified).
        """
        tid = timeline_id or self.main_timeline
        if tid and tid in self.timelines:
            self.timelines[tid].add_node(node)

    def find_node(self, node_id: str) -> Optional[StoryNode]:
        """
        Find a node across all timelines.
        
        Args:
            node_id: ID of the node to find.
            
        Returns:
            The node if found, None otherwise.
        """
        for timeline in self.timelines.values():
            node = timeline.get_node(node_id)
            if node:
                return node
        return None

    def get_all_nodes(self) -> List[StoryNode]:
        """
        Get all nodes from all timelines.
        
        Returns:
            List of all story nodes.
        """
        all_nodes = []
        for timeline in self.timelines.values():
            all_nodes.extend(timeline.nodes)
        return all_nodes

    def get_connected_nodes(self, node_id: str) -> List[StoryNode]:
        """
        Get all nodes connected to a given node.
        
        Args:
            node_id: ID of the source node.
            
        Returns:
            List of connected nodes.
        """
        source = self.find_node(node_id)
        if not source:
            return []
        
        connected = []
        for connected_id in source.connections.keys():
            node = self.find_node(connected_id)
            if node:
                connected.append(node)
        return connected

    def get_character_nodes(self, character_id: str) -> List[StoryNode]:
        """
        Get all nodes involving a specific character.
        
        Args:
            character_id: ID of the character.
            
        Returns:
            List of nodes involving the character.
        """
        return [
            node for node in self.get_all_nodes()
            if character_id in node.character_ids
        ]

    def to_dict(self) -> Dict:
        """
        Convert the conspiracy graph to a dictionary.
        
        Returns:
            Dictionary representation of the graph.
        """
        return {
            "id": self.id,
            "title": self.title,
            "main_timeline": self.main_timeline,
            "timelines": {k: v.to_dict() for k, v in self.timelines.items()}
        }

    @classmethod
    def from_dict(cls, data: Dict) -> "ConspiracyGraph":
        """
        Create a ConspiracyGraph from a dictionary.
        
        Args:
            data: Dictionary containing graph data.
            
        Returns:
            ConspiracyGraph instance.
        """
        graph = cls(title=data.get("title", "Untitled Conspiracy"))
        graph.id = data.get("id", str(uuid.uuid4())[:8])
        graph.main_timeline = data.get("main_timeline")
        for tid, tdata in data.get("timelines", {}).items():
            graph.timelines[tid] = Timeline.from_dict(tdata)
        return graph

    def get_summary(self) -> str:
        """
        Get a summary of the conspiracy.
        
        Returns:
            String summary of the conspiracy.
        """
        total_nodes = sum(t.count() for t in self.timelines.values())
        total_twists = sum(len(t.get_twists()) for t in self.timelines.values())
        return (
            f"=== {self.title} ===\n"
            f"Timelines: {len(self.timelines)}\n"
            f"Total Events: {total_nodes}\n"
            f"Plot Twists: {total_twists}"
        )

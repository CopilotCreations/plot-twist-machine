"""
Unit tests for the Story Node module.

Tests cover StoryNode, Timeline, ConspiracyGraph, and related enums.
"""

import pytest
from src.story_node import (
    StoryNode, Timeline, ConspiracyGraph,
    EventType, ConnectionType
)


class TestEventType:
    """Tests for the EventType enum."""

    def test_event_type_values(self):
        """Test that all event types are defined."""
        assert EventType.REVELATION.value == "revelation"
        assert EventType.BETRAYAL.value == "betrayal"
        assert EventType.MEETING.value == "meeting"
        assert EventType.ASSASSINATION.value == "assassination"
        assert EventType.COVER_UP.value == "cover_up"
        assert EventType.DISCOVERY.value == "discovery"
        assert EventType.ESCAPE.value == "escape"
        assert EventType.RECRUITMENT.value == "recruitment"
        assert EventType.SABOTAGE.value == "sabotage"
        assert EventType.TWIST.value == "twist"


class TestConnectionType:
    """Tests for the ConnectionType enum."""

    def test_connection_type_values(self):
        """Test that all connection types are defined."""
        assert ConnectionType.CAUSES.value == "causes"
        assert ConnectionType.PREVENTS.value == "prevents"
        assert ConnectionType.REVEALS.value == "reveals"
        assert ConnectionType.HIDES.value == "hides"
        assert ConnectionType.PARALLEL.value == "parallel"
        assert ConnectionType.CONTRADICTS.value == "contradicts"


class TestStoryNode:
    """Tests for the StoryNode class."""

    def test_node_creation_minimal(self):
        """Test creating a node with minimal arguments."""
        node = StoryNode(title="Test Event", description="Something happened")
        
        assert node.title == "Test Event"
        assert node.description == "Something happened"
        assert node.event_type == EventType.REVELATION
        assert node.character_ids == []
        assert node.location == "Unknown"
        assert node.timeline_index == 0
        assert node.is_revealed is True
        assert node.is_twist is False
        assert node.id is not None

    def test_node_creation_full(self):
        """Test creating a node with all arguments."""
        node = StoryNode(
            title="Major Event",
            description="A major event occurred",
            event_type=EventType.ASSASSINATION,
            character_ids=["char1", "char2"],
            location="Secret Location",
            timeline_index=5,
            evidence=["document", "photo"],
            is_revealed=False,
            is_twist=True
        )
        
        assert node.title == "Major Event"
        assert node.event_type == EventType.ASSASSINATION
        assert "char1" in node.character_ids
        assert "char2" in node.character_ids
        assert node.location == "Secret Location"
        assert node.timeline_index == 5
        assert "document" in node.evidence
        assert node.is_revealed is False
        assert node.is_twist is True

    def test_add_character(self):
        """Test adding a character to a node."""
        node = StoryNode(title="Test", description="Test")
        node.add_character("char1")
        
        assert "char1" in node.character_ids
        
        # Adding duplicate should not duplicate
        node.add_character("char1")
        assert node.character_ids.count("char1") == 1

    def test_remove_character(self):
        """Test removing a character from a node."""
        node = StoryNode(
            title="Test",
            description="Test",
            character_ids=["char1", "char2"]
        )
        
        result = node.remove_character("char1")
        assert result is True
        assert "char1" not in node.character_ids
        
        result = node.remove_character("nonexistent")
        assert result is False

    def test_connect_to(self):
        """Test connecting nodes."""
        node1 = StoryNode(title="Event 1", description="First")
        node2 = StoryNode(title="Event 2", description="Second")
        
        node1.connect_to(node2.id, ConnectionType.CAUSES)
        
        assert node2.id in node1.connections
        assert node1.connections[node2.id] == ConnectionType.CAUSES

    def test_disconnect_from(self):
        """Test disconnecting nodes."""
        node1 = StoryNode(title="Event 1", description="First")
        node2 = StoryNode(title="Event 2", description="Second")
        
        node1.connect_to(node2.id, ConnectionType.CAUSES)
        result = node1.disconnect_from(node2.id)
        
        assert result is True
        assert node2.id not in node1.connections
        
        result = node1.disconnect_from("nonexistent")
        assert result is False

    def test_add_evidence(self):
        """Test adding evidence to a node."""
        node = StoryNode(title="Test", description="Test")
        node.add_evidence("fingerprints")
        
        assert "fingerprints" in node.evidence
        
        # Adding duplicate should not duplicate
        node.add_evidence("fingerprints")
        assert node.evidence.count("fingerprints") == 1

    def test_reveal_and_hide(self):
        """Test revealing and hiding a node."""
        node = StoryNode(title="Test", description="Test", is_revealed=False)
        assert node.is_revealed is False
        
        node.reveal()
        assert node.is_revealed is True
        
        node.hide()
        assert node.is_revealed is False

    def test_mark_as_twist(self):
        """Test marking a node as a twist."""
        node = StoryNode(title="Test", description="Test")
        assert node.is_twist is False
        
        node.mark_as_twist()
        assert node.is_twist is True

    def test_to_dict(self):
        """Test serializing node to dictionary."""
        node = StoryNode(
            title="Test Event",
            description="Test description",
            event_type=EventType.BETRAYAL,
            location="Secret Base"
        )
        node.connect_to("other_node", ConnectionType.REVEALS)
        
        data = node.to_dict()
        
        assert data["title"] == "Test Event"
        assert data["description"] == "Test description"
        assert data["event_type"] == "betrayal"
        assert data["location"] == "Secret Base"
        assert "other_node" in data["connections"]
        assert data["connections"]["other_node"] == "reveals"

    def test_from_dict(self):
        """Test deserializing node from dictionary."""
        data = {
            "id": "node123",
            "title": "Loaded Event",
            "description": "Loaded description",
            "event_type": "assassination",
            "character_ids": ["char1"],
            "location": "Loaded Location",
            "timeline_index": 3,
            "connections": {"other": "causes"},
            "evidence": ["evidence1"],
            "is_revealed": False,
            "is_twist": True,
            "created_at": "2024-01-01T00:00:00"
        }
        
        node = StoryNode.from_dict(data)
        
        assert node.id == "node123"
        assert node.title == "Loaded Event"
        assert node.event_type == EventType.ASSASSINATION
        assert node.location == "Loaded Location"
        assert node.timeline_index == 3
        assert "other" in node.connections
        assert node.connections["other"] == ConnectionType.CAUSES
        assert node.is_revealed is False
        assert node.is_twist is True

    def test_get_summary(self):
        """Test getting node summary."""
        node = StoryNode(
            title="Important Event",
            description="Test",
            event_type=EventType.REVELATION,
            location="HQ",
            is_twist=True
        )
        
        summary = node.get_summary()
        
        assert "Important Event" in summary
        assert "TWIST" in summary
        assert "revelation" in summary
        assert "HQ" in summary

    def test_str_repr(self):
        """Test string representations."""
        node = StoryNode(
            title="Test Event",
            description="Test",
            event_type=EventType.MEETING
        )
        
        assert str(node) == "Test Event (meeting)"
        assert "Test Event" in repr(node)


class TestTimeline:
    """Tests for the Timeline class."""

    def test_timeline_creation(self):
        """Test creating a timeline."""
        timeline = Timeline(name="Main Timeline", description="Primary events")
        
        assert timeline.name == "Main Timeline"
        assert timeline.description == "Primary events"
        assert timeline.nodes == []
        assert timeline.id is not None

    def test_add_node(self):
        """Test adding nodes to timeline."""
        timeline = Timeline(name="Test")
        node1 = StoryNode(title="Event 1", description="First")
        node2 = StoryNode(title="Event 2", description="Second")
        
        timeline.add_node(node1)
        timeline.add_node(node2)
        
        assert timeline.count() == 2
        assert node1.timeline_index == 0
        assert node2.timeline_index == 1

    def test_insert_node(self):
        """Test inserting nodes at specific positions."""
        timeline = Timeline(name="Test")
        node1 = StoryNode(title="Event 1", description="First")
        node2 = StoryNode(title="Event 2", description="Second")
        node3 = StoryNode(title="Event 3", description="Third")
        
        timeline.add_node(node1)
        timeline.add_node(node2)
        timeline.insert_node(1, node3)
        
        assert timeline.count() == 3
        assert timeline.nodes[0] == node1
        assert timeline.nodes[1] == node3
        assert timeline.nodes[2] == node2
        assert node1.timeline_index == 0
        assert node3.timeline_index == 1
        assert node2.timeline_index == 2

    def test_remove_node(self):
        """Test removing nodes from timeline."""
        timeline = Timeline(name="Test")
        node1 = StoryNode(title="Event 1", description="First")
        node2 = StoryNode(title="Event 2", description="Second")
        
        timeline.add_node(node1)
        timeline.add_node(node2)
        
        result = timeline.remove_node(node1.id)
        
        assert result is True
        assert timeline.count() == 1
        assert node2.timeline_index == 0
        
        result = timeline.remove_node("nonexistent")
        assert result is False

    def test_get_node(self):
        """Test getting a node by ID."""
        timeline = Timeline(name="Test")
        node = StoryNode(title="Event", description="Test")
        timeline.add_node(node)
        
        found = timeline.get_node(node.id)
        assert found == node
        
        not_found = timeline.get_node("nonexistent")
        assert not_found is None

    def test_get_nodes_by_type(self):
        """Test filtering nodes by event type."""
        timeline = Timeline(name="Test")
        node1 = StoryNode(title="E1", description="T", event_type=EventType.BETRAYAL)
        node2 = StoryNode(title="E2", description="T", event_type=EventType.REVELATION)
        node3 = StoryNode(title="E3", description="T", event_type=EventType.BETRAYAL)
        
        timeline.add_node(node1)
        timeline.add_node(node2)
        timeline.add_node(node3)
        
        betrayals = timeline.get_nodes_by_type(EventType.BETRAYAL)
        
        assert len(betrayals) == 2
        assert node1 in betrayals
        assert node3 in betrayals

    def test_get_twists(self):
        """Test getting twist nodes."""
        timeline = Timeline(name="Test")
        normal = StoryNode(title="Normal", description="T")
        twist = StoryNode(title="Twist", description="T", is_twist=True)
        
        timeline.add_node(normal)
        timeline.add_node(twist)
        
        twists = timeline.get_twists()
        
        assert len(twists) == 1
        assert twist in twists

    def test_get_revealed_nodes(self):
        """Test getting revealed nodes."""
        timeline = Timeline(name="Test")
        revealed = StoryNode(title="Revealed", description="T", is_revealed=True)
        hidden = StoryNode(title="Hidden", description="T", is_revealed=False)
        
        timeline.add_node(revealed)
        timeline.add_node(hidden)
        
        revealed_nodes = timeline.get_revealed_nodes()
        
        assert len(revealed_nodes) == 1
        assert revealed in revealed_nodes

    def test_to_dict_from_dict(self):
        """Test serialization and deserialization."""
        timeline = Timeline(name="Test Timeline", description="For testing")
        node = StoryNode(title="Event", description="Test event")
        timeline.add_node(node)
        
        data = timeline.to_dict()
        
        assert data["name"] == "Test Timeline"
        assert data["description"] == "For testing"
        assert len(data["nodes"]) == 1
        
        restored = Timeline.from_dict(data)
        
        assert restored.name == "Test Timeline"
        assert restored.description == "For testing"
        assert restored.count() == 1


class TestConspiracyGraph:
    """Tests for the ConspiracyGraph class."""

    def test_graph_creation(self):
        """Test creating a conspiracy graph."""
        graph = ConspiracyGraph(title="Test Conspiracy")
        
        assert graph.title == "Test Conspiracy"
        assert graph.timelines == {}
        assert graph.main_timeline is None

    def test_create_timeline(self):
        """Test creating timelines in the graph."""
        graph = ConspiracyGraph(title="Test")
        
        timeline1 = graph.create_timeline("Main", "Primary timeline")
        timeline2 = graph.create_timeline("Alternate", "Alternate reality")
        
        assert len(graph.timelines) == 2
        assert graph.main_timeline == timeline1.id  # First timeline is main

    def test_get_timeline(self):
        """Test getting a timeline by ID."""
        graph = ConspiracyGraph(title="Test")
        timeline = graph.create_timeline("Main")
        
        found = graph.get_timeline(timeline.id)
        assert found == timeline
        
        not_found = graph.get_timeline("nonexistent")
        assert not_found is None

    def test_get_main_timeline(self):
        """Test getting the main timeline."""
        graph = ConspiracyGraph(title="Test")
        
        assert graph.get_main_timeline() is None
        
        timeline = graph.create_timeline("Main")
        assert graph.get_main_timeline() == timeline

    def test_add_node_to_timeline(self):
        """Test adding nodes to timelines."""
        graph = ConspiracyGraph(title="Test")
        graph.create_timeline("Main")
        
        node = StoryNode(title="Event", description="Test")
        graph.add_node_to_timeline(node)
        
        main = graph.get_main_timeline()
        assert main.count() == 1

    def test_find_node(self):
        """Test finding nodes across timelines."""
        graph = ConspiracyGraph(title="Test")
        graph.create_timeline("Main")
        
        node = StoryNode(title="Event", description="Test")
        graph.add_node_to_timeline(node)
        
        found = graph.find_node(node.id)
        assert found == node
        
        not_found = graph.find_node("nonexistent")
        assert not_found is None

    def test_get_all_nodes(self):
        """Test getting all nodes from all timelines."""
        graph = ConspiracyGraph(title="Test")
        timeline1 = graph.create_timeline("Timeline 1")
        timeline2 = graph.create_timeline("Timeline 2")
        
        node1 = StoryNode(title="E1", description="T")
        node2 = StoryNode(title="E2", description="T")
        
        graph.add_node_to_timeline(node1, timeline1.id)
        graph.add_node_to_timeline(node2, timeline2.id)
        
        all_nodes = graph.get_all_nodes()
        
        assert len(all_nodes) == 2
        assert node1 in all_nodes
        assert node2 in all_nodes

    def test_get_connected_nodes(self):
        """Test getting connected nodes."""
        graph = ConspiracyGraph(title="Test")
        graph.create_timeline("Main")
        
        node1 = StoryNode(title="E1", description="T")
        node2 = StoryNode(title="E2", description="T")
        
        graph.add_node_to_timeline(node1)
        graph.add_node_to_timeline(node2)
        
        node1.connect_to(node2.id, ConnectionType.CAUSES)
        
        connected = graph.get_connected_nodes(node1.id)
        
        assert len(connected) == 1
        assert node2 in connected

    def test_get_character_nodes(self):
        """Test getting nodes by character."""
        graph = ConspiracyGraph(title="Test")
        graph.create_timeline("Main")
        
        node1 = StoryNode(title="E1", description="T", character_ids=["char1"])
        node2 = StoryNode(title="E2", description="T", character_ids=["char2"])
        node3 = StoryNode(title="E3", description="T", character_ids=["char1", "char2"])
        
        graph.add_node_to_timeline(node1)
        graph.add_node_to_timeline(node2)
        graph.add_node_to_timeline(node3)
        
        char1_nodes = graph.get_character_nodes("char1")
        
        assert len(char1_nodes) == 2
        assert node1 in char1_nodes
        assert node3 in char1_nodes

    def test_to_dict_from_dict(self):
        """Test serialization and deserialization."""
        graph = ConspiracyGraph(title="Test Conspiracy")
        timeline = graph.create_timeline("Main", "Main timeline")
        node = StoryNode(title="Event", description="Test")
        graph.add_node_to_timeline(node)
        
        data = graph.to_dict()
        
        assert data["title"] == "Test Conspiracy"
        assert data["main_timeline"] == timeline.id
        assert len(data["timelines"]) == 1
        
        restored = ConspiracyGraph.from_dict(data)
        
        assert restored.title == "Test Conspiracy"
        assert len(restored.timelines) == 1
        assert restored.get_main_timeline().count() == 1

    def test_get_summary(self):
        """Test getting graph summary."""
        graph = ConspiracyGraph(title="Test Conspiracy")
        timeline = graph.create_timeline("Main")
        node = StoryNode(title="Event", description="T", is_twist=True)
        graph.add_node_to_timeline(node)
        
        summary = graph.get_summary()
        
        assert "Test Conspiracy" in summary
        assert "Timelines: 1" in summary
        assert "Total Events: 1" in summary
        assert "Plot Twists: 1" in summary

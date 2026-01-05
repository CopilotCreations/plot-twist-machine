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
        """Test that all event types are defined.

        Verifies that each EventType enum member has the expected string value,
        ensuring the enum is properly configured for serialization and display.
        """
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
        """Test that all connection types are defined.

        Verifies that each ConnectionType enum member has the expected string value,
        ensuring proper relationship labeling between story nodes.
        """
        assert ConnectionType.CAUSES.value == "causes"
        assert ConnectionType.PREVENTS.value == "prevents"
        assert ConnectionType.REVEALS.value == "reveals"
        assert ConnectionType.HIDES.value == "hides"
        assert ConnectionType.PARALLEL.value == "parallel"
        assert ConnectionType.CONTRADICTS.value == "contradicts"


class TestStoryNode:
    """Tests for the StoryNode class."""

    def test_node_creation_minimal(self):
        """Test creating a node with minimal arguments.

        Verifies that a StoryNode can be created with only required parameters
        and that all optional fields are initialized to sensible defaults.
        """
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
        """Test creating a node with all arguments.

        Verifies that a StoryNode can be created with all available parameters
        and that each parameter is correctly stored in the node instance.
        """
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
        """Test adding a character to a node.

        Verifies that characters can be added to a node's character list
        and that duplicate character IDs are not added multiple times.
        """
        node = StoryNode(title="Test", description="Test")
        node.add_character("char1")
        
        assert "char1" in node.character_ids
        
        # Adding duplicate should not duplicate
        node.add_character("char1")
        assert node.character_ids.count("char1") == 1

    def test_remove_character(self):
        """Test removing a character from a node.

        Verifies that characters can be removed from a node and that
        attempting to remove a non-existent character returns False.
        """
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
        """Test connecting nodes.

        Verifies that nodes can be connected to each other with a specified
        connection type, establishing relationships in the story graph.
        """
        node1 = StoryNode(title="Event 1", description="First")
        node2 = StoryNode(title="Event 2", description="Second")
        
        node1.connect_to(node2.id, ConnectionType.CAUSES)
        
        assert node2.id in node1.connections
        assert node1.connections[node2.id] == ConnectionType.CAUSES

    def test_disconnect_from(self):
        """Test disconnecting nodes.

        Verifies that node connections can be removed and that attempting
        to disconnect a non-existent connection returns False.
        """
        node1 = StoryNode(title="Event 1", description="First")
        node2 = StoryNode(title="Event 2", description="Second")
        
        node1.connect_to(node2.id, ConnectionType.CAUSES)
        result = node1.disconnect_from(node2.id)
        
        assert result is True
        assert node2.id not in node1.connections
        
        result = node1.disconnect_from("nonexistent")
        assert result is False

    def test_add_evidence(self):
        """Test adding evidence to a node.

        Verifies that evidence items can be added to a node and that
        duplicate evidence entries are not added multiple times.
        """
        node = StoryNode(title="Test", description="Test")
        node.add_evidence("fingerprints")
        
        assert "fingerprints" in node.evidence
        
        # Adding duplicate should not duplicate
        node.add_evidence("fingerprints")
        assert node.evidence.count("fingerprints") == 1

    def test_reveal_and_hide(self):
        """Test revealing and hiding a node.

        Verifies that nodes can be toggled between revealed and hidden states,
        controlling their visibility in the story narrative.
        """
        node = StoryNode(title="Test", description="Test", is_revealed=False)
        assert node.is_revealed is False
        
        node.reveal()
        assert node.is_revealed is True
        
        node.hide()
        assert node.is_revealed is False

    def test_mark_as_twist(self):
        """Test marking a node as a twist.

        Verifies that a node can be marked as a plot twist, flagging it
        for special treatment in narrative generation.
        """
        node = StoryNode(title="Test", description="Test")
        assert node.is_twist is False
        
        node.mark_as_twist()
        assert node.is_twist is True

    def test_to_dict(self):
        """Test serializing node to dictionary.

        Verifies that a StoryNode can be converted to a dictionary format
        suitable for JSON serialization, with all fields properly converted.
        """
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
        """Test deserializing node from dictionary.

        Verifies that a StoryNode can be reconstructed from a dictionary,
        restoring all fields including enums and connections correctly.
        """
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
        """Test getting node summary.

        Verifies that the summary string contains key information about the node
        including title, event type, location, and twist status.
        """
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
        """Test string representations.

        Verifies that __str__ and __repr__ methods return meaningful
        string representations of the StoryNode instance.
        """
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
        """Test creating a timeline.

        Verifies that a Timeline can be created with a name and description,
        and that it initializes with an empty node list and a unique ID.
        """
        timeline = Timeline(name="Main Timeline", description="Primary events")
        
        assert timeline.name == "Main Timeline"
        assert timeline.description == "Primary events"
        assert timeline.nodes == []
        assert timeline.id is not None

    def test_add_node(self):
        """Test adding nodes to timeline.

        Verifies that nodes can be added to a timeline and that their
        timeline_index is automatically set based on insertion order.
        """
        timeline = Timeline(name="Test")
        node1 = StoryNode(title="Event 1", description="First")
        node2 = StoryNode(title="Event 2", description="Second")
        
        timeline.add_node(node1)
        timeline.add_node(node2)
        
        assert timeline.count() == 2
        assert node1.timeline_index == 0
        assert node2.timeline_index == 1

    def test_insert_node(self):
        """Test inserting nodes at specific positions.

        Verifies that nodes can be inserted at arbitrary positions in the timeline
        and that all subsequent nodes have their timeline_index updated accordingly.
        """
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
        """Test removing nodes from timeline.

        Verifies that nodes can be removed by ID and that remaining nodes
        have their timeline_index values updated to maintain sequence.
        """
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
        """Test getting a node by ID.

        Verifies that nodes can be retrieved by their unique ID and that
        searching for a non-existent ID returns None.
        """
        timeline = Timeline(name="Test")
        node = StoryNode(title="Event", description="Test")
        timeline.add_node(node)
        
        found = timeline.get_node(node.id)
        assert found == node
        
        not_found = timeline.get_node("nonexistent")
        assert not_found is None

    def test_get_nodes_by_type(self):
        """Test filtering nodes by event type.

        Verifies that nodes can be filtered by their EventType, returning
        only those nodes that match the specified event type.
        """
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
        """Test getting twist nodes.

        Verifies that only nodes marked as plot twists are returned
        when filtering for twist events.
        """
        timeline = Timeline(name="Test")
        normal = StoryNode(title="Normal", description="T")
        twist = StoryNode(title="Twist", description="T", is_twist=True)
        
        timeline.add_node(normal)
        timeline.add_node(twist)
        
        twists = timeline.get_twists()
        
        assert len(twists) == 1
        assert twist in twists

    def test_get_revealed_nodes(self):
        """Test getting revealed nodes.

        Verifies that only nodes with is_revealed=True are returned
        when filtering for revealed events.
        """
        timeline = Timeline(name="Test")
        revealed = StoryNode(title="Revealed", description="T", is_revealed=True)
        hidden = StoryNode(title="Hidden", description="T", is_revealed=False)
        
        timeline.add_node(revealed)
        timeline.add_node(hidden)
        
        revealed_nodes = timeline.get_revealed_nodes()
        
        assert len(revealed_nodes) == 1
        assert revealed in revealed_nodes

    def test_to_dict_from_dict(self):
        """Test serialization and deserialization.

        Verifies that a Timeline can be converted to a dictionary and back,
        preserving all properties including contained nodes.
        """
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
        """Test creating a conspiracy graph.

        Verifies that a ConspiracyGraph can be created with a title and
        initializes with empty timelines and no main timeline set.
        """
        graph = ConspiracyGraph(title="Test Conspiracy")
        
        assert graph.title == "Test Conspiracy"
        assert graph.timelines == {}
        assert graph.main_timeline is None

    def test_create_timeline(self):
        """Test creating timelines in the graph.

        Verifies that timelines can be created within the graph and that
        the first timeline created is automatically set as the main timeline.
        """
        graph = ConspiracyGraph(title="Test")
        
        timeline1 = graph.create_timeline("Main", "Primary timeline")
        timeline2 = graph.create_timeline("Alternate", "Alternate reality")
        
        assert len(graph.timelines) == 2
        assert graph.main_timeline == timeline1.id  # First timeline is main

    def test_get_timeline(self):
        """Test getting a timeline by ID.

        Verifies that timelines can be retrieved by their unique ID and
        that searching for a non-existent ID returns None.
        """
        graph = ConspiracyGraph(title="Test")
        timeline = graph.create_timeline("Main")
        
        found = graph.get_timeline(timeline.id)
        assert found == timeline
        
        not_found = graph.get_timeline("nonexistent")
        assert not_found is None

    def test_get_main_timeline(self):
        """Test getting the main timeline.

        Verifies that the main timeline can be retrieved and that it
        returns None when no timelines have been created yet.
        """
        graph = ConspiracyGraph(title="Test")
        
        assert graph.get_main_timeline() is None
        
        timeline = graph.create_timeline("Main")
        assert graph.get_main_timeline() == timeline

    def test_add_node_to_timeline(self):
        """Test adding nodes to timelines.

        Verifies that nodes can be added to the main timeline by default
        when no specific timeline ID is provided.
        """
        graph = ConspiracyGraph(title="Test")
        graph.create_timeline("Main")
        
        node = StoryNode(title="Event", description="Test")
        graph.add_node_to_timeline(node)
        
        main = graph.get_main_timeline()
        assert main.count() == 1

    def test_find_node(self):
        """Test finding nodes across timelines.

        Verifies that nodes can be found by ID across all timelines
        and that searching for a non-existent ID returns None.
        """
        graph = ConspiracyGraph(title="Test")
        graph.create_timeline("Main")
        
        node = StoryNode(title="Event", description="Test")
        graph.add_node_to_timeline(node)
        
        found = graph.find_node(node.id)
        assert found == node
        
        not_found = graph.find_node("nonexistent")
        assert not_found is None

    def test_get_all_nodes(self):
        """Test getting all nodes from all timelines.

        Verifies that all nodes from all timelines in the graph can be
        retrieved as a single combined list.
        """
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
        """Test getting connected nodes.

        Verifies that all nodes connected to a given source node can be
        retrieved based on the node's connection relationships.
        """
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
        """Test getting nodes by character.

        Verifies that all nodes involving a specific character can be
        retrieved by searching across all timelines in the graph.
        """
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
        """Test serialization and deserialization.

        Verifies that a ConspiracyGraph can be converted to a dictionary
        and restored, preserving all timelines, nodes, and relationships.
        """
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
        """Test getting graph summary.

        Verifies that the summary string includes key statistics about
        the conspiracy graph including title, timeline count, and twist count.
        """
        graph = ConspiracyGraph(title="Test Conspiracy")
        timeline = graph.create_timeline("Main")
        node = StoryNode(title="Event", description="T", is_twist=True)
        graph.add_node_to_timeline(node)
        
        summary = graph.get_summary()
        
        assert "Test Conspiracy" in summary
        assert "Timelines: 1" in summary
        assert "Total Events: 1" in summary
        assert "Plot Twists: 1" in summary

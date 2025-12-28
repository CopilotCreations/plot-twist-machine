"""
Unit tests for the Utils module.

Tests cover utility functions, HistoryTracker, and ASCIIVisualizer.
"""

import pytest
import os
import json
import tempfile
from pathlib import Path

from src.utils import (
    generate_random_name, generate_random_role,
    generate_random_traits, generate_random_location,
    generate_random_character, generate_event_description,
    save_conspiracy, load_conspiracy, list_saved_conspiracies,
    HistoryTracker, ASCIIVisualizer,
    FIRST_NAMES, LAST_NAMES, ROLES, TRAITS, LOCATIONS
)
from src.character import Character, CharacterRegistry, Allegiance, Motivation
from src.story_node import StoryNode, Timeline, ConspiracyGraph, EventType


class TestRandomGenerators:
    """Tests for random generation functions."""

    def test_generate_random_name(self):
        """Test random name generation."""
        name = generate_random_name()
        
        parts = name.split()
        assert len(parts) == 2
        assert parts[0] in FIRST_NAMES
        assert parts[1] in LAST_NAMES

    def test_generate_random_role(self):
        """Test random role generation."""
        role = generate_random_role()
        assert role in ROLES

    def test_generate_random_traits(self):
        """Test random traits generation."""
        traits = generate_random_traits(3)
        
        assert len(traits) == 3
        assert all(t in TRAITS for t in traits)
        # Should be unique
        assert len(traits) == len(set(traits))

    def test_generate_random_traits_max_count(self):
        """Test traits generation with count exceeding available."""
        traits = generate_random_traits(100)
        assert len(traits) == len(TRAITS)

    def test_generate_random_location(self):
        """Test random location generation."""
        location = generate_random_location()
        assert location in LOCATIONS

    def test_generate_random_character(self):
        """Test random character generation."""
        char = generate_random_character(timeline_index=5)
        
        assert char.name is not None
        assert char.role is not None
        assert len(char.traits) > 0
        assert isinstance(char.motivation, Motivation)
        assert isinstance(char.allegiance, Allegiance)
        assert char.introduction_timeline == 5

    def test_generate_event_description(self):
        """Test event description generation."""
        desc = generate_event_description(EventType.REVELATION, "the moon landing")
        
        assert "the moon landing" in desc
        assert desc.endswith(".")


class TestHistoryTracker:
    """Tests for the HistoryTracker class."""

    def test_tracker_creation(self):
        """Test creating a history tracker."""
        tracker = HistoryTracker()
        
        assert tracker.count() == 0
        assert tracker.can_undo() is False
        assert tracker.can_redo() is False

    def test_record_action(self):
        """Test recording actions."""
        tracker = HistoryTracker()
        
        tracker.record("add_character", {"name": "Test"}, "Added character Test")
        
        assert tracker.count() == 1
        assert tracker.can_undo() is True

    def test_get_last(self):
        """Test getting the last action."""
        tracker = HistoryTracker()
        
        assert tracker.get_last() is None
        
        tracker.record("action1", {"key": "value1"})
        tracker.record("action2", {"key": "value2"})
        
        last = tracker.get_last()
        assert last["action"] == "action2"

    def test_get_history(self):
        """Test getting recent history."""
        tracker = HistoryTracker()
        
        for i in range(5):
            tracker.record(f"action{i}", {"index": i})
        
        history = tracker.get_history(3)
        
        assert len(history) == 3
        assert history[0]["action"] == "action2"
        assert history[2]["action"] == "action4"

    def test_undo_redo(self):
        """Test undo and redo functionality."""
        tracker = HistoryTracker()
        
        tracker.record("action1", {"data": 1})
        tracker.record("action2", {"data": 2})
        
        # Undo
        undone = tracker.pop_for_undo()
        assert undone["action"] == "action2"
        assert tracker.count() == 1
        assert tracker.can_redo() is True
        
        # Redo
        redone = tracker.pop_for_redo()
        assert redone["action"] == "action2"
        assert tracker.count() == 2
        assert tracker.can_redo() is False

    def test_undo_empty_history(self):
        """Test undo on empty history."""
        tracker = HistoryTracker()
        result = tracker.pop_for_undo()
        assert result is None

    def test_redo_empty_stack(self):
        """Test redo with empty redo stack."""
        tracker = HistoryTracker()
        result = tracker.pop_for_redo()
        assert result is None

    def test_new_action_clears_redo(self):
        """Test that new action clears redo stack."""
        tracker = HistoryTracker()
        
        tracker.record("action1", {})
        tracker.record("action2", {})
        tracker.pop_for_undo()
        
        assert tracker.can_redo() is True
        
        tracker.record("action3", {})
        
        assert tracker.can_redo() is False

    def test_max_history(self):
        """Test history trimming at max capacity."""
        tracker = HistoryTracker(max_history=5)
        
        for i in range(10):
            tracker.record(f"action{i}", {})
        
        assert tracker.count() == 5
        history = tracker.get_history(10)
        assert history[0]["action"] == "action5"

    def test_clear(self):
        """Test clearing history."""
        tracker = HistoryTracker()
        
        tracker.record("action", {})
        tracker.pop_for_undo()
        
        tracker.clear()
        
        assert tracker.count() == 0
        assert tracker.can_undo() is False
        assert tracker.can_redo() is False


class TestASCIIVisualizer:
    """Tests for the ASCIIVisualizer class."""

    def test_create_box(self):
        """Test creating an ASCII box."""
        content = ["Line 1", "Line 2", "Line 3"]
        box = ASCIIVisualizer.create_box("Title", content)
        
        assert "Title" in box
        assert "Line 1" in box
        assert "Line 2" in box
        assert "Line 3" in box
        assert "┌" in box
        assert "└" in box

    def test_create_box_empty_content(self):
        """Test creating a box with no content."""
        box = ASCIIVisualizer.create_box("Empty", [])
        
        assert "Empty" in box
        assert "┌" in box
        assert "└" in box

    def test_visualize_timeline_empty(self):
        """Test visualizing an empty timeline."""
        timeline = Timeline(name="Empty Timeline")
        vis = ASCIIVisualizer.visualize_timeline(timeline)
        
        assert "No events" in vis

    def test_visualize_timeline_with_nodes(self):
        """Test visualizing a timeline with nodes."""
        timeline = Timeline(name="Test Timeline")
        node1 = StoryNode(title="Event 1", description="T", event_type=EventType.REVELATION)
        node2 = StoryNode(title="Event 2", description="T", event_type=EventType.TWIST, is_twist=True)
        timeline.add_node(node1)
        timeline.add_node(node2)
        
        vis = ASCIIVisualizer.visualize_timeline(timeline)
        
        assert "Test Timeline" in vis
        assert "Event 1" in vis
        assert "Event 2" in vis
        assert "★" in vis  # Twist marker

    def test_visualize_character_map_empty(self):
        """Test visualizing with no characters."""
        vis = ASCIIVisualizer.visualize_character_map([])
        assert "No characters" in vis

    def test_visualize_character_map(self):
        """Test visualizing characters."""
        chars = [
            Character(name="Agent A", role="spy", allegiance=Allegiance.GOVERNMENT,
                     motivation=Motivation.TRUTH, traits=["cunning"]),
            Character(name="Agent B", role="handler", allegiance=Allegiance.SHADOW_ORGANIZATION,
                     motivation=Motivation.POWER)
        ]
        
        vis = ASCIIVisualizer.visualize_character_map(chars)
        
        assert "Agent A" in vis
        assert "Agent B" in vis
        assert "spy" in vis
        assert "handler" in vis

    def test_visualize_conspiracy_map(self):
        """Test visualizing a full conspiracy map."""
        graph = ConspiracyGraph(title="Test Conspiracy")
        timeline = graph.create_timeline("Main")
        node = StoryNode(title="Event", description="Test")
        graph.add_node_to_timeline(node)
        
        registry = CharacterRegistry()
        char = Character(name="Agent X", role="operative")
        registry.add_character(char)
        
        vis = ASCIIVisualizer.visualize_conspiracy_map(graph, registry)
        
        assert "CONSPIRACY MAP" in vis
        assert "Test Conspiracy" in vis
        assert "Timelines:" in vis
        assert "Events:" in vis
        assert "Agent X" in vis

    def test_visualize_relationship_web_empty(self):
        """Test visualizing empty relationship web."""
        vis = ASCIIVisualizer.visualize_relationship_web([])
        assert "No relationships" in vis

    def test_visualize_relationship_web(self):
        """Test visualizing relationships."""
        char1 = Character(name="Agent A", role="spy")
        char2 = Character(name="Agent B", role="handler")
        char1.add_relationship(char2.id, "reports to")
        
        vis = ASCIIVisualizer.visualize_relationship_web([char1, char2])
        
        assert "Agent A" in vis
        assert "reports to" in vis


class TestSaveLoad:
    """Tests for save/load functionality."""

    def test_save_conspiracy(self):
        """Test saving a conspiracy to file."""
        graph = ConspiracyGraph(title="Test Conspiracy")
        timeline = graph.create_timeline("Main")
        node = StoryNode(title="Event", description="Test")
        graph.add_node_to_timeline(node)
        
        registry = CharacterRegistry()
        char = Character(name="Test Char", role="test")
        registry.add_character(char)
        
        with tempfile.TemporaryDirectory() as tmpdir:
            filepath = os.path.join(tmpdir, "test_save.json")
            
            result = save_conspiracy(graph, registry, filepath)
            
            assert result is True
            assert os.path.exists(filepath)
            
            # Verify content
            with open(filepath, 'r') as f:
                data = json.load(f)
            
            assert data["version"] == "1.0"
            assert "saved_at" in data
            assert data["conspiracy"]["title"] == "Test Conspiracy"
            assert len(data["characters"]) == 1

    def test_load_conspiracy(self):
        """Test loading a conspiracy from file."""
        graph = ConspiracyGraph(title="Load Test")
        timeline = graph.create_timeline("Main")
        node = StoryNode(title="Event", description="Test")
        graph.add_node_to_timeline(node)
        
        registry = CharacterRegistry()
        char = Character(name="Load Char", role="test")
        registry.add_character(char)
        
        with tempfile.TemporaryDirectory() as tmpdir:
            filepath = os.path.join(tmpdir, "test_load.json")
            save_conspiracy(graph, registry, filepath)
            
            result = load_conspiracy(filepath)
            
            assert result is not None
            assert result["graph"].title == "Load Test"
            assert result["characters"].count() == 1
            assert result["characters"].find_by_name("Load Char") is not None

    def test_load_nonexistent_file(self):
        """Test loading from non-existent file."""
        result = load_conspiracy("nonexistent_file.json")
        assert result is None

    def test_list_saved_conspiracies(self):
        """Test listing saved conspiracies."""
        with tempfile.TemporaryDirectory() as tmpdir:
            # Create some test files
            Path(os.path.join(tmpdir, "conspiracy1.json")).touch()
            Path(os.path.join(tmpdir, "conspiracy2.json")).touch()
            Path(os.path.join(tmpdir, "other.txt")).touch()
            
            files = list_saved_conspiracies(tmpdir)
            
            assert len(files) == 2
            assert any("conspiracy1.json" in f for f in files)
            assert any("conspiracy2.json" in f for f in files)

    def test_list_saved_conspiracies_empty_dir(self):
        """Test listing from empty directory."""
        with tempfile.TemporaryDirectory() as tmpdir:
            files = list_saved_conspiracies(tmpdir)
            assert files == []

    def test_list_saved_conspiracies_nonexistent_dir(self):
        """Test listing from non-existent directory."""
        files = list_saved_conspiracies("nonexistent_directory_12345")
        assert files == []

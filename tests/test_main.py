"""
Unit tests for the Main module (console application).

Tests cover the ConsoleApp class and helper functions.
"""

import pytest
from unittest.mock import patch, MagicMock
from io import StringIO

from src.main import (
    ConsoleApp, Colors,
    print_header, print_help, print_narrative,
    print_info, print_success, print_error, print_warning
)


class TestColors:
    """Tests for the Colors class."""

    def test_color_codes_defined(self):
        """Test that all color codes are defined.

        Verifies that each color constant in the Colors class has a non-None value.
        """
        assert Colors.HEADER is not None
        assert Colors.BLUE is not None
        assert Colors.CYAN is not None
        assert Colors.GREEN is not None
        assert Colors.YELLOW is not None
        assert Colors.RED is not None
        assert Colors.ENDC is not None
        assert Colors.BOLD is not None
        assert Colors.UNDERLINE is not None

    def test_color_codes_are_ansi(self):
        """Test that color codes are ANSI escape sequences.

        Validates that color codes follow the ANSI escape sequence format.
        """
        assert Colors.HEADER.startswith('\033[')
        assert Colors.ENDC == '\033[0m'


class TestPrintFunctions:
    """Tests for print helper functions."""

    def test_print_info(self, capsys):
        """Test print_info function.

        Args:
            capsys: Pytest fixture to capture stdout and stderr.
        """
        print_info("Test message")
        captured = capsys.readouterr()
        assert "Test message" in captured.out

    def test_print_success(self, capsys):
        """Test print_success function.

        Args:
            capsys: Pytest fixture to capture stdout and stderr.
        """
        print_success("Success message")
        captured = capsys.readouterr()
        assert "Success message" in captured.out

    def test_print_error(self, capsys):
        """Test print_error function.

        Args:
            capsys: Pytest fixture to capture stdout and stderr.
        """
        print_error("Error message")
        captured = capsys.readouterr()
        assert "Error message" in captured.out

    def test_print_warning(self, capsys):
        """Test print_warning function.

        Args:
            capsys: Pytest fixture to capture stdout and stderr.
        """
        print_warning("Warning message")
        captured = capsys.readouterr()
        assert "Warning message" in captured.out

    def test_print_narrative(self, capsys):
        """Test print_narrative function.

        Args:
            capsys: Pytest fixture to capture stdout and stderr.
        """
        print_narrative("Narrative text")
        captured = capsys.readouterr()
        assert "Narrative text" in captured.out
        assert "─" in captured.out

    def test_print_header(self, capsys):
        """Test print_header function.

        Args:
            capsys: Pytest fixture to capture stdout and stderr.
        """
        print_header()
        captured = capsys.readouterr()
        # Check for the ASCII art content - looking for "GENERATOR" which is spelled out
        assert "G E N E R A T O R" in captured.out or "GENERATOR" in captured.out or len(captured.out) > 100

    def test_print_help(self, capsys):
        """Test print_help function.

        Args:
            capsys: Pytest fixture to capture stdout and stderr.
        """
        print_help()
        captured = capsys.readouterr()
        assert "COMMANDS" in captured.out or "help" in captured.out.lower()


class TestConsoleApp:
    """Tests for the ConsoleApp class."""

    def test_app_creation(self):
        """Test creating a console app.

        Verifies that a new ConsoleApp instance is properly initialized with
        default values.
        """
        app = ConsoleApp()
        
        assert app.generator is not None
        assert app.running is True
        assert app.has_active_conspiracy is False

    def test_require_active_conspiracy_false(self, capsys):
        """Test require_active_conspiracy when no conspiracy is active.

        Args:
            capsys: Pytest fixture to capture stdout and stderr.
        """
        app = ConsoleApp()
        
        result = app.require_active_conspiracy()
        
        assert result is False
        captured = capsys.readouterr()
        assert "No active conspiracy" in captured.out

    def test_require_active_conspiracy_true(self):
        """Test require_active_conspiracy when conspiracy is active.

        Verifies that the method returns True when a conspiracy is active.
        """
        app = ConsoleApp()
        app.has_active_conspiracy = True
        
        result = app.require_active_conspiracy()
        
        assert result is True

    def test_cmd_new(self, capsys):
        """Test the 'new' command.

        Args:
            capsys: Pytest fixture to capture stdout and stderr.
        """
        app = ConsoleApp()
        
        app.cmd_new("moon landing")
        
        assert app.has_active_conspiracy is True
        captured = capsys.readouterr()
        assert "moon landing" in captured.out.lower() or "Conspiracy" in captured.out

    def test_cmd_new_no_topic(self, capsys):
        """Test 'new' command without topic.

        Args:
            capsys: Pytest fixture to capture stdout and stderr.
        """
        app = ConsoleApp()
        
        app.cmd_new("")
        
        assert app.has_active_conspiracy is False
        captured = capsys.readouterr()
        assert "topic" in captured.out.lower()

    def test_cmd_expand(self, capsys):
        """Test the 'expand' command.

        Args:
            capsys: Pytest fixture to capture stdout and stderr.
        """
        app = ConsoleApp()
        app.cmd_new("test")
        
        app.cmd_expand("")
        
        captured = capsys.readouterr()
        # Should produce some output
        assert len(captured.out) > 0

    def test_cmd_expand_no_conspiracy(self, capsys):
        """Test 'expand' without active conspiracy.

        Args:
            capsys: Pytest fixture to capture stdout and stderr.
        """
        app = ConsoleApp()
        
        app.cmd_expand("")
        
        captured = capsys.readouterr()
        assert "No active conspiracy" in captured.out

    def test_cmd_twist(self, capsys):
        """Test the 'twist' command.

        Args:
            capsys: Pytest fixture to capture stdout and stderr.
        """
        app = ConsoleApp()
        app.cmd_new("test")
        
        app.cmd_twist("")
        
        captured = capsys.readouterr()
        assert "TWIST" in captured.out or "twist" in captured.out.lower()

    def test_cmd_character(self, capsys):
        """Test the 'character' command.

        Args:
            capsys: Pytest fixture to capture stdout and stderr.
        """
        app = ConsoleApp()
        app.cmd_new("test")
        
        initial_count = app.generator.characters.count()
        app.cmd_character("Agent X")
        
        assert app.generator.characters.count() == initial_count + 1
        captured = capsys.readouterr()
        assert "Agent X" in captured.out

    def test_cmd_character_random_name(self, capsys):
        """Test 'character' command without name.

        Args:
            capsys: Pytest fixture to capture stdout and stderr.
        """
        app = ConsoleApp()
        app.cmd_new("test")
        
        initial_count = app.generator.characters.count()
        app.cmd_character("")
        
        assert app.generator.characters.count() == initial_count + 1

    def test_cmd_event(self, capsys):
        """Test the 'event' command.

        Args:
            capsys: Pytest fixture to capture stdout and stderr.
        """
        app = ConsoleApp()
        app.cmd_new("test")
        
        app.cmd_event("betrayal")
        
        captured = capsys.readouterr()
        assert "Betrayal" in captured.out or "event" in captured.out.lower()

    def test_cmd_event_invalid_type(self, capsys):
        """Test 'event' command with invalid type.

        Args:
            capsys: Pytest fixture to capture stdout and stderr.
        """
        app = ConsoleApp()
        app.cmd_new("test")
        
        app.cmd_event("invalid_event_type")
        
        captured = capsys.readouterr()
        assert "Unknown event type" in captured.out

    def test_cmd_summary(self, capsys):
        """Test the 'summary' command.

        Args:
            capsys: Pytest fixture to capture stdout and stderr.
        """
        app = ConsoleApp()
        app.cmd_new("test topic")
        
        app.cmd_summary("")
        
        captured = capsys.readouterr()
        assert "test topic" in captured.out.lower() or "Characters" in captured.out

    def test_cmd_narrative(self, capsys):
        """Test the 'narrative' command.

        Args:
            capsys: Pytest fixture to capture stdout and stderr.
        """
        app = ConsoleApp()
        app.cmd_new("test")
        
        app.cmd_narrative("")
        
        captured = capsys.readouterr()
        # Should output the narrative
        assert len(captured.out) > 0

    def test_cmd_map(self, capsys):
        """Test the 'map' command.

        Args:
            capsys: Pytest fixture to capture stdout and stderr.
        """
        app = ConsoleApp()
        app.cmd_new("test")
        
        app.cmd_map("")
        
        captured = capsys.readouterr()
        assert "CONSPIRACY" in captured.out or "Map" in captured.out or "map" in captured.out.lower()

    def test_cmd_characters(self, capsys):
        """Test the 'characters' command.

        Args:
            capsys: Pytest fixture to capture stdout and stderr.
        """
        app = ConsoleApp()
        app.cmd_new("test")
        app.cmd_character("Agent A")
        
        app.cmd_characters("")
        
        captured = capsys.readouterr()
        assert "Agent A" in captured.out

    def test_cmd_characters_empty(self, capsys):
        """Test 'characters' with no additional characters.

        Args:
            capsys: Pytest fixture to capture stdout and stderr.
        """
        app = ConsoleApp()
        app.cmd_new("test")
        # Clear all characters for this test
        app.generator.characters.clear()
        
        app.cmd_characters("")
        
        captured = capsys.readouterr()
        assert "No characters" in captured.out or "CHARACTER" in captured.out

    def test_cmd_timeline(self, capsys):
        """Test the 'timeline' command.

        Args:
            capsys: Pytest fixture to capture stdout and stderr.
        """
        app = ConsoleApp()
        app.cmd_new("test")
        
        app.cmd_timeline("")
        
        captured = capsys.readouterr()
        assert "TIMELINE" in captured.out or "timeline" in captured.out.lower()

    def test_cmd_quit(self, capsys):
        """Test the 'quit' command.

        Args:
            capsys: Pytest fixture to capture stdout and stderr.
        """
        app = ConsoleApp()
        
        app.cmd_quit("")
        
        assert app.running is False
        captured = capsys.readouterr()
        assert "Goodbye" in captured.out or "goodbye" in captured.out.lower()

    def test_cmd_list_empty(self, capsys):
        """Test 'list' command with no saves.

        Args:
            capsys: Pytest fixture to capture stdout and stderr.
        """
        app = ConsoleApp()
        
        with patch('src.main.list_saved_conspiracies', return_value=[]):
            app.cmd_list("")
        
        captured = capsys.readouterr()
        assert "No saved" in captured.out

    def test_cmd_list_with_files(self, capsys):
        """Test 'list' command with saved files.

        Args:
            capsys: Pytest fixture to capture stdout and stderr.
        """
        app = ConsoleApp()
        
        with patch('src.main.list_saved_conspiracies', return_value=['test1.json', 'test2.json']):
            app.cmd_list("")
        
        captured = capsys.readouterr()
        assert "test1.json" in captured.out or "Saved" in captured.out

    def test_process_command_unknown(self, capsys):
        """Test processing an unknown command.

        Args:
            capsys: Pytest fixture to capture stdout and stderr.
        """
        app = ConsoleApp()
        
        app.process_command("unknown_command")
        
        captured = capsys.readouterr()
        assert "Unknown command" in captured.out

    def test_process_command_help(self, capsys):
        """Test processing 'help' command.

        Args:
            capsys: Pytest fixture to capture stdout and stderr.
        """
        app = ConsoleApp()
        
        app.process_command("help")
        
        captured = capsys.readouterr()
        assert "COMMANDS" in captured.out or "help" in captured.out.lower()

    def test_process_command_with_args(self, capsys):
        """Test processing command with arguments.

        Args:
            capsys: Pytest fixture to capture stdout and stderr.
        """
        app = ConsoleApp()
        
        app.process_command("new test topic")
        
        assert app.has_active_conspiracy is True

    def test_cmd_save_no_conspiracy(self, capsys):
        """Test 'save' without active conspiracy.

        Args:
            capsys: Pytest fixture to capture stdout and stderr.
        """
        app = ConsoleApp()
        
        app.cmd_save("test.json")
        
        captured = capsys.readouterr()
        assert "No active conspiracy" in captured.out

    def test_cmd_load_no_filename(self, capsys):
        """Test 'load' without filename.

        Args:
            capsys: Pytest fixture to capture stdout and stderr.
        """
        app = ConsoleApp()
        
        app.cmd_load("")
        
        captured = capsys.readouterr()
        assert "filename" in captured.out.lower()

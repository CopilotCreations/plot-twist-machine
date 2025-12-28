# Conspiracy Generator - Architecture Documentation

## Overview

The Conspiracy Generator is a modular Python application designed to create dynamic, evolving conspiracy narratives. The system uses a component-based architecture that separates concerns between character management, story structure, narrative generation, and user interaction.

## System Architecture

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                           CONSPIRACY GENERATOR                               │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                              │
│  ┌─────────────┐    ┌─────────────────────────────────────────────────────┐ │
│  │   run.py    │───>│                    src/main.py                      │ │
│  │ Entry Point │    │                  ConsoleApp                         │ │
│  └─────────────┘    │  - User input processing                            │ │
│                     │  - Command dispatch                                  │ │
│                     │  - Terminal UI rendering                             │ │
│                     └────────────────────┬────────────────────────────────┘ │
│                                          │                                   │
│                                          ▼                                   │
│  ┌───────────────────────────────────────────────────────────────────────┐  │
│  │                   src/conspiracy_generator.py                          │  │
│  │                      ConspiracyGenerator                               │  │
│  │  - Orchestrates narrative creation                                     │  │
│  │  - Manages state and history                                           │  │
│  │  - Integrates LLM providers                                            │  │
│  └──────────┬─────────────────────────────────────────────────────────────┘  │
│             │                                                                │
│             │           Uses                                                 │
│             ▼                                                                │
│  ┌──────────────────────┐  ┌────────────────────┐  ┌────────────────────┐   │
│  │  src/character.py    │  │  src/story_node.py │  │    src/utils.py    │   │
│  │  - Character class   │  │  - StoryNode class │  │  - Random gen      │   │
│  │  - CharacterRegistry │  │  - Timeline class  │  │  - History tracker │   │
│  │  - Allegiance enum   │  │  - ConspiracyGraph │  │  - ASCII visualize │   │
│  │  - Motivation enum   │  │  - EventType enum  │  │  - Save/load funcs │   │
│  └──────────────────────┘  └────────────────────┘  └────────────────────┘   │
│                                                                              │
│  ┌───────────────────────────────────────────────────────────────────────┐  │
│  │                         LLM Provider Layer                             │  │
│  │  ┌─────────────────┐  ┌────────────────────────────────────────────┐  │  │
│  │  │  LLMProvider    │  │  MockLLMProvider                           │  │  │
│  │  │  (Abstract)     │◄─│  - Template-based generation               │  │  │
│  │  │                 │  │  - No external API required                │  │  │
│  │  └─────────────────┘  └────────────────────────────────────────────┘  │  │
│  │                                                                        │  │
│  │  Future Implementations:                                               │  │
│  │  - OpenAIProvider                                                      │  │
│  │  - AnthropicProvider                                                   │  │
│  │  - AzureOpenAIProvider                                                 │  │
│  └───────────────────────────────────────────────────────────────────────┘  │
│                                                                              │
└─────────────────────────────────────────────────────────────────────────────┘
```

## Module Descriptions

### 1. Entry Point (`run.py`)

The application entry point that configures the Python path and launches the console application.

**Responsibilities:**
- Set up the execution environment
- Import and invoke the main application

### 2. Main Module (`src/main.py`)

The console interface layer that handles user interaction.

**Key Components:**
- `ConsoleApp`: Main application class managing the interaction loop
- `Colors`: ANSI color codes for terminal styling
- Helper functions for formatted output

**Responsibilities:**
- Parse and dispatch user commands
- Render terminal UI with ASCII styling
- Manage application state (running, active conspiracy)
- Provide user feedback and help

### 3. Conspiracy Generator (`src/conspiracy_generator.py`)

The core orchestrator that coordinates all components to generate narratives.

**Key Components:**
- `LLMProvider`: Abstract base class for text generation providers
- `MockLLMProvider`: Template-based implementation for offline use
- `ConspiracyGenerator`: Main generator class

**Responsibilities:**
- Create and manage conspiracy narratives
- Integrate with LLM providers for text generation
- Coordinate character and story node creation
- Track narrative history for undo/redo
- Handle save/load operations

### 4. Character Module (`src/character.py`)

Manages all character-related functionality.

**Key Components:**
- `Character`: Dataclass representing a character with traits, motivations, and relationships
- `CharacterRegistry`: Container for managing multiple characters
- `Allegiance`: Enum for character allegiances
- `Motivation`: Enum for character motivations

**Responsibilities:**
- Create and modify characters
- Track character relationships
- Manage character secrets and traits
- Serialize/deserialize characters

### 5. Story Node Module (`src/story_node.py`)

Manages the story structure and timeline.

**Key Components:**
- `StoryNode`: Represents a single event in the narrative
- `Timeline`: Collection of ordered story nodes
- `ConspiracyGraph`: Graph structure managing multiple timelines
- `EventType`: Enum for types of events
- `ConnectionType`: Enum for relationships between nodes

**Responsibilities:**
- Create and manage story events
- Track connections between events
- Manage multiple timelines
- Support narrative branching

### 6. Utilities Module (`src/utils.py`)

Provides helper functions and utility classes.

**Key Components:**
- `HistoryTracker`: Undo/redo functionality
- `ASCIIVisualizer`: Terminal-based visualization
- Random generation functions
- Save/load functions

**Responsibilities:**
- Generate random names, roles, traits, locations
- Track action history
- Create ASCII visualizations
- Persist and restore conspiracy state

## Data Flow

### Narrative Generation Flow

```
User Input (topic)
        │
        ▼
┌───────────────────┐
│ ConspiracyGenerator│
│ start_new_conspiracy│
└─────────┬─────────┘
          │
          ▼
┌─────────────────────────────────────────────────────────────────┐
│ 1. Reset state (characters, graph, history)                     │
│ 2. Create main Timeline                                         │
│ 3. Generate protagonist Character                               │
│ 4. Call LLMProvider.generate_narrative()                        │
│ 5. Create initial StoryNode                                     │
│ 6. Add to ConspiracyGraph                                       │
│ 7. Record in HistoryTracker                                     │
│ 8. Return narrative                                             │
└─────────────────────────────────────────────────────────────────┘
          │
          ▼
Console Output (narrative)
```

### Command Processing Flow

```
User Command
      │
      ▼
┌────────────────┐
│  ConsoleApp    │
│ process_command│
└───────┬────────┘
        │
        ▼
┌────────────────────────────────────────┐
│ Parse command and arguments            │
│ Dispatch to appropriate cmd_* method   │
└───────────────────┬────────────────────┘
                    │
        ┌───────────┴───────────┐
        ▼                       ▼
┌───────────────┐       ┌───────────────┐
│ State Check   │       │ Generator     │
│ (active?)     │──────>│ Method Call   │
└───────────────┘       └───────┬───────┘
                                │
                                ▼
                        ┌───────────────┐
                        │ Console Output│
                        └───────────────┘
```

## Design Patterns

### 1. Strategy Pattern (LLM Providers)

The `LLMProvider` abstract class defines the interface for text generation, allowing different implementations (mock, OpenAI, Anthropic) to be swapped without changing the generator logic.

```python
class LLMProvider(ABC):
    @abstractmethod
    def generate_narrative(self, topic, context, max_tokens): ...
    @abstractmethod
    def generate_character_description(self, character, role_context): ...
    @abstractmethod
    def generate_twist(self, current_narrative, characters): ...
    @abstractmethod
    def rewrite_narrative(self, original, new_element, context): ...
```

### 2. Registry Pattern (Character Management)

The `CharacterRegistry` provides centralized character management with lookup and filtering capabilities.

### 3. Composite Pattern (Conspiracy Graph)

The `ConspiracyGraph` composes multiple `Timeline` objects, each containing multiple `StoryNode` objects, creating a hierarchical structure.

### 4. Command Pattern (Console Commands)

The console application maps user commands to handler methods, providing a clean separation between input parsing and command execution.

### 5. Memento Pattern (History Tracking)

The `HistoryTracker` captures and stores snapshots of actions, enabling undo/redo functionality.

## Data Persistence

### Save File Format (JSON)

```json
{
  "version": "1.0",
  "saved_at": "2024-01-01T12:00:00",
  "conspiracy": {
    "id": "abc123",
    "title": "The Moon Landing Conspiracy",
    "main_timeline": "timeline_id",
    "timelines": {
      "timeline_id": {
        "id": "timeline_id",
        "name": "Main Timeline",
        "description": "Primary events",
        "nodes": [...]
      }
    }
  },
  "characters": [
    {
      "id": "char123",
      "name": "Agent X",
      "role": "investigator",
      "traits": ["cunning", "paranoid"],
      "motivation": "truth",
      "allegiance": "independent",
      ...
    }
  ]
}
```

## Extension Points

### Adding a New LLM Provider

1. Create a new class inheriting from `LLMProvider`
2. Implement all abstract methods
3. Update `ConspiracyGenerator` to accept the new provider
4. Add configuration support in `.env`

```python
class OpenAIProvider(LLMProvider):
    def __init__(self, api_key: str, model: str = "gpt-4"):
        self.client = OpenAI(api_key=api_key)
        self.model = model
    
    def generate_narrative(self, topic, context, max_tokens=500):
        # Implementation using OpenAI API
        ...
```

### Adding New Event Types

1. Add new value to `EventType` enum in `story_node.py`
2. Add corresponding templates to `EVENT_DESCRIPTIONS` in `utils.py`
3. Update help text in `main.py`

### Adding New Commands

1. Create `cmd_<command>` method in `ConsoleApp`
2. Add to command dispatch dictionary in `process_command`
3. Update help text in `print_help`

## Testing Strategy

### Unit Tests

- Each module has corresponding test file
- Tests cover individual functions and classes
- Mocking used for external dependencies

### Test Coverage Targets

| Module | Coverage Target |
|--------|----------------|
| character.py | 90%+ |
| story_node.py | 90%+ |
| utils.py | 85%+ |
| conspiracy_generator.py | 80%+ |
| main.py | 75%+ |

### Running Tests

```bash
# Run all tests
pytest tests/ -v

# Run with coverage
pytest tests/ --cov=src --cov-report=html

# Run specific test file
pytest tests/test_character.py -v
```

## Performance Considerations

### Memory Management

- `HistoryTracker` limits entries to prevent unbounded growth
- Character and node data structures are lightweight dataclasses

### Serialization

- JSON format for human readability and debugging
- Efficient for small to medium conspiracies
- Consider binary format for very large narratives

## Security Considerations

### API Key Management

- API keys stored in `.env` file (not committed)
- `.env.example` provided as template
- No secrets in source code

### Input Validation

- User input sanitized before processing
- File paths validated before save/load operations

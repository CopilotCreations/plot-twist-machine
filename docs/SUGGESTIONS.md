# Conspiracy Generator - Future Improvements and Suggestions

This document outlines potential improvements and enhancements for the Conspiracy Generator project.

## Table of Contents

1. [LLM Integration](#llm-integration)
2. [Enhanced Narrative Features](#enhanced-narrative-features)
3. [User Experience Improvements](#user-experience-improvements)
4. [Technical Enhancements](#technical-enhancements)
5. [Visualization Upgrades](#visualization-upgrades)
6. [Testing and Quality](#testing-and-quality)
7. [Documentation and Community](#documentation-and-community)

---

## LLM Integration

### Priority: High

The current implementation uses a template-based MockLLMProvider. Integrating actual LLM providers would dramatically improve narrative quality.

### 1.1 OpenAI Integration

```python
class OpenAIProvider(LLMProvider):
    """Integration with OpenAI GPT models."""
    
    def __init__(self, api_key: str, model: str = "gpt-4"):
        self.client = OpenAI(api_key=api_key)
        self.model = model
    
    def generate_narrative(self, topic, context, max_tokens=500):
        prompt = self._build_narrative_prompt(topic, context)
        response = self.client.chat.completions.create(
            model=self.model,
            messages=[{"role": "user", "content": prompt}],
            max_tokens=max_tokens
        )
        return response.choices[0].message.content
```

**Benefits:**
- More creative and coherent narratives
- Better handling of complex topics
- Dynamic response to context

**Implementation Notes:**
- Add `openai` to requirements.txt
- Support streaming for long narratives
- Implement rate limiting and error handling
- Cache responses to reduce API costs

### 1.2 Anthropic Claude Integration

```python
class AnthropicProvider(LLMProvider):
    """Integration with Anthropic Claude models."""
    
    def __init__(self, api_key: str, model: str = "claude-3-sonnet"):
        self.client = Anthropic(api_key=api_key)
        self.model = model
```

**Benefits:**
- Excellent at following complex instructions
- Good at maintaining narrative consistency
- Strong safety considerations built-in

### 1.3 Local LLM Support

Support for locally-hosted models (Ollama, llama.cpp):

```python
class OllamaProvider(LLMProvider):
    """Integration with local Ollama models."""
    
    def __init__(self, model: str = "mistral", base_url: str = "http://localhost:11434"):
        self.model = model
        self.base_url = base_url
```

**Benefits:**
- No API costs
- Privacy-preserving
- Works offline

### 1.4 Provider Factory

Implement a factory for easy provider switching:

```python
class LLMProviderFactory:
    @staticmethod
    def create(provider_type: str, **kwargs) -> LLMProvider:
        providers = {
            "mock": MockLLMProvider,
            "openai": OpenAIProvider,
            "anthropic": AnthropicProvider,
            "ollama": OllamaProvider
        }
        return providers[provider_type](**kwargs)
```

---

## Enhanced Narrative Features

### Priority: High

### 2.1 Dynamic Narrative Rewriting

When new elements are added, rewrite existing narrative to incorporate them seamlessly:

```python
def incorporate_twist(self, twist: str) -> str:
    """Rewrite the narrative to foreshadow the twist."""
    for i, part in enumerate(self.narrative_parts):
        # Use LLM to add subtle hints to earlier parts
        self.narrative_parts[i] = self.llm.add_foreshadowing(
            part, twist, position=i/len(self.narrative_parts)
        )
```

### 2.2 Character Relationship Evolution

Track how relationships change over time:

```python
@dataclass
class RelationshipHistory:
    character1_id: str
    character2_id: str
    events: List[RelationshipEvent]
    
    def get_current_status(self) -> str:
        return self.events[-1].relationship_type if self.events else "unknown"
    
    def add_event(self, event_type: str, description: str, timeline_index: int):
        self.events.append(RelationshipEvent(
            event_type=event_type,
            description=description,
            timeline_index=timeline_index
        ))
```

### 2.3 Branching Narratives

Support multiple possible storylines:

```python
class NarrativeBranch:
    """Represents a possible story direction."""
    id: str
    description: str
    probability: float
    consequences: List[str]
    
def suggest_branches(self, count: int = 3) -> List[NarrativeBranch]:
    """Generate possible story directions for user to choose."""
    ...
```

### 2.4 Theme Tracking

Track and reinforce narrative themes:

```python
class ThemeTracker:
    themes = ["paranoia", "trust", "truth", "power", "corruption"]
    
    def analyze_narrative(self, text: str) -> Dict[str, float]:
        """Analyze text for theme presence."""
        ...
    
    def suggest_reinforcement(self, underused_themes: List[str]) -> str:
        """Suggest narrative elements to reinforce weak themes."""
        ...
```

### 2.5 Evidence System

Track evidence that supports or contradicts conspiracy elements:

```python
@dataclass
class Evidence:
    id: str
    description: str
    supports: List[str]  # Node IDs this evidence supports
    contradicts: List[str]  # Node IDs this evidence contradicts
    credibility: float  # 0.0 to 1.0
    is_fabricated: bool
```

---

## User Experience Improvements

### Priority: Medium

### 3.1 Rich Terminal Interface

Use `rich` library for enhanced terminal output:

```python
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.progress import Progress

console = Console()

def display_conspiracy_map(graph, characters):
    table = Table(title="Conspiracy Map")
    table.add_column("Timeline", style="cyan")
    table.add_column("Events", style="green")
    table.add_column("Characters", style="yellow")
    ...
    console.print(table)
```

### 3.2 Interactive Mode

Add an interactive selection mode for choices:

```python
from prompt_toolkit import prompt
from prompt_toolkit.completion import WordCompleter

def interactive_choice(options: List[str]) -> str:
    completer = WordCompleter(options)
    return prompt("Choose: ", completer=completer)
```

### 3.3 Command History and Autocomplete

```python
from prompt_toolkit.history import FileHistory

history = FileHistory('.conspiracy_history')
user_input = prompt('conspiracy> ', history=history)
```

### 3.4 Web Interface

Create a simple web UI using Flask or FastAPI:

```python
from flask import Flask, render_template, jsonify

app = Flask(__name__)

@app.route('/api/conspiracy/new', methods=['POST'])
def new_conspiracy():
    topic = request.json['topic']
    narrative = generator.start_new_conspiracy(topic)
    return jsonify({'narrative': narrative})
```

### 3.5 Export Formats

Support exporting to various formats:

```python
def export_markdown(self, filepath: str) -> bool:
    """Export conspiracy as a formatted Markdown document."""
    ...

def export_html(self, filepath: str) -> bool:
    """Export conspiracy as an interactive HTML page."""
    ...

def export_pdf(self, filepath: str) -> bool:
    """Export conspiracy as a PDF document."""
    ...
```

---

## Technical Enhancements

### Priority: Medium

### 4.1 Async Support

Add async capabilities for non-blocking LLM calls:

```python
import asyncio

class AsyncConspiracyGenerator:
    async def generate_narrative_async(self, topic: str) -> str:
        return await self.llm.generate_narrative_async(topic, {})
    
    async def parallel_expansion(self, directions: List[str]) -> List[str]:
        tasks = [self.expand_timeline_async(d) for d in directions]
        return await asyncio.gather(*tasks)
```

### 4.2 Plugin System

Allow extending functionality through plugins:

```python
class Plugin(ABC):
    @abstractmethod
    def on_narrative_generated(self, narrative: str) -> str: ...
    
    @abstractmethod
    def on_character_created(self, character: Character) -> Character: ...

class PluginManager:
    def __init__(self):
        self.plugins: List[Plugin] = []
    
    def register(self, plugin: Plugin):
        self.plugins.append(plugin)
    
    def apply_hooks(self, hook_name: str, data: Any) -> Any:
        for plugin in self.plugins:
            if hasattr(plugin, hook_name):
                data = getattr(plugin, hook_name)(data)
        return data
```

### 4.3 Database Backend

Use SQLite or PostgreSQL for larger conspiracies:

```python
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

class DatabaseBackend:
    def __init__(self, connection_string: str):
        self.engine = create_engine(connection_string)
        self.Session = sessionmaker(bind=self.engine)
    
    def save_character(self, character: Character):
        session = self.Session()
        db_char = CharacterModel.from_domain(character)
        session.add(db_char)
        session.commit()
```

### 4.4 Configuration System

Implement a proper configuration system:

```python
from pydantic import BaseSettings

class Settings(BaseSettings):
    llm_provider: str = "mock"
    openai_api_key: Optional[str] = None
    anthropic_api_key: Optional[str] = None
    max_history: int = 100
    save_directory: str = "saves"
    
    class Config:
        env_file = ".env"
```

### 4.5 Logging System

Add structured logging:

```python
import logging
from logging.handlers import RotatingFileHandler

def setup_logging(level: str = "INFO"):
    logger = logging.getLogger("conspiracy_generator")
    handler = RotatingFileHandler(
        "conspiracy.log", maxBytes=1000000, backupCount=3
    )
    formatter = logging.Formatter(
        '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    )
    handler.setFormatter(formatter)
    logger.addHandler(handler)
    logger.setLevel(getattr(logging, level))
```

---

## Visualization Upgrades

### Priority: Low

### 5.1 Graphviz Integration

Generate actual graph visualizations:

```python
from graphviz import Digraph

def generate_graph_image(graph: ConspiracyGraph, output: str):
    dot = Digraph(comment=graph.title)
    
    for timeline in graph.timelines.values():
        for node in timeline.nodes:
            dot.node(node.id, node.title)
            for conn_id, conn_type in node.connections.items():
                dot.edge(node.id, conn_id, label=conn_type.value)
    
    dot.render(output, format='png')
```

### 5.2 Timeline Visualization

Generate timeline images:

```python
import matplotlib.pyplot as plt
import matplotlib.dates as mdates

def visualize_timeline_matplotlib(timeline: Timeline, output: str):
    fig, ax = plt.subplots(figsize=(12, 6))
    
    for i, node in enumerate(timeline.nodes):
        color = 'red' if node.is_twist else 'blue'
        ax.scatter(i, 0, s=100, c=color)
        ax.annotate(node.title, (i, 0.1), rotation=45)
    
    plt.savefig(output)
```

### 5.3 Interactive HTML Map

Generate an interactive D3.js visualization:

```python
def generate_interactive_html(graph: ConspiracyGraph) -> str:
    template = """
    <html>
    <head>
        <script src="https://d3js.org/d3.v7.min.js"></script>
    </head>
    <body>
        <div id="graph"></div>
        <script>
            const data = {data_json};
            // D3 visualization code...
        </script>
    </body>
    </html>
    """
    return template.format(data_json=json.dumps(graph.to_dict()))
```

---

## Testing and Quality

### Priority: High

### 6.1 Integration Tests

Add integration tests for full workflows:

```python
def test_full_conspiracy_workflow():
    """Test creating a complete conspiracy from start to finish."""
    generator = ConspiracyGenerator()
    
    # Start conspiracy
    narrative = generator.start_new_conspiracy("test topic")
    assert len(narrative) > 0
    
    # Add elements
    generator.expand_timeline("past")
    generator.introduce_character()
    generator.add_twist()
    
    # Verify state
    assert generator.characters.count() >= 2
    assert generator.graph.get_main_timeline().count() >= 3
    
    # Save and reload
    generator.save("test_save.json")
    new_generator = ConspiracyGenerator()
    new_generator.load("test_save.json")
    
    assert new_generator.graph.title == generator.graph.title
```

### 6.2 Property-Based Testing

Use Hypothesis for property-based tests:

```python
from hypothesis import given, strategies as st

@given(st.text(min_size=1, max_size=100))
def test_character_name_roundtrip(name):
    char = Character(name=name, role="test")
    data = char.to_dict()
    restored = Character.from_dict(data)
    assert restored.name == name
```

### 6.3 Performance Benchmarks

Add performance tests:

```python
import pytest

@pytest.mark.benchmark
def test_large_conspiracy_performance(benchmark):
    def create_large_conspiracy():
        generator = ConspiracyGenerator()
        generator.start_new_conspiracy("test")
        for _ in range(100):
            generator.add_event(EventType.REVELATION)
            generator.introduce_character()
    
    benchmark(create_large_conspiracy)
```

### 6.4 Mutation Testing

Use mutmut for mutation testing:

```bash
mutmut run --paths-to-mutate=src/
mutmut results
```

---

## Documentation and Community

### Priority: Medium

### 7.1 API Documentation

Generate API docs with Sphinx:

```python
# docs/conf.py
extensions = [
    'sphinx.ext.autodoc',
    'sphinx.ext.napoleon',
    'sphinx.ext.viewcode'
]

# Build with:
# cd docs && make html
```

### 7.2 Tutorial Series

Create step-by-step tutorials:

1. **Getting Started**: Basic usage
2. **Character Development**: Creating compelling characters
3. **Timeline Mastery**: Working with complex timelines
4. **Custom LLM Integration**: Adding your own LLM provider
5. **Plugin Development**: Extending the system

### 7.3 Example Gallery

Create example conspiracies:

```
examples/
├── moon_landing.json
├── corporate_espionage.json
├── historical_mystery.json
└── README.md
```

### 7.4 Contributing Guide

Create CONTRIBUTING.md with:
- Code style guidelines
- Pull request process
- Issue templates
- Development setup

### 7.5 Changelog

Maintain a CHANGELOG.md following Keep a Changelog format.

---

## Implementation Priority Matrix

| Feature | Impact | Effort | Priority |
|---------|--------|--------|----------|
| OpenAI Integration | High | Medium | 1 |
| Rich Terminal UI | Medium | Low | 2 |
| Dynamic Rewriting | High | High | 3 |
| Branching Narratives | High | High | 4 |
| Plugin System | Medium | Medium | 5 |
| Web Interface | Medium | High | 6 |
| Database Backend | Low | High | 7 |
| Graph Visualization | Low | Medium | 8 |

---

## Contributing

If you'd like to implement any of these suggestions:

1. Open an issue to discuss the feature
2. Fork the repository
3. Create a feature branch
4. Submit a pull request

See the contributing guide for detailed instructions.

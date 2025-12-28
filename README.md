# Conspiracy Generator

[![CI/CD Pipeline](https://github.com/username/plot-twist-machine/actions/workflows/ci.yml/badge.svg)](https://github.com/username/plot-twist-machine/actions/workflows/ci.yml)
[![Python 3.9+](https://img.shields.io/badge/python-3.9+-blue.svg)](https://www.python.org/downloads/)
[![Coverage](https://img.shields.io/badge/coverage-91%25-brightgreen.svg)](https://codecov.io)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

A dynamic, console-based conspiracy narrative generator that creates elaborate, twist-filled stories with multiple timelines, characters, and plot threads.

## ✨ Features

- **Dynamic Narrative Generation**: Generate elaborate conspiracy theories based on any topic
- **Character Management**: Create and track characters with traits, motivations, allegiances, and relationships
- **Timeline System**: Build complex timelines with interconnected events
- **Plot Twists**: Add shocking revelations that change the narrative
- **ASCII Visualization**: View your conspiracy as ASCII art maps
- **Save/Load**: Persist your conspiracies and continue later
- **Extensible LLM Integration**: Designed to support multiple LLM providers

## 🚀 Quick Start

### Installation

```bash
# Clone the repository
git clone <repository-url>
cd plot-twist-machine

# Create and activate virtual environment (recommended)
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### Running the Application

```bash
python run.py
```

### Basic Usage

```
conspiracy> new moon landing
[Generates initial narrative about moon landing conspiracy]

conspiracy> twist
[Adds a shocking plot twist]

conspiracy> character Agent Smith
[Introduces a new character]

conspiracy> map
[Displays ASCII conspiracy map]

conspiracy> save my_conspiracy
[Saves to saves/my_conspiracy.json]
```

## 📁 Project Structure

```
plot-twist-machine/
├── run.py                # Application entry point
├── requirements.txt      # Python dependencies
├── .env.example          # Example environment configuration
├── .gitignore            # Git ignore patterns
│
├── .github/workflows/    # CI/CD pipeline
│   └── ci.yml
│
├── src/                  # Source code
│   ├── __init__.py
│   ├── main.py           # Console interface
│   ├── conspiracy_generator.py  # Core generator logic
│   ├── character.py      # Character management
│   ├── story_node.py     # Story nodes and timelines
│   └── utils.py          # Utilities and helpers
│
├── tests/                # Test suite
│   ├── __init__.py
│   ├── test_character.py
│   ├── test_story_node.py
│   ├── test_utils.py
│   ├── test_conspiracy_generator.py
│   └── test_main.py
│
└── docs/                 # Documentation
    ├── ARCHITECTURE.md   # System architecture
    ├── USAGE.md          # User guide
    └── SUGGESTIONS.md    # Future improvements
```

## 📖 Commands Reference

| Command | Description |
|---------|-------------|
| `new <topic>` | Start a new conspiracy |
| `expand` | Expand the timeline |
| `twist` | Add a plot twist |
| `character [name]` | Introduce a character |
| `event <type>` | Add an event |
| `summary` | View conspiracy summary |
| `narrative` | View full narrative |
| `map` | View ASCII map |
| `characters` | List characters |
| `timeline` | View timeline |
| `save <file>` | Save conspiracy |
| `load <file>` | Load conspiracy |
| `help` | Show help |
| `quit` | Exit |

## 🧪 Testing

```bash
# Run all tests
pytest tests/ -v

# Run with coverage
pytest tests/ --cov=src --cov-report=html

# Run specific test file
pytest tests/test_character.py -v
```

Current test coverage: **91%**

## 📚 Documentation

- **[Architecture](docs/ARCHITECTURE.md)**: System design and component overview
- **[User Guide](docs/USAGE.md)**: Detailed usage instructions
- **[Suggestions](docs/SUGGESTIONS.md)**: Future improvements and roadmap

## 🔧 Configuration

Copy `.env.example` to `.env` and configure as needed:

```bash
cp .env.example .env
```

Available settings:
- `OPENAI_API_KEY`: For OpenAI LLM integration (optional)
- `ANTHROPIC_API_KEY`: For Anthropic Claude integration (optional)
- `DEBUG`: Enable debug mode
- `LOG_LEVEL`: Logging verbosity

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- Built with Python 3.9+
- Uses template-based narrative generation (no external API required)
- Designed for extensibility with real LLM providers

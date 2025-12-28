# Conspiracy Generator - User Guide

## Table of Contents

1. [Getting Started](#getting-started)
2. [Basic Usage](#basic-usage)
3. [Commands Reference](#commands-reference)
4. [Working with Conspiracies](#working-with-conspiracies)
5. [Characters](#characters)
6. [Events and Timelines](#events-and-timelines)
7. [Saving and Loading](#saving-and-loading)
8. [ASCII Visualizations](#ascii-visualizations)
9. [Tips and Tricks](#tips-and-tricks)
10. [Troubleshooting](#troubleshooting)

## Getting Started

### Installation

1. **Clone the repository:**
   ```bash
   git clone <repository-url>
   cd plot-twist-machine
   ```

2. **Create a virtual environment (recommended):**
   ```bash
   python -m venv venv
   
   # On Windows
   venv\Scripts\activate
   
   # On macOS/Linux
   source venv/bin/activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the application:**
   ```bash
   python run.py
   ```

### System Requirements

- Python 3.9 or higher
- Terminal with ANSI color support (for best experience)
- No external API keys required (uses built-in mock LLM provider)

## Basic Usage

When you launch the application, you'll see a stylized header and a command prompt:

```
╔══════════════════════════════════════════════════════════════════════════════╗
║                                                                              ║
║   ██████╗ ██████╗ ███╗   ██╗███████╗██████╗ ██╗██████╗  █████╗  ██████╗██╗   ║
║  ██╔════╝██╔═══██╗████╗  ██║██╔════╝██╔══██╗██║██╔══██╗██╔══██╗██╔════╝╚██╗  ║
║  ...                                                                         ║
╚══════════════════════════════════════════════════════════════════════════════╝

ℹ Welcome to the Conspiracy Generator!
ℹ Type 'help' for available commands or 'new <topic>' to begin.

conspiracy>
```

### Your First Conspiracy

1. **Start a new conspiracy:**
   ```
   conspiracy> new moon landing
   ```
   This generates an initial narrative about the moon landing conspiracy.

2. **Add a plot twist:**
   ```
   conspiracy> twist
   ```
   This adds a shocking revelation that changes the narrative.

3. **Introduce a new character:**
   ```
   conspiracy> character Agent Smith
   ```
   Or let the system generate a random character:
   ```
   conspiracy> character
   ```

4. **Expand the timeline:**
   ```
   conspiracy> expand
   ```
   This reveals events from the past that connect to the conspiracy.

5. **View your conspiracy map:**
   ```
   conspiracy> map
   ```
   This shows an ASCII visualization of your conspiracy.

## Commands Reference

### Core Commands

| Command | Description | Example |
|---------|-------------|---------|
| `new <topic>` | Start a new conspiracy about the given topic | `new area 51` |
| `expand [past/future]` | Expand the timeline with new events | `expand past` |
| `twist` | Add a major plot twist | `twist` |
| `character [name]` | Introduce a new character | `character Dr. Black` |
| `event <type>` | Add a specific type of event | `event betrayal` |

### View Commands

| Command | Description |
|---------|-------------|
| `summary` | View current conspiracy summary |
| `narrative` | View the full narrative text |
| `map` | View ASCII conspiracy map |
| `characters` | List all characters |
| `timeline` | View the timeline of events |

### File Commands

| Command | Description | Example |
|---------|-------------|---------|
| `save <filename>` | Save the current conspiracy | `save my_conspiracy` |
| `load <filename>` | Load a saved conspiracy | `load my_conspiracy` |
| `list` | List all saved conspiracies | `list` |

### Utility Commands

| Command | Description |
|---------|-------------|
| `help` | Show available commands |
| `clear` | Clear the screen |
| `quit` or `exit` | Exit the program |

### Event Types

When using the `event` command, you can specify these types:

| Event Type | Description |
|------------|-------------|
| `revelation` | A hidden truth comes to light |
| `betrayal` | Someone reveals their true allegiance |
| `meeting` | A secret meeting takes place |
| `assassination` | Someone is eliminated |
| `cover_up` | Evidence is destroyed |
| `discovery` | Something important is found |
| `escape` | Someone escapes captivity |
| `recruitment` | A new ally is brought in |
| `sabotage` | An operation is compromised |
| `twist` | A major plot twist (same as `twist` command) |

## Working with Conspiracies

### Creating Engaging Narratives

1. **Start with a compelling topic:**
   - Historical events: "JFK", "Roswell", "moon landing"
   - Current events: "social media", "cryptocurrency"
   - Fictional: "the coffee machine at work", "my neighbor"

2. **Build layers with expansion:**
   ```
   conspiracy> expand past    # Reveal historical connections
   conspiracy> expand future  # Show future implications
   ```

3. **Add complexity with twists:**
   Multiple twists create interconnected revelations:
   ```
   conspiracy> twist
   conspiracy> twist
   conspiracy> twist
   ```

4. **Introduce characters strategically:**
   Characters can be named for specific roles:
   ```
   conspiracy> character The Puppetmaster
   conspiracy> character Agent Whisper
   ```

### Narrative Flow

The narrative builds cumulatively. Each action adds to the story:

```
[Initial narrative about topic]
    │
    ▼ expand past
[Events from 20 years ago connected to topic]
    │
    ▼ twist
[Shocking revelation that changes everything]
    │
    ▼ character
[New character introduced with their backstory]
    │
    ▼ event betrayal
[A trusted ally reveals true colors]
```

## Characters

### Character Properties

Each character has:
- **Name**: Their identity
- **Role**: Their function (spy, informant, mastermind, etc.)
- **Traits**: Personality characteristics (cunning, paranoid, etc.)
- **Allegiance**: Who they serve (government, shadow organization, etc.)
- **Motivation**: What drives them (power, truth, revenge, etc.)
- **Secrets**: Hidden information they possess
- **Relationships**: Connections to other characters

### Viewing Characters

```
conspiracy> characters

==================================================
  CHARACTER DOSSIERS
==================================================

  ● Agent Marcus Blackwood
  │ Role: investigator
  │ Allegiance: INDEPEND
  │ Motivation: truth
  │ Traits: cunning, paranoid, brilliant
  └──────────────────────────────

  ● Helena Thornton
  │ Role: informant
  │ Allegiance: SHADOW_O
  │ Motivation: survival
  │ Traits: secretive, calculating
  └──────────────────────────────
```

### Character Allegiances

| Allegiance | Description |
|------------|-------------|
| Government | Works for official agencies |
| Shadow Organization | Serves hidden powers |
| Independent | Operates alone |
| Rebel | Fights against the system |
| Unknown | Allegiance unclear |
| Double Agent | Serves multiple masters |

## Events and Timelines

### Understanding the Timeline

Events are ordered chronologically within timelines:

```
  TIMELINE: Main Timeline
==================================================
  ● [DIS] The Area 51 Discovery
  │    └─ abandoned warehouse
  │
  ↓
  ● [REV] Timeline Expansion: 20 Years Ago
  │    └─ underground bunker
  │
  ↓
  ★ [TWI] Major Plot Twist
  │    └─ secret laboratory
```

Markers:
- `●` - Regular event
- `○` - Hidden event (not yet revealed)
- `★` - Plot twist

Event type abbreviations:
- `DIS` - Discovery
- `REV` - Revelation
- `BET` - Betrayal
- `ASS` - Assassination
- `TWI` - Twist
- etc.

## Saving and Loading

### Saving Your Work

```
conspiracy> save my_conspiracy
✓ Conspiracy saved to saves/my_conspiracy.json
```

Files are saved in the `saves/` directory with `.json` extension.

### Loading a Saved Conspiracy

```
conspiracy> list
Saved conspiracies:
  - my_conspiracy.json
  - moon_landing_v2.json

conspiracy> load my_conspiracy
✓ Conspiracy loaded from saves/my_conspiracy.json
```

### File Format

Save files are human-readable JSON:
```json
{
  "version": "1.0",
  "saved_at": "2024-01-15T14:30:00",
  "conspiracy": { ... },
  "characters": [ ... ]
}
```

## ASCII Visualizations

### Conspiracy Map

The `map` command shows a comprehensive view:

```
╔══════════════════════════════════════════════════════════════╗
║                    CONSPIRACY MAP                            ║
║                    The Moon Landing Conspiracy               ║
╚══════════════════════════════════════════════════════════════╝
┌─ STATISTICS ───────────────────┐
│ Timelines: 1                   │
│ Events: 4                      │
│ Characters: 3                  │
│ Plot Twists: 1                 │
└────────────────────────────────┘

==================================================
  TIMELINE: Main Timeline
==================================================
  ● [DIS] The moon landing Discovery
  ...

==================================================
  CHARACTER DOSSIERS
==================================================
  ● Agent Victor Blackwood
  ...
```

### Timeline View

```
conspiracy> timeline

==================================================
  TIMELINE: Main Timeline
==================================================
  ● [REV] The Area 51 Discovery
  │    └─ secret laboratory
  │
  ↓
  ● [DIS] Timeline Expansion: 50 Years Ago
  │    └─ remote island
  │
  ↓
  ★ [TWI] Major Plot Twist
  │    └─ embassy
```

## Tips and Tricks

### Building Complex Narratives

1. **Alternate between expansion and twists:**
   ```
   expand → twist → expand → twist
   ```
   This creates a layered narrative with revelations.

2. **Introduce characters before events involving them:**
   Characters add depth when they participate in events.

3. **Use specific event types for drama:**
   - Start with `discovery` or `revelation`
   - Build tension with `meeting` or `recruitment`
   - Add conflict with `betrayal` or `assassination`
   - Resolve with `escape` or `cover_up`

### Keyboard Shortcuts

- **Ctrl+C**: Cancel current input (use `quit` to exit properly)
- **Up Arrow**: Previous command (if supported by terminal)

### Best Practices

1. **Save frequently:**
   Use `save` after significant additions to preserve your work.

2. **Use descriptive filenames:**
   ```
   save moon_landing_v3_with_twist
   ```

3. **Check your summary:**
   Use `summary` regularly to track your conspiracy's state.

## Troubleshooting

### Common Issues

**Q: Colors don't display correctly**
A: Your terminal may not support ANSI colors. Try using a modern terminal emulator (Windows Terminal, iTerm2, etc.).

**Q: "No active conspiracy" error**
A: You need to start a conspiracy first with `new <topic>` before using other commands.

**Q: Save failed**
A: Ensure the `saves/` directory exists and you have write permissions.

**Q: Characters have no relationships**
A: Relationships are created automatically during narrative generation. Generate more content to see relationships develop.

### Getting Help

- Use the `help` command for a quick reference
- Check the `docs/ARCHITECTURE.md` for technical details
- Review example usage in tests

### Error Messages

| Error | Solution |
|-------|----------|
| "No active conspiracy" | Run `new <topic>` first |
| "Unknown command" | Check spelling, use `help` |
| "Unknown event type" | Use valid event types (see table above) |
| "Please provide a topic" | Include topic after `new` |

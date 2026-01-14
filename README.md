# Email Automation Agent

A Python-based CLI tool for managing emails using ANTLR4-parsed rules and natural language queries.

## IMAP config setup

### Part 1: Enable IMAP in Gmail

Before generating the password, you must ensure Gmail is allowed to communicate via IMAP.
    
    Open Gmail in your web browser.

    Click the Settings icon (gear) in the top right corner > See all settings.
    
    Click the Forwarding and POP/IMAP tab.
    
    Scroll down to the IMAP access section.
    
    Select Enable IMAP.
    
    Scroll to the bottom and click Save Changes.

### Part 2: Generate the 16-Character App Password

Since your main Google password often requires 2-Step Verification, most email apps require a specific "App Password" to log in.

    Go to your Google Account Security page.

    Under the "How you sign in to Google" section, ensure 2-Step Verification is turned On.
        Note: You cannot generate an App Password if 2-Step Verification is off.

    In the search bar at the top of the page, type "App passwords" and select it from the results.

    Enter your account name (e.g., "Mail" or "Outlook") and click Create.

    Google will display a 16-character code in a yellow bar.
        It will look like: xxxx xxxx xxxx xxxx
        Note: Spaces are not required when entering this into your app.

## 🏗️ Architecture

```
┌─────────────────────────────────────────────────┐
│  User Input Layer                               │
├─────────────────────────────────────────────────┤
│  • Query: "show unread from boss"               │
│  • Rule: "if sender ... then ..."               │
└────────────────┬────────────────────────────────┘
                 │
        ┌────────▼────────┬────────────────┐
        │                 │                │
    AgentQuery.g4    EmailRules.g4         │
    (Natural Lang)   (Formal DSL)          │
        │                 │                │
        │    ┌────────────▼────────────┐   │
        │    │  ANTLR Parser Engine    │   │
        │    │  (Lexer + Parser)       │   │
        │    └────────────┬────────────┘   │
        │                 │                │
        └────────────┬────┼────────────────┘
                     │    │
        ┌────────────▼────▼───────────┐
        │  Domain Models              │
        │  • Email                    │
        │  • Condition                │
        │  • Action                   │
        │  • Rule                     │
        └────────────┬────────────────┘
                     │
        ┌────────────▼────────────┐
        │  Rule Engine            │
        │  (Evaluation Logic)     │
        └────────────┬────────────┘
                     │
        ┌────────────▼───────────┐
        │  Output                │
        │  • Rich Formatted      │
        │  • Email Tables        │
        │  • Results             │
        └────────────────────────┘
```

### Tree

```
email-agent/
├── src/
│   ├── models.py          ← Email + Rules + Conditions + Actions
│   ├── engine.py          ← Rule execution engine
│   ├── connector.py        ← Mock & Real IMAP
│   ├── parser.py          ← ANTLR parsers (DSL → Objects)
│   └── app.py             ← CLI (Typer)
└── examples/
    └── demo.dsl  ← 25 production-ready rules
```

### Components
- **Grammar** (ANTLR): Lexer → Parser → AST
- **Models** (Python): Condition, Action, Rule, Email dataclasses
- **Parser** (Visitor): ANTLR AST → Python objects
- **Engine**: Rule evaluation and application
- **Connector**: Mock email backend
- **CLI**: Typer-based interactive agent

### Automata Theory
- **Lexer**: DFA (Deterministic Finite Automaton) for tokenization
- **Parser**: PDA (Pushdown Automaton) for CFG parsing
- **Grammar**: LL(*) - Left-to-right, Leftmost derivation, unlimited lookahead

## Installation

```bash
# Create virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Generate ANTLR parsers
chmod +x scripts/generate_parsers.sh
./scripts/generate_parsers.sh
```

## Usage

### Validate Rules
```bash
python -m src.app validate examples/rules.dsl
```

### Interactive Mode
```bash
python -m src.app query
```

Then type commands:
```
show emails
show emails from boss@company.com
show emails about urgent
list rules
help
exit
```

## Project Structure

```
email-bot/
├── grammar/
│   ├── EmailRules.g4         # DSL grammar
│   └── AgentQuery.g4         # Query grammar
├── src/
│   ├── app.py                # CLI entry point
│   ├── models.py             # Dataclasses
│   ├── parser.py             # Visitors
│   ├── engine.py             # Rule engine
│   ├── connector.py          # Mock emails
│   ├── analysis.py           # Automata analysis
│   └── antlr_gen/            # Generated files
├── tests/
│   ├── test_parser.py        # Grammar tests
│   └── test_engine.py        # Engine tests
├── examples/
│   └── rules.dsl             # Sample rules
└── scripts/
    └── generate_parsers.sh   # Generation script
```

## Testing

```bash
# Run all tests
pytest tests/ -v

# Run specific test file
pytest tests/test_parser.py -v

# Run with coverage
pytest tests/ --cov=src
```

## Key Features

- ✅ ANTLR4 grammar parsing
- ✅ Correct operator precedence (NOT > AND > OR)
- ✅ Complex boolean conditions
- ✅ Multiple actions per rule
- ✅ Mock email backend
- ✅ Interactive CLI
- ✅ Comprehensive tests
- ✅ Automata theory analysis

## Files

- `grammar/EmailRules.g4` - DSL for defining rules
- `grammar/AgentQuery.g4` - Natural language queries
- `src/models.py` - Email, Condition, Action, Rule dataclasses
- `src/parser.py` - ANTLR visitor implementations
- `src/engine.py` - RuleEngine class
- `src/connector.py` - MockConnector with sample emails
- `src/app.py` - Typer CLI
- `tests/test_parser.py` - Grammar and parser tests
- `tests/test_engine.py` - Engine and condition tests

## Testing Results

All tests should pass:
```
test_parser.py::TestParserSimple::test_simple_sender_rule PASSED
test_parser.py::TestParserPrecedence::test_precedence_not_and PASSED
test_engine.py::TestConditionEvaluation::test_and_condition PASSED
[... 10+ more tests ...]
```

## Next Steps

1. Load rules from file
2. Apply to entire mailbox
3. Real IMAP integration
4. Machine learning for intent detection

---
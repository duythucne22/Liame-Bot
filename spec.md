# Email Automation Agent - Technical Specification & Defense Document

## Project Overview

### Q1: What is your topic?

**Answer:**  
My project is an **Email Automation Agent** — a CLI tool that uses formal language theory (specifically ANTLR4 grammars and automata) to parse two types of input:

1. **Formal DSL Rules** (EmailRules.g4): Declarative automation rules like:
   ```
   if sender contains "invoice" then move to "Finance"; tag "urgent";
   ```

2. **Natural Language Queries** (AgentQuery.g4): User-friendly commands like:
   ```
   show unread emails from boss about urgent
   ```

The system parses these inputs using lexical analysis (DFA) and syntactic parsing (PDA/LL(*)), converts them to domain objects, evaluates conditions against email data, and executes actions (star, move, delete, archive, tag) via IMAP or mock connectors.

**Key Innovation:** Bridging formal language theory with practical email automation through domain-specific languages.

---

### Q2: What are real-world applications and use cases?

**Answer:**  

**Professional Use Cases:**
1. **Auto-organize Invoices:** Move all emails from `accounting@vendor.com` to "Finance" folder and tag as "invoice"
2. **Priority Management:** Star emails from your manager containing "urgent" or "deadline"
3. **Newsletter Cleanup:** Archive emails from newsletters automatically after 7 days
4. **Security Alerts:** Move security notifications with attachments to "Security" folder
5. **Client Communication:** Tag emails from specific domains with project names

**Academic Context:**
- Demonstrates **lexical analysis** (tokenization via DFA)
- Shows **syntax analysis** (parsing via PDA/LL(*) parser)
- Implements **operator precedence** in grammar (NOT > AND > OR)
- Applies **formal language theory** to solve real problems
- Exhibits **semantic analysis** (rule validation, type checking)

**Industry Relevance:**
- Gmail filters are limited (no complex boolean logic, no multi-action rules)
- Microsoft Outlook rules require GUI interaction
- This DSL provides programmatic, version-controlled, testable automation

---

### Q3: What straightforward techniques are used?

**Answer:**

| Technique | Purpose | Automata Type |
|-----------|---------|---------------|
| **Lexical Analysis** | Tokenize input into keywords, strings, numbers | DFA (Deterministic Finite Automaton) |
| **Syntax Parsing** | Build parse tree from token stream | PDA (Pushdown Automaton) via LL(*) |
| **Visitor Pattern** | Convert parse tree to domain objects | N/A (Design Pattern) |
| **Boolean Evaluation** | Evaluate condition predicates on email objects | State Machine |
| **Rule Engine** | Apply rules with priority and execute actions | Sequential Automaton |
| **IMAP Protocol** | Connect to real email servers | Network Protocol |

**Key Techniques in Detail:**

1. **ANTLR4 Grammar Definition**
   - Context-free grammar (CFG) specification
   - Labeled alternatives for AST construction
   - Left-recursive elimination for LL(*) compatibility

2. **Operator Precedence Encoding**
   - Grammar structure defines precedence (NOT > AND > OR)
   - Parentheses for grouping via recursive rules
   - No post-parse precedence climbing needed

3. **Semantic Validation**
   - Check folder names exist
   - Validate regex syntax
   - Ensure action targets are valid

4. **Connector Abstraction**
   - Mock connector for testing (in-memory)
   - Real IMAP connector for production
   - Interface ensures testability and modularity

---

### Q4: Your solution (briefly introduce)

**Answer:**

The solution consists of **two grammars + rule engine + connector layer**:

```
┌─────────────────────────────────────────────────────────┐
│  INPUT LAYER                                            │
│  • Formal DSL: if sender contains "X" then tag "Y"      │
│  • Natural Query: show emails from boss about urgent    │
└───────────────┬─────────────────────────────────────────┘
                │
        ┌───────▼────────┐
        │  ANTLR Lexer   │  (DFA - Tokenization)
        │  EmailRules    │  Keywords, STRING, REGEX, NUMBER
        │  AgentQuery    │
        └───────┬────────┘
                │
        ┌───────▼────────┐
        │  ANTLR Parser  │  (PDA - LL(*) Parsing)
        │  Parse Tree    │  Respects precedence & grammar rules
        └───────┬────────┘
                │
        ┌───────▼────────┐
        │  Visitor       │  Converts parse tree → Python objects
        │  Pattern       │  Rule, Condition, Action dataclasses
        └───────┬────────┘
                │
        ┌───────▼────────┐
        │  Validation    │  Semantic checks (regex, folders, etc.)
        └───────┬────────┘
                │
        ┌───────▼────────┐
        │  Rule Engine   │  Evaluates conditions on Email objects
        │                │  Applies actions in priority order
        └───────┬────────┘
                │
        ┌───────▼────────┐
        │  Connector     │  Mock (testing) or Real IMAP (production)
        │                │  Executes: star, move, delete, archive, tag
        └────────────────┘
```

**Core Components:**
1. **Grammar Files:** [`EmailRules.g4`](grammar/EmailRules.g4), [`AgentQuery.g4`](grammar/AgentQuery.g4)
2. **Models:** [`models.py`](src/models.py) - Email, Condition, Action, Rule dataclasses
3. **Parser:** [`parser.py`](src/parser.py) - ANTLR visitor implementations
4. **Engine:** [`engine.py`](src/engine.py) - Rule evaluation and execution
5. **Connector:** [`connector.py`](src/connector.py) - Email backend abstraction
6. **CLI:** [`app.py`](src/app.py) - Typer-based interactive interface

---

## Grammar Interaction and DSL Rule Execution

### Understanding the Grammar Files

#### **EmailRules.g4 - The Formal DSL Grammar**

This grammar defines the syntax for declarative email automation rules. It consists of two main parts: lexer rules (token definitions) and parser rules (syntactic structure).

**Key Parser Rules:**

1. **program**: The top-level rule that matches one or more `rule` or `workflow` definitions followed by EOF (end of file). This is the entry point when parsing a complete .dsl file.

2. **rule**: Defines the structure of an if-then rule:
   ```antlr
   rule: IF condition THEN action (AND action)* priority? SEMI;
   ```
   - Starts with the IF keyword
   - Followed by a boolean condition
   - THEN keyword separates condition from actions
   - One or more actions (first action required, additional actions joined with AND)
   - Optional priority clause
   - Must end with semicolon (SEMI)

3. **condition**: Implements boolean logic with proper precedence through structured recursion:
   ```antlr
   condition
       : NOT condition                    # NotCondition (highest precedence)
       : LPAREN condition RPAREN          # ParenCondition (grouping)
       | condition AND condition          # AndCondition (medium precedence)
       | condition OR condition           # OrCondition (lowest precedence)
       | simple_condition                 # SimpleConditionRule (base case)
       ;
   ```
   The order of alternatives in the grammar encodes operator precedence: NOT binds tightest, then AND, then OR. Parentheses allow explicit grouping to override default precedence.

4. **simple_condition**: Defines the primitive boolean tests:
   - **SenderMatch**: `sender operator string` - Tests email sender field
   - **SubjectMatch**: `subject operator string` - Tests email subject field
   - **BodyMatch**: `body operator string` - Tests email body content
   - **HasAttachment**: `has attachment` - Tests for attachment presence
   - **ReceivedTime**: `received within number timeUnit` - Tests email age
   - **SenderInList**: `sender in [list]` - Tests if sender is in a predefined list

5. **action**: Defines operations to perform on matching emails:
   - **TagAction**: `tag string` - Adds a label/tag to the email
   - **MoveAction**: `move to string` - Moves email to specified folder
   - **DeleteAction**: `delete` - Deletes the email
   - **ArchiveAction**: `archive` - Archives the email
   - **StarAction**: `star` - Stars/flags the email
   - **LogAction**: `log string` - Logs a message (for debugging/audit)

6. **operator**: Defines string comparison operations:
   - `contains` - Substring match
   - `is` (equals) - Exact match
   - `starts with` - Prefix match
   - `ends with` - Suffix match
   - `not contains` - Negative substring match

**Key Lexer Rules (Tokens):**

The lexer defines how to recognize individual tokens from the character stream:

- **Keywords**: IF, THEN, AND, OR, NOT, SENDER, SUBJECT, etc. - recognized as exact string matches
- **STRING**: Quoted strings like `"invoice@company.com"` - matches pattern `" (~["\r\n])* "`
- **REGEX**: Regular expressions like `/\d{3}-\d{3}/` - matches pattern `/ (~[/\r\n])+ /`
- **NUMBER**: Integer literals like `30` - matches one or more digits `[0-9]+`
- **IDENTIFIER**: Variable names like `workflow_name` - matches `[a-zA-Z_][a-zA-Z0-9_]*`
- **Time Units**: DAYS, HOURS, WEEKS, MONTHS - for time-based conditions
- **Symbols**: LPAREN `(`, RPAREN `)`, SEMI `;`, COMMA `,`, etc.

**Whitespace and Comments:**
- `WS : [ \t\r\n]+ -> skip;` - Whitespace is ignored
- `COMMENT : '//' ~[\r\n]* -> skip;` - Single-line comments starting with // are ignored

#### **AgentQuery.g4 - The Natural Language Query Grammar**

This grammar handles user-friendly queries for email retrieval. It's designed to be more flexible than EmailRules.g4, accepting natural language-style input.

**Key Features:**
- Uses WORD tokens instead of strict STRING tokens, allowing unquoted inputs
- Supports patterns like: "show emails from boss", "show unread emails about urgent"
- Less strict syntax requirements compared to formal DSL rules
- Focuses on query operations (show, list, filter) rather than automation rules

### DSL Rule File Structure and Execution

#### **How DSL Rule Files Work**

**File Format Example** (demo.dsl):

```
// Security Rules Section
if sender contains "security@company.com" then tag "security" and star;

// Priority Management
if subject contains "urgent" or subject contains "critical" then tag "urgent" and star;

// Complex Conditional Logic
if (sender contains "company.com" or sender contains "@hcmiu.edu.vn") and has attachment 
then tag "review" and star;

// Cleanup Automation
if sender contains "newsletter" or sender contains "noreply@newsletter" then archive;

// Promotional Content Filtering
if sender contains "promo" or sender contains "marketing" then delete;
```

**Rule File Organization Best Practices:**

1. **Sections with Comments**: Use comment blocks to organize rules by purpose (security, priority, cleanup, etc.)
2. **One Rule Per Line**: Each rule should be on its own line ending with semicolon
3. **Logical Grouping**: Group related rules together
4. **Priority Order**: Place high-priority rules first if using priority system

#### **Complete Rule Execution Flow**

**Step 1: Rule File Loading**
- The system reads the .dsl file from disk as a text string
- File encoding: UTF-8 to support international characters
- Comments and whitespace are preserved in the file but will be filtered by the lexer

**Step 2: Lexical Analysis (Tokenization)**
- The ANTLR lexer processes the file character by character
- Each token type has an associated DFA that recognizes its pattern
- Longest match wins: "contains" matches CONTAINS keyword, not IDENTIFIER
- Token stream example for `if sender contains "boss" then star;`:
  ```
  [IF, SENDER, CONTAINS, STRING("boss"), THEN, STAR, SEMI]
  ```

**Step 3: Syntactic Analysis (Parsing)**
- The ANTLR parser consumes the token stream
- Builds a Concrete Syntax Tree (CST) following the grammar rules
- Uses LL(*) algorithm with unlimited lookahead to resolve ambiguities
- For each rule in the file, creates a parse tree with nodes for:
  * Rule node (root)
  * Condition subtree (may be deeply nested for complex boolean expressions)
  * Action subtree (list of actions to execute)

**Step 4: Semantic Analysis (Visitor Pattern)**
- A visitor walks the CST and converts it to domain objects
- For each labeled alternative in the grammar, a visitor method executes:
  * `visitRule()` creates Rule objects
  * `visitSenderMatch()` creates SenderCondition objects
  * `visitAndCondition()` creates AndCondition objects with left and right children
  * `visitTagAction()` creates TagAction objects
- Validates semantic constraints:
  * Regex patterns are compilable
  * Folder names are valid
  * Time units are recognized
  * All required parameters are present

**Step 5: Rule Storage**
- All parsed Rule objects are stored in a list within the RuleEngine
- Rules can be sorted by priority if specified
- Multiple rules can match the same email - all will be evaluated

**Step 6: Email Retrieval**
- The EmailConnector (Mock or Real IMAP) fetches emails from the mailbox
- Each email is represented as an Email object with fields:
  * sender: Email address of sender
  * subject: Subject line
  * body: Email content
  * has_attachment: Boolean flag
  * labels: List of current tags/labels
  * folder: Current folder location

**Step 7: Condition Evaluation (Rule Application)**

For each email in the mailbox, the engine applies all rules sequentially:

```
FOR EACH email IN mailbox:
    FOR EACH rule IN rules (sorted by priority descending):
        result = EVALUATE rule.condition WITH email
        IF result == TRUE:
            FOR EACH action IN rule.actions:
                EXECUTE action ON email
            RECORD actions_taken FOR reporting
```

**Condition Evaluation Details:**

The evaluation process is recursive and respects the if-then logic:

- **IF**: Condition evaluation entry point
- **THEN**: Executed only if condition evaluates to TRUE
- **Boolean Logic**:
  * AND: Both operands must be TRUE (short-circuit: stops at first FALSE)
  * OR: At least one operand must be TRUE (short-circuit: stops at first TRUE)
  * NOT: Inverts the truth value of its operand
  * Parentheses: Override default precedence

**Example Evaluation:**

Rule: `if (sender contains "invoice" AND subject contains "urgent") OR has attachment then star;`

Email 1: sender="invoice@acme.com", subject="Payment Due", has_attachment=False
```
Evaluate: (sender contains "invoice" AND subject contains "urgent") OR has attachment
Step 1: sender contains "invoice" → TRUE
Step 2: subject contains "urgent" → FALSE
Step 3: TRUE AND FALSE → FALSE
Step 4: has attachment → FALSE
Step 5: FALSE OR FALSE → FALSE
Result: Condition FALSE → No action taken
```

Email 2: sender="boss@company.com", subject="Report", has_attachment=True
```
Evaluate: (sender contains "invoice" AND subject contains "urgent") OR has attachment
Step 1: sender contains "invoice" → FALSE
Step 2: (short-circuit left side of AND, no need to check subject)
Step 3: FALSE AND (anything) → FALSE
Step 4: has attachment → TRUE
Step 5: FALSE OR TRUE → TRUE
Result: Condition TRUE → Execute StarAction ✓
```

**Step 8: Action Execution**

When a condition evaluates to TRUE, all actions in the rule are executed in sequence:

- **TagAction**: Adds label to email.labels list, or calls connector.add_label() for real IMAP
- **StarAction**: Sets starred flag, or calls connector.star_email() for real IMAP
- **MoveAction**: Changes email.folder, or calls connector.move_email() for real IMAP
- **DeleteAction**: Moves to trash, or calls connector.delete_email() for real IMAP
- **ArchiveAction**: Moves to archive folder, or calls connector.archive_email() for real IMAP

**Action Atomicity**: Each action is executed independently. If one action fails, subsequent actions are still attempted (best-effort execution).

**Step 9: Results Reporting**

After processing all emails:
- Returns a dictionary mapping email subjects to actions taken
- Logs all modifications for audit trail
- Provides summary statistics (e.g., "Starred 5 emails, Archived 12 emails")

#### **Multi-Rule Interaction Example**

Given these rules in order:
```
// Rule 1
if sender contains "newsletter" then archive;

// Rule 2  
if subject contains "urgent" then star;

// Rule 3
if has attachment then tag "has-attachment";
```

Email: sender="newsletter@tech.com", subject="Urgent: Tech News", has_attachment=True

**Execution:**
1. Rule 1 evaluates: sender contains "newsletter" → TRUE → Execute archive
2. Rule 2 evaluates: subject contains "urgent" → TRUE → Execute star
3. Rule 3 evaluates: has attachment → TRUE → Execute tag "has-attachment"

**Final State**: Email is archived, starred, and tagged with "has-attachment"

This demonstrates that multiple rules can match and all matching rules apply their actions, allowing complex automation workflows.

---

## Practical DSL Rule Examples with Detailed Explanations

### Example 1: Simple Sender-Based Rule

**DSL Rule:**
```
if sender contains "boss@company.com" then tag "priority" and star;
```

**How This Rule Works:**

1. **Parsing**: The lexer tokenizes this into: [IF, SENDER, CONTAINS, STRING("boss@company.com"), THEN, TAG, STRING("priority"), AND, STAR, SEMI]

2. **Grammar Matching**: The parser matches this against the `rule` production:
   - IF keyword matched
   - Condition: simple_condition → SenderMatch (SENDER + operator + STRING)
   - THEN keyword matched
   - First action: TagAction
   - AND keyword for additional action
   - Second action: StarAction
   - SEMI terminates the rule

3. **Domain Objects Created**:
   - SenderCondition(operator="contains", value="boss@company.com")
   - TagAction(tag="priority")
   - StarAction()
   - Rule(condition=SenderCondition, actions=[TagAction, StarAction])

4. **Execution**: For each email, the engine checks if "boss@company.com" appears anywhere in the sender field (case-insensitive). If true, it adds the "priority" label and sets the starred flag.

**Use Case**: Automatically flag all emails from your manager as high priority so they stand out in your inbox.

---

### Example 2: Complex Boolean Logic with Parentheses

**DSL Rule:**
```
if (sender contains "vendor@supplier.com" or sender ends with "@supplier.com") 
   and subject contains "invoice" 
then move to "Finance" and tag "billing";
```

**How This Rule Works:**

1. **Operator Precedence**: The parentheses force the OR operation to be evaluated first, then the result is combined with the subject condition using AND.

2. **Parse Tree Structure**:
   ```
   Rule
   ├── Condition: AndCondition
   │   ├── Left: OrCondition
   │   │   ├── Left: SenderCondition(operator="contains", value="vendor@supplier.com")
   │   │   └── Right: SenderCondition(operator="ends_with", value="@supplier.com")
   │   └── Right: SubjectCondition(operator="contains", value="invoice")
   └── Actions: [MoveAction("Finance"), TagAction("billing")]
   ```

3. **Evaluation Logic**:
   - First evaluates: (sender contains "vendor@supplier.com" OR sender ends with "@supplier.com")
   - If either OR operand is TRUE, the OR expression is TRUE (short-circuit)
   - Then evaluates: (OR result) AND (subject contains "invoice")
   - Both must be TRUE for the overall condition to be TRUE

4. **Example Emails**:
   - Email A: sender="vendor@supplier.com", subject="Invoice #1234" → **MATCHES** (first OR true, AND true)
   - Email B: sender="billing@supplier.com", subject="Invoice Q4" → **MATCHES** (second OR true, AND true)
   - Email C: sender="vendor@supplier.com", subject="General Question" → **NO MATCH** (OR true, but AND false)
   - Email D: sender="other@company.com", subject="Invoice" → **NO MATCH** (OR false)

**Use Case**: Automatically organize invoices from any email address at a supplier domain into a dedicated Finance folder.

---

### Example 3: Negation with NOT Operator

**DSL Rule:**
```
if sender contains "@company.com" and not subject contains "newsletter" then tag "internal";
```

**How This Rule Works:**

1. **NOT Operator Precedence**: NOT has the highest precedence, so it binds tightly to the subject condition.

2. **Parse Tree**:
   ```
   AndCondition
   ├── Left: SenderCondition(operator="contains", value="@company.com")
   └── Right: NotCondition
       └── Inner: SubjectCondition(operator="contains", value="newsletter")
   ```

3. **Evaluation**: 
   - First checks if sender contains "@company.com" → TRUE/FALSE
   - Then evaluates subject contains "newsletter" → TRUE/FALSE
   - Applies NOT to invert the newsletter check
   - Finally combines with AND
   - Rule matches if sender is from company.com AND subject does NOT mention newsletter

4. **Example Emails**:
   - Email A: sender="john@company.com", subject="Project Update" → **MATCHES** (internal email, not newsletter)
   - Email B: sender="john@company.com", subject="Company Newsletter" → **NO MATCH** (is newsletter)
   - Email C: sender="external@vendor.com", subject="Project Update" → **NO MATCH** (not internal)

**Use Case**: Tag all internal company emails except newsletters, helping you focus on important inter-team communications.

---

### Example 4: Attachment-Based Rule

**DSL Rule:**
```
if sender contains "hr@company.com" and has attachment then tag "policy" and star;
```

**How This Rule Works:**

1. **HasAttachment Condition**: This is a special condition type that checks a boolean flag on the email object.

2. **Parse Tree**:
   ```
   AndCondition
   ├── Left: SenderCondition(operator="contains", value="hr@company.com")
   └── Right: HasAttachmentCondition()
   ```

3. **Evaluation**: Combines sender checking with attachment presence. The HasAttachmentCondition simply returns the value of email.has_attachment boolean field.

4. **Example Emails**:
   - Email A: sender="hr@company.com", has_attachment=True → **MATCHES** (policy document)
   - Email B: sender="hr@company.com", has_attachment=False → **NO MATCH** (just text)
   - Email C: sender="other@company.com", has_attachment=True → **NO MATCH** (wrong sender)

**Use Case**: Automatically flag HR policy documents that come with attachments, as these often require review and acknowledgment.

---

### Example 5: Time-Based Rule

**DSL Rule:**
```
if sender contains "newsletter" and received within 7 days then move to "Reading";
if sender contains "newsletter" and not received within 7 days then archive;
```

**How These Rules Work:**

1. **ReceivedTime Condition**: Uses a NUMBER token (7) and timeUnit token (days) to create a time-based condition.

2. **Two-Rule Strategy**: First rule catches recent newsletters for reading, second rule archives old ones.

3. **Grammar for Time Condition**:
   ```antlr
   simple_condition: RECEIVED WITHIN NUMBER timeUnit  # ReceivedTime
   timeUnit: DAYS | HOURS | WEEKS | MONTHS;
   ```

4. **Evaluation**: The ReceivedTime condition calculates the email's age by comparing its received timestamp to the current time, then checks if it falls within the specified window.

5. **Example Processing** (current date: Jan 4, 2026):
   - Email A: sender="newsletter@tech.com", received="Jan 2, 2026" → **Rule 1 MATCHES** (2 days ago, within 7 days)
   - Email B: sender="newsletter@tech.com", received="Dec 20, 2025" → **Rule 2 MATCHES** (15 days ago, not within 7 days)

**Use Case**: Keep recent newsletters accessible for reading while automatically cleaning up older ones to prevent inbox clutter.

---

### Example 6: Multiple Actions in Sequence

**DSL Rule:**
```
if subject contains "urgent" or subject contains "critical" 
then tag "urgent" and star and move to "Priority";
```

**How This Rule Works:**

1. **Multiple Actions**: Three actions chained with AND keyword. All actions execute in sequence when the condition is TRUE.

2. **Action Execution Order**:
   - First: TagAction("urgent") - adds the label
   - Second: StarAction() - sets the starred flag
   - Third: MoveAction("Priority") - relocates the email

3. **Connector Interaction**: For real IMAP:
   - Calls connector.add_label("urgent")
   - Calls connector.star_email(msg_id)
   - Calls connector.move_email(msg_id, "Priority")

4. **Atomicity**: Each action is independent. If one fails (e.g., folder doesn't exist), the others still execute.

**Use Case**: Comprehensive handling of urgent emails - label them, make them visually prominent with star, and move to a dedicated folder for immediate attention.

---

### Example 7: List-Based Sender Matching

**DSL Rule:**
```
if sender in ["boss@company.com", "ceo@company.com", "manager@company.com"] 
then tag "leadership" and star;
```

**How This Rule Works:**

1. **Grammar for Lists**:
   ```antlr
   simple_condition: SENDER IN list  # SenderInList
   list: LBRACKET STRING (COMMA STRING)* RBRACKET;
   ```

2. **Parsing**: The lexer recognizes the list syntax with brackets and comma-separated strings.

3. **Evaluation**: The SenderInList condition checks if email.sender matches any of the strings in the provided list (case-insensitive comparison).

4. **Advantages Over Multiple OR Conditions**:
   - More concise and readable
   - Easier to maintain (add/remove addresses in one place)
   - Potentially more efficient (single condition evaluation)

**Use Case**: Aggregate multiple VIP senders into a single rule for easier management.

---

### Example 8: Regex Pattern Matching

**DSL Rule:**
```
if subject matches /invoice[- ]?\d{3,6}/ then tag "invoice-numbered" and move to "Accounting";
```

**How This Rule Works:**

1. **Regex Token**: The REGEX token is defined as `/ (~[/\r\n])+ /` - content between forward slashes.

2. **Grammar**:
   ```antlr
   simple_condition: SUBJECT MATCHES REGEX  # SubjectRegex
   ```

3. **Visitor Validation**: When visiting the SubjectRegex node, the visitor extracts the regex pattern and validates it by attempting to compile it. If compilation fails, a ParseError is thrown immediately.

4. **Pattern Explanation**: `/invoice[- ]?\d{3,6}/`
   - `invoice` - literal text
   - `[- ]?` - optional space or hyphen
   - `\d{3,6}` - 3 to 6 digits

5. **Example Matches**:
   - "Invoice 12345" → **MATCHES**
   - "Invoice-987654" → **MATCHES**
   - "invoice123" → **MATCHES**
   - "Invoice" → **NO MATCH** (no digits)
   - "Invoice 12" → **NO MATCH** (only 2 digits)

**Use Case**: Extract and organize invoices that follow a specific numbering format, useful for accounting systems that expect standardized invoice identifiers.

---

### Example 9: Combining All Features - Production Rule

**DSL Rule:**
```
if (sender ends with "@vendor.com" or sender ends with "@supplier.co") 
   and (subject matches /PO[- ]?\d+/ or has attachment)
   and not subject contains "spam"
then tag "vendor-communication" and tag "requires-review" and star and move to "Vendors"
with priority 10;
```

**Complete Analysis:**

1. **Complex Nested Boolean Logic**:
   ```
   AndCondition
   ├── Left: AndCondition
   │   ├── Left: OrCondition (sender domain check)
   │   │   ├── sender ends with "@vendor.com"
   │   │   └── sender ends with "@supplier.co"
   │   └── Right: OrCondition (content check)
   │       ├── subject matches regex /PO[- ]?\d+/
   │       └── has attachment
   └── Right: NotCondition
       └── subject contains "spam"
   ```

2. **Multiple Actions**: Four actions to comprehensively handle vendor emails.

3. **Priority System**: The `with priority 10` clause ensures this rule is evaluated before lower-priority rules.

4. **Real-World Logic**: 
   - Must be from approved vendor domains
   - Must have either a PO number in subject OR an attachment
   - Must NOT be spam
   - If all conditions met: tag, mark important, organize

5. **Evaluation Short-Circuit Optimization**:
   - If sender domain check fails (first OR), the entire left side of top AND is FALSE → entire rule fails, no need to check attachments or regex
   - If sender domain check passes but content check fails, the NOT spam check is skipped
   - This saves computational resources on emails that clearly don't match

**Use Case**: Enterprise vendor management where purchase orders must be tracked, legitimate vendor emails must be prioritized, but spam from similar domains must be filtered out.

---

## Architecture & Pipeline

### Q5: Detailed pipeline of the framework

**Answer:**

```
┌─────────────────────────────────────────────────────────────────┐
│ PHASE 1: LEXICAL ANALYSIS (DFA)                                 │
├─────────────────────────────────────────────────────────────────┤
│ Input:"if sender contains \"invoice\" then move to \"Finance\"" │
│ Process: Character stream → DFA recognizes tokens               │
│ Output:                                                         │
│   IF, SENDER, CONTAINS, STRING("invoice"),                      │
│   THEN, MOVE, TO, STRING("Finance"), SEMI                       │
│                                                                 │
│ DFA States per Token:                                           │
│   • Keywords: 'if' → state machine for exact match              │
│   • STRING: '"' → [^"]* → '"'                                   │
│   • NUMBER: [0-9]+                                              │
│   • IDENTIFIER: [a-zA-Z_][a-zA-Z0-9_]*                          │
└─────────────────────────────────────────────────────────────────┘

┌────────────────────────────────────────────────────────────────┐
│ PHASE 2: SYNTAX ANALYSIS (PDA / LL(*) Parser)                  │
├────────────────────────────────────────────────────────────────┤
│ Input:  Token stream from lexer                                │
│ Process: LL(*) predictive parsing with unlimited lookahead     │
│ Output: Parse tree (CST - Concrete Syntax Tree)                │
│                                                                │
│ Parse Tree Example:                                            │
│   rule                                                         │
│   ├─ IF                                                        │
│   ├─ condition (SenderMatch)                                   │
│   │   ├─ SENDER                                                │
│   │   ├─ CONTAINS                                              │
│   │   └─ STRING("invoice")                                     │
│   ├─ THEN                                                      │
│   ├─ action (MoveAction)                                       │
│   │   ├─ MOVE                                                  │
│   │   ├─ TO                                                    │
│   │   └─ STRING("Finance")                                     │
│   └─ SEMI                                                      │
│                                                                │
│ PDA Operations:                                                │
│   • Push: IF → expect condition                                │
│   • Pop & Match: THEN → expect actions                         │
│   • Stack ensures balanced parentheses                         │
└────────────────────────────────────────────────────────────────┘

┌────────────────────────────────────────────────────────────────┐
│ PHASE 3: SEMANTIC ANALYSIS (AST Construction)                  │
├────────────────────────────────────────────────────────────────┤
│ Input:  Parse tree (CST)                                       │
│ Process: Visitor pattern walks tree, builds domain objects     │
│ Output: Rule(condition, actions[], priority)                   │
│                                                                │
│ Visitor Methods:                                               │
│   • visitSenderMatch() → SenderCondition("invoice", "contains")│
│   • visitMoveAction() → MoveAction("Finance")                  │
│   • visitRule() → Rule(cond, [action], priority=None)          │
│                                                                │
│ Validation Checks:                                             │
│    Regex syntax valid                                          │
│    Folder names recognized                                     │
│    Time units valid (days/hours/weeks/months)                  │
│    Actions have required parameters                            │
└────────────────────────────────────────────────────────────────┘

┌────────────────────────────────────────────────────────────────┐
│ PHASE 4: RULE EVALUATION (Boolean Engine)                      │
├────────────────────────────────────────────────────────────────┤
│ Input:  Rule objects + Email objects from connector            │
│ Process: Evaluate condition predicates, short-circuit logic    │
│ Output: Matched emails with applicable actions                 │
│                                                                │
│ Evaluation Flow:                                               │
│   For each email in mailbox:                                   │
│     For each rule (sorted by priority):                        │
│       result = evaluate_condition(rule.condition, email)       │
│       if result:                                               │
│         matched_rules.append((email, rule.actions))            │
│                                                                │
│ Condition Evaluation:                                          │
│   • SenderCondition: email.sender contains "invoice"?          │
│   • AndCondition: left AND right (short-circuit on false)      │
│   • OrCondition: left OR right (short-circuit on true)         │
│   • NotCondition: NOT inner                                    │
│                                                                │
│ Example:                                                       │
│   Email: sender="invoice@acme.com", subject="Q4 Invoice"       │
│   Rule: if sender contains "invoice" then move to "Finance"    │
│   → SenderCondition.evaluate() → True                          │
│   → MoveAction("Finance") added to execution queue             │
└────────────────────────────────────────────────────────────────┘

┌────────────────────────────────────────────────────────────────┐
│ PHASE 5: ACTION EXECUTION (Connector Layer)                    │
├────────────────────────────────────────────────────────────────┤
│ Input:  List of (email, actions[])                             │
│ Process: Execute actions via connector (Mock or IMAP)          │
│ Output: Modified mailbox state                                 │
│                                                                │
│ Action Types & IMAP Commands:                                  │
│   • StarAction → STORE +FLAGS (\\Flagged)                      │
│   • MoveAction → COPY + STORE +FLAGS (\\Deleted) + EXPUNGE     │
│   • DeleteAction → STORE +FLAGS (\\Deleted) + EXPUNGE          │
│   • ArchiveAction → COPY to [Gmail]/All Mail + DELETE          │
│   • TagAction → STORE +X-GM-LABELS "label"                     │
│                                                                │
│ Safety Features:                                               │
│   • Confirmation for bulk destructive operations               │
│   • Dry-run mode with MockConnector                            │
│   • Transaction log for audit trail                            │
│   • Rollback capability (restore from trash)                   │
└────────────────────────────────────────────────────────────────┘
```

---

### Q6: Detail to each phase in the pipeline

#### **Phase 1: Lexical Analysis (Tokenization via DFA)**

**Q: How does the lexer work?**

**A:** The lexer is a collection of DFAs (Deterministic Finite Automata), one per token type. Each DFA processes the character stream independently and competes to match the longest token.

**DFA State Diagram for STRING Token:**
```
    '"'       [^"\n]*        '"'
(Start) → (InString) → ... → (Accept)
             ↓ ["] 
          (Reject)
```

**DFA State Diagram for KEYWORD (e.g., "if"):**
```
      'i'        'f'      
(Start) → (S1) → (Accept)
  ↓ [^i]    ↓ [^f]
(Reject)  (Reject)
```

**Token Examples:**
```antlr
IF         : 'if';                    // DFA: exact match 'i' → 'f'
STRING     : '"' (~["\r\n])* '"';     // DFA: quote → any char except quote → quote
REGEX      : '/' (~[/\r\n])+ '/';     // DFA: slash → any non-slash → slash
NUMBER     : [0-9]+;                  // DFA: digit loop (one or more)
IDENTIFIER : [a-zA-Z_][a-zA-Z0-9_]*;  // DFA: letter/underscore → alphanumeric*
```

**Ambiguity Resolution:**
- **Longest Match:** "contains" matches CONTAINS, not IDENTIFIER
- **Priority Order:** Keywords defined before IDENTIFIER in grammar
- **Explicit Tokens:** STRING needs quotes to avoid collision with WORD

---

#### **Phase 2: Syntax Analysis (Parsing via PDA)**

**Q: How does the parser handle operator precedence?**

**A:** Precedence is encoded structurally in the grammar via rule ordering and recursion depth:

```antlr
condition
    : NOT condition                    # NotCondition     (Highest precedence)
    | LPAREN condition RPAREN          # ParenCondition   (Override precedence)
    | condition AND condition          # AndCondition     (Medium precedence)
    | condition OR condition           # OrCondition      (Lowest precedence)
    | simple_condition                 # SimpleConditionRule
    ;
```

**Precedence Demonstration:**

| Input | Parse Tree | Interpretation |
|-------|-----------|----------------|
| `a AND b OR c` | `OR(AND(a,b), c)` | AND binds tighter than OR |
| `NOT a AND b` | `AND(NOT(a), b)` | NOT binds tighter than AND |
| `(a OR b) AND c` | `AND(OR(a,b), c)` | Parentheses override |

**PDA Stack Operations for `if (a AND b) then star;`:**
```
Input: IF LPAREN IDENTIFIER AND IDENTIFIER RPAREN THEN STAR SEMI

Stack Trace:
1. Push rule → expect IF
2. Match IF, push condition → expect LPAREN or condition
3. Match LPAREN → push condition → expect condition
4. Match IDENTIFIER → reduce simple_condition
5. Match AND → push condition → expect second operand
6. Match IDENTIFIER → reduce simple_condition
7. Reduce AND(left, right) → pop 2, push 1
8. Match RPAREN → pop ParenCondition
9. Match THEN → expect actions
10. Match STAR → reduce StarAction
11. Match SEMI → reduce rule → accept
```

---

#### **Phase 3: Semantic Analysis & AST Construction**

**Q: How do you convert parse tree to domain objects?**

**A:** Using the **Visitor Pattern** on ANTLR's labeled alternatives:

**Example Grammar Fragment:**
```antlr
simple_condition
    : SENDER operator STRING           # SenderMatch
    | SUBJECT MATCHES REGEX            # SubjectRegex
    | HAS ATTACHMENT                   # HasAttachment
    ;
```

**Visitor Implementation Description:**

The Visitor Pattern traverses the parse tree and converts it into domain objects. For each labeled alternative in the grammar, a corresponding visitor method is created:

- **visitSenderMatch**: Extracts the sender operator (contains, is, starts with, ends with) and pattern string from the parse context. The pattern string has surrounding quotes removed. Creates a SenderCondition object with the extracted values.

- **visitSubjectRegex**: Extracts regex pattern from the REGEX token by removing the surrounding slashes. Validates the regex syntax by attempting to compile it using the regex library. If compilation fails, throws a ParseError with detailed error information. Returns a SubjectCondition object with 'matches' operator and the validated pattern.

- **visitRule**: Recursively visits the condition subtree to build the complete condition object tree (which may include nested AND/OR/NOT conditions). Iterates through all action nodes and visits each one to build action objects. Checks if an optional priority clause exists and visits it if present. Constructs and returns a Rule object containing the condition tree, list of actions, and optional priority value.

**Semantic Validation:**
1. **Type Checking:** Ensure operators match field types (e.g., WITHIN only for RECEIVED)
2. **Regex Validation:** Compile regex patterns to catch syntax errors early
3. **Folder Validation:** Check if target folders exist (optional, warn if not)
4. **Action Parameters:** Ensure TAG has string, MOVE has target folder

---

#### **Phase 4: Rule Evaluation Engine**

**Q: How do you evaluate complex boolean conditions efficiently?**

**A:** Using **recursive descent evaluation** with **short-circuit optimization**:

**Condition Evaluation Algorithm:**

The rule engine evaluates conditions recursively using pattern matching on condition types:

1. **AndCondition Evaluation**: 
   - First evaluates the left condition recursively
   - Implements short-circuit logic: if left is False, immediately returns False without evaluating right
   - Only if left is True, proceeds to evaluate and return the right condition result
   - This optimization avoids unnecessary computation when the outcome is already determined

2. **OrCondition Evaluation**: 
   - First evaluates the left condition recursively
   - Implements short-circuit logic: if left is True, immediately returns True without evaluating right
   - Only if left is False, proceeds to evaluate and return the right condition result
   - Maximizes performance by skipping redundant evaluations

3. **NotCondition Evaluation**: 
   - Recursively evaluates the inner condition
   - Returns the logical negation of the inner result
   - Allows proper handling of complex negations like NOT (a AND b)

4. **SenderCondition Evaluation**: 
   - Converts both the pattern and email sender to lowercase for case-insensitive comparison
   - For 'contains' operator: checks if pattern is a substring of the sender address
   - For 'equals' operator: performs exact string match comparison
   - For 'starts_with' operator: checks if sender begins with the pattern
   - For 'ends_with' operator: checks if sender ends with the pattern (useful for domain matching)

5. **SubjectCondition, BodyCondition, HasAttachmentCondition**: Follow similar pattern-matching logic

This recursive descent approach efficiently evaluates complex nested conditions while maintaining proper operator precedence and short-circuit semantics.

**Example Evaluation:**
```
Rule: if (sender contains "invoice" AND subject contains "urgent") 
         OR has attachment then star;

Email 1: sender="invoice@acme.com", subject="Payment", attachment=False
  → sender contains "invoice" → True
  → subject contains "urgent" → False
  → True AND False → False
  → has attachment → False
  → False OR False → False
  → No action

Email 2: sender="boss@company.com", subject="Urgent Report", attachment=True
  → sender contains "invoice" → False
  → (short-circuit: no need to evaluate subject for left side)
  → has attachment → True
  → False OR True → True
  → StarAction executed ✓
```

**Complexity Analysis:**
- **Worst Case:** O(N * R * C) where N = emails, R = rules, C = avg condition depth
- **Optimization:** Short-circuit evaluation reduces average case significantly
- **Indexing:** Could pre-index emails by sender/subject for O(log N) lookups

---



**Safety Features:**
1. **Dry-Run Mode:** Use MockConnector to preview actions
2. **Confirmation:** Prompt user for bulk destructive operations
3. **Error Recovery:** Catch IMAP exceptions, retry with exponential backoff
4. **Audit Trail:** Log all actions for accountability
5. **Rollback:** Move to trash first (Gmail's "[Gmail]/Trash" folder)

---

## Grammar Design & Automata Theory

### Q7: How to define the grammar? What are the key design decisions?

**Answer:**

#### **Grammar Design Principles**

**1. Separation of Concerns:**
- **EmailRules.g4:** Formal, unambiguous DSL for automation rules
- **AgentQuery.g4:** Natural language-like queries for user interaction

**2. Precedence Encoding:**
```antlr
// EmailRules.g4 - Boolean Logic Precedence
condition
    : NOT condition                    # NotCondition     (Precedence 3 - highest)
    | LPAREN condition RPAREN          # ParenCondition   (Override)
    | condition AND condition          # AndCondition     (Precedence 2)
    | condition OR condition           # OrCondition      (Precedence 1 - lowest)
    | simple_condition                 # SimpleConditionRule
    ;
```

**Why this order?**
- NOT at top → highest precedence → evaluated first
- Parentheses provide explicit grouping
- AND before OR → `a OR b AND c` parses as `a OR (b AND c)`
- Simple conditions at bottom → base case for recursion

**3. Labeled Alternatives:**
```antlr
simple_condition
    : SENDER operator STRING           # SenderMatch
    | SUBJECT MATCHES REGEX            # SubjectRegex
    | BODY operator STRING             # BodyMatch
    | HAS ATTACHMENT                   # HasAttachment
    | RECEIVED WITHIN NUMBER timeUnit  # ReceivedTime
    ;
```

**Benefits:**
- Each alternative gets a unique visitor method
- Type-safe AST construction
- Easier to extend with new condition types

**4. Token Design:**

| Token Type | Pattern | Example | Ambiguity Resolution |
|------------|---------|---------|---------------------|
| STRING | `"..."` | `"urgent"` | Quotes required, prevents WORD collision |
| REGEX | `/...(/` | `/invoice-\d+/` | Slashes distinguish from STRING |
| NUMBER | `[0-9]+` | `30` | Digits only, no decimals |
| IDENTIFIER | `[a-zA-Z_][a-zA-Z0-9_]*` | `workflow_name` | Must start with letter/underscore |
| WORD | `[a-zA-Z0-9@._-]+` | `boss@company.com` | For natural queries, allows email patterns |

**5. Whitespace & Comments:**
```antlr
WS      : [ \t\r\n]+ -> skip;
COMMENT : '//' ~[\r\n]* -> skip;
```
- Hidden channels → invisible to parser
- Preserves readability without complicating grammar

---

#### **Automata Theory Mapping**

**Q: How does this grammar map to automata theory concepts?**

**A:**

| Grammar Component | Automaton Type | Formal Model | Capabilities |
|-------------------|----------------|--------------|--------------|
| **Lexer** | DFA | $(Q, \Sigma, \delta, q_0, F)$ | Recognizes regular languages (tokens) |
| **Parser** | PDA | $(Q, \Sigma, \Gamma, \delta, q_0, Z_0, F)$ | Recognizes context-free languages |
| **LL(*)** | Enhanced PDA | Unlimited lookahead | Resolves ambiguity without backtracking |

**Lexer as DFA:**
```
State Diagram for 'if' keyword:

     'i'        'f'       [^a-z]
  ○ ----→ ○ ----→ ((○)) ----→ emit IF token
  q0      q1      q2
              ↓ [a-z]
              reject (continue as IDENTIFIER)
```

**Parser as PDA:**
```
Stack-based parsing for: if a AND b then star;

| Input Remaining      | Stack                    | Action          |
|---------------------|--------------------------|-----------------|
| if a AND b then ... | [S]                      | Push rule       |
| a AND b then ...    | [rule, condition]        | Push condition  |
| AND b then ...      | [rule, condition, a]     | Reduce simple_c |
| b then ...          | [rule, condition, AND]   | Push condition  |
| then ...            | [rule, condition, b]     | Reduce simple_c |
| ...                 | [rule, condition]        | Reduce AND      |
| star;               | [rule, action]           | Push action     |
| ;                   | [rule]                   | Reduce action   |
| ε                   | [rule]                   | Reduce rule     |
```

**Language Hierarchy:**
```
┌─────────────────────────────────────┐
│  Regular Languages (Type 3)         │
│  • Keywords: if, then, and, or      │ ← Lexer (DFA)
│  • Tokens: STRING, NUMBER, REGEX    │
└──────────────┬──────────────────────┘
               │
┌──────────────▼──────────────────────┐
│  Context-Free Languages (Type 2)    │
│  • Nested conditions: (a AND(bORc)) │ ← Parser (PDA)
│  • Balanced parentheses             │
│  • Recursive action lists           │
└──────────────┬──────────────────────┘
               │
┌──────────────▼──────────────────────┐
│  Context-Sensitive (Type 1)         │
│  • Semantic validation              │ ← Visitor (Beyond CFG)
│  • Type checking                    │
│  • Scope resolution                 │
└─────────────────────────────────────┘
```

---

### Q8: Is the grammar ambiguous? How do you detect/resolve ambiguity?

**Answer:**

**Potential Ambiguities & Resolutions:**

**1. Operator Precedence Ambiguity:**

**Problem:** `a OR b AND c` could parse as:
- `OR(a, AND(b, c))` ✓ Correct
- `AND(OR(a, b), c)` ✗ Wrong

**Solution:** Grammar structure enforces precedence:
```antlr
condition
    : NOT condition           # Highest
    | condition AND condition # Medium
    | condition OR condition  # Lowest
    ;
```

**Verification Test Strategy:**

To verify operator precedence is correctly enforced by the grammar structure:

1. **Test Input**: Parse the rule "if a OR b AND c then star;"
2. **Expected Structure**: The resulting condition tree should have:
   - Root condition: OrCondition object
   - Left child: simple condition representing 'a'
   - Right child: AndCondition object with children 'b' and 'c'
3. **Confirmation**: This tree structure proves that AND has higher precedence than OR, causing 'b AND c' to be grouped together as a subtree before being combined with 'a' via the OR operator at the root level.

**2. Keyword vs. Identifier Ambiguity:**

**Problem:** Is "sender" a keyword or identifier?

**Solution:** Explicit keyword tokens defined first:
```antlr
SENDER : 'sender';  // Defined first → higher priority
IDENTIFIER : [a-zA-Z_][a-zA-Z0-9_]*;  // Defined later
```

**3. String vs. Word Ambiguity (AgentQuery):**

**Problem:** In queries, `show emails from boss` — is "boss" a WORD or needs quotes?

**Solution:** Two token types:
```antlr
QUOTED_STRING : '"' (~["\r\n])* '"';
WORD : [a-zA-Z0-9@._-]+;

word_or_phrase : QUOTED_STRING | WORD (WORD)*;
```

Allows both: `show emails from boss` and `show emails from "boss@company.com"`

**Ambiguity Detection:**
- ANTLR generates warnings for ambiguous rules during grammar compilation
- Unit tests assert parse tree structure for edge cases
- Use `-diagnostics` flag: `antlr4 -diagnostics EmailRules.g4`

**Example Warning:**
```
Decision can match input such as "NOT NOT NOT" using multiple alternatives
```
→ Solution: Left-factoring or explicit associativity

---

## Design Trade-offs & Decisions

### Q9: What are the key design decisions and trade-offs?

**Answer:**

| Decision | Alternative Considered | Reasoning |
|----------|----------------------|-----------|
| **ANTLR4 over Regex** | Python regex + manual parsing | Regex brittle for nested logic; ANTLR provides structure, error recovery, extensibility |
| **Two Grammars** | Single unified grammar | Separation allows formal rules (precise) + NL queries (flexible) with different error tolerance |
| **LL(*) over LR** | Yacc/Bison (LR parser) | ANTLR's LL(*) easier to understand, better error messages, Python integration |
| **Visitor over Listener** | ANTLR Listener pattern | Visitor gives control flow, returns values, cleaner AST construction |
| **Mock + Real Connectors** | Real IMAP only | Mock enables fast unit tests, deterministic behavior, no network dependency |
| **Priority as Optional** | Required priority | Most rules don't need priority; optional keeps DSL simple |
| **String Delimiters** | Single vs. double quotes | Double quotes (`"`) avoid escaping in common email addresses |
| **Case-Sensitive Lexer** | Case-insensitive | Case-sensitive follows most programming language conventions; can normalize in preprocessing |

---

## Professor's Likely Questions

### **Automata Theory Questions**

**Q1: Explain the difference between DFA and NFA. Which does ANTLR use for lexing?**

**A:** 
- **DFA (Deterministic Finite Automaton):** Each state has exactly one transition per input symbol. No epsilon transitions. ANTLR lexer compiles to DFA for efficient O(n) tokenization.
- **NFA (Nondeterministic Finite Automaton):** States can have multiple transitions per symbol, epsilon transitions allowed. Used during grammar design, but ANTLR converts to DFA.

ANTLR lexer internally uses DFA for performance. The lexer generator converts regex patterns in token rules to DFA states.

---

**Q2: Why is your grammar LL(*) and not LR? What's the difference?**

**A:**
- **LL (Left-to-right, Leftmost derivation):** Top-down parsing, builds tree from root to leaves. Requires predicting production based on lookahead.
- **LR (Left-to-right, Rightmost derivation):** Bottom-up parsing, builds tree from leaves to root. More powerful (handles left recursion), but harder to understand.

**Why LL(*):**
1. ANTLR 4 provides LL(*) with unlimited lookahead → resolves ambiguity without backtracking
2. Better error messages (knows what's expected at each point)
3. Easier to write grammars (no shift-reduce conflicts)
4. Our grammar has no left recursion (precedence via rule ordering)

**Trade-off:** LL(*) may be slower than LALR(1) for very large inputs, but our rule files are small (< 1000 lines typically).

---

**Q3: How does your parser handle left recursion?**

**A:** Our grammar avoids **direct left recursion**. Compare:

**Left-Recursive (problematic for LL):**
```antlr
expr : expr '+' term | term;  // expr → expr ... (infinite loop in LL)
```

**Right-Recursive (LL-compatible):**
```antlr
expr : term ('+' term)*;  // term followed by zero or more + term
```

**Our condition grammar:**
```antlr
condition
    : NOT condition                # Right recursion (ok)
    | condition AND condition      # Left recursion (but LL(*) handles it!)
    | condition OR condition
    | simple_condition
    ;
```

ANTLR 4's LL(*) can handle **indirect left recursion** through unlimited lookahead, but we structure precedence to minimize this. The parser uses memoization to avoid exponential complexity.

---

**Q4: Prove that your grammar is context-free (Type 2 in Chomsky hierarchy).**

**A:** A grammar is context-free if all production rules are of the form:
```
A → α
```
where `A` is a single non-terminal and `α` is a string of terminals/non-terminals.

**Proof:**
- All EmailRules.g4 rules follow this pattern:
  - `rule → IF condition THEN action+ SEMI` ✓
  - `condition → NOT condition` ✓
  - `condition → condition AND condition` ✓
- No context-dependent rules (e.g., `αAβ → αγβ` where context `α, β` affects production)
- Can be recognized by a PDA (ANTLR's parser is a PDA)

**Therefore, EmailRules.g4 is context-free (CFG).** ∎

---

**Q5: What is the time complexity of parsing a rule?**

**A:**
- **Lexing:** O(n) where n = input length (DFA linear scan)
- **Parsing:** O(n) for LL(*) with memoization (ANTLR's adaptive parsing)
- **Total:** O(n) for a single rule file

**Without memoization:** LL(*) could be exponential in worst case due to unlimited lookahead, but ANTLR 4 caches lookahead decisions → amortized O(n).

**Q7: How would you extend this to support machine learning-based intent detection?**

**A:** Hybrid approach combining formal parsing + ML:

**Architecture:**
```
User Input: "Can you show me emails from my boss about the project?"
                              ↓
                    ┌─────────┴──────────┐
                    │ Intent Classifier  │ (ML Model)
                    │ BERT / DistilBERT  │
                    └─────────┬──────────┘
                              ↓
                    Intent: "query_emails"
                    Entities: {from: "boss", about: "project"}
                              ↓
                    ┌─────────┴──────────┐
                    │  Grammar Parser    │ (ANTLR)
                    │  AgentQuery.g4     │
                    └─────────┬──────────┘
                              ↓
                    Parse Tree → Domain Objects
```

**ML Model Training:**
1. Collect labeled examples: `("show unread emails", QUERY_EMAILS)`
2. Fine-tune BERT on intent classification task
3. Use NER (Named Entity Recognition) for entity extraction
4. Fall back to grammar parser for unambiguous commands

**Benefits:**
- Handle typos, synonyms, variations
- Learn from user feedback
- Support multi-language

**Trade-off:** ML adds latency and requires training data

---

**Q8: What happens if two rules match the same email with conflicting actions?**

**A:** Priority-based resolution:

**Scenario:**
```
Rule 1: if sender contains "newsletter" then move to "Archive"; (priority 1)
Rule 2: if subject contains "urgent" then star; (priority 10)
```

**Email:** `sender="newsletter@example.com", subject="Urgent Newsletter"`

**Resolution:**
1. Both rules match
2. Sort by priority (higher = more important)
3. Execute Rule 2 first (star), then Rule 1 (move to Archive)

**Conflicting Actions (same target):**
- `move to "A"` + `move to "B"` → Last action wins (or error)
- `star` + `unstar` → State-based idempotency (star = set flag, unstar = unset flag)

**Best Practice:** Use priority to enforce order, or add conflict detection in validation phase.

---

**Q9: How do you handle internationalization (non-English emails)?**

**A:**

**Current Support:**
- STRING tokens support UTF-8 (ANTLR default)
- Email subjects/bodies can be non-ASCII

**Challenges:**
1. **Keyword Localization:** `if` vs. `si` (French) vs. `wenn` (German)
   - **Solution:** Multiple grammars or parameterized keywords
2. **Character Sets:** Cyrillic, Chinese, Arabic
   - **Solution:** Unicode normalization (NFC), regex with `\p{L}` for letters
3. **Date/Time Formats:** MM/DD/YYYY vs. DD/MM/YYYY
   - **Solution:** Locale-aware parsing with `dateutil`

**Example Localized Grammar (French):**
```antlr
grammar EmailRulesFr;
SI : 'si';
ALORS : 'alors';
EXPEDITEUR : 'expéditeur';

regle: SI condition ALORS action+ SEMI;
```

---

**Q10: What security concerns exist with user-defined rules?**

**A:**

**Threats:**

1. **Regex DoS (ReDoS):**
   - Malicious regex: `(a+)+b` with input "aaaa..." → exponential backtracking
   - **Mitigation:** Timeout on regex matching, validate regex complexity

2. **Injection Attacks:**
   - If folder names are unsanitized: `move to "../../etc/passwd"`
   - **Mitigation:** Whitelist folder names, validate paths

3. **Information Disclosure:**
   - Rules might leak email metadata (sender, subject) in logs
   - **Mitigation:** Encrypt logs, redact sensitive fields

4. **Privilege Escalation:**
   - Rules execute with user's email permissions
   - **Mitigation:** OAuth2 with least-privilege scopes

5. **Rule Tampering:**
   - Attacker modifies rule file to exfiltrate data
   - **Mitigation:** Sign rule files, version control with audit trail

---

### **Advanced Questions**

**Q11: Can you convert your grammar to a finite state machine?**

**A:** **No, not fully.** Here's why:

**Finite State Machine (FSM) = DFA:**
- Recognizes **regular languages** (Type 3)
- No stack, no memory of nested structures

**Our Grammar (CFG):**
- Recognizes **context-free languages** (Type 2)
- Requires stack for balanced parentheses: `((a AND b) OR c)`

**What CAN be converted:**
- **Lexer tokens** (STRING, NUMBER, IDENTIFIER) → each is a DFA
- **Non-nested rules** (e.g., `if a then star;`) → possible with DFA

**What CANNOT be converted:**
- Nested conditions: `if (a AND (b OR (c AND d))) then star;`
- Requires PDA (stack) to match parentheses

**Pumping Lemma Proof:**
- Consider language L = {`(^n)^n` | n ≥ 1} (balanced parens)
- Assume L is regular → DFA exists
- Pumping lemma says we can pump substring to get `(^(n+k))^n` → not in L
- Contradiction → L is not regular → CFG needed

---

**Q12: How would you implement a rule optimizer to simplify boolean conditions?**

**A:** Use **boolean algebra identities** and **AST transformations**:

**Identities:**
1. **Double Negation:** `NOT (NOT a)` → `a`
2. **De Morgan's Laws:** `NOT (a AND b)` → `(NOT a) OR (NOT b)`
3. **Absorption:** `a OR (a AND b)` → `a`
4. **Contradiction:** `a AND (NOT a)` → `False`
5. **Tautology:** `a OR (NOT a)` → `True`

**Optimization Algorithm:**

The optimizer traverses the condition tree recursively, applying algebraic simplifications at each node:

1. **NotCondition Optimization**: 
   - First optimizes the inner condition recursively to ensure all nested optimizations are applied
   - Then checks for the double negation pattern: if the inner condition is also a NotCondition, removes both NOT operators and returns the innermost condition directly
   - This eliminates unnecessary nested negations like NOT (NOT a) → a

2. **AndCondition Optimization**: 
   - Recursively optimizes both left and right children first
   - Applies simplification rules:
     * **Identity Law**: If left equals right, returns just one copy (a AND a → a)
     * **Contradiction Detection**: If left and right are logical negations of each other (a AND NOT a), returns a False constant
     * **Absorption**: If one operand contains the other in a disjunctive form, simplifies accordingly
   - Otherwise, returns the optimized AndCondition with simplified children

3. **OrCondition Optimization**: 
   - Similar recursive optimization of children
   - Applies or-specific rules:
     * **Identity Law**: a OR a → a
     * **Tautology Detection**: a OR NOT a → True
     * **Absorption**: Simplifies expressions like a OR (a AND b) → a

4. **Leaf Condition Processing**: 
   - SenderCondition, SubjectCondition, etc. are returned as-is (already in simplest form)

**Optimization Example:**
```
Original Rule: if not (not (sender contains "x")) then star;
Parse Tree:    NotCondition(NotCondition(SenderCondition(...)))
Optimized:     SenderCondition(...)
Final Rule:    if sender contains "x" then star;
```

This approach reduces complex boolean expressions to their simplest equivalent forms, improving both readability and evaluation performance.

---

## Diagrams & Visual Aids

### Complete System Architecture

```
┌───────────────────────────────────────────────────────────────────┐
│                         USER INTERFACE                            │
│  • CLI (Typer)                                                    │
│  • Interactive REPL                                               │
│  • Validate / Query / Apply commands                              │
└─────────────┬─────────────────────────────────────────────────────┘
              │ User Input: DSL rules or NL queries
              ▼
┌──────────────────────────────────────────────────────────────────┐
│                     PARSING LAYER (ANTLR4)                       │
├──────────────────────────────────────────────────────────────────┤
│  ┌─────────────────┐         ┌─────────────────┐                 │
│  │ EmailRules.g4   │         │ AgentQuery.g4   │                 │
│  │ (Formal DSL)    │         │ (Natural Lang)  │                 │
│  └────────┬────────┘         └────────┬────────┘                 │
│           │                           │                          │
│  ┌────────▼──────────────────────────▼────────┐                  │
│  │         ANTLR Lexer (DFA)                  │                  │
│  │  Tokenize: IF, SENDER, STRING, etc.        │                  │
│  └────────┬───────────────────────────────────┘                  │
│           │ Token Stream                                         │
│  ┌────────▼───────────────────────────────────┐                  │
│  │      ANTLR Parser (PDA, LL(*))             │                  │
│  │  Build Parse Tree (CST)                    │                  │
│  └────────┬───────────────────────────────────┘                  │
│           │ Parse Tree                                           │
│  ┌────────▼───────────────────────────────────┐                  │
│  │    Visitor Pattern (AST Builder)           │                  │
│  │  Convert CST → Domain Objects              │                  │
│  └────────┬───────────────────────────────────┘                  │
└───────────┼──────────────────────────────────────────────────────┘
            │ Rule / Query Objects
            ▼
┌─────────────────────────────────────────────────────────────────┐
│                      DOMAIN MODEL LAYER                         │
├─────────────────────────────────────────────────────────────────┤
│  ┌──────────┐  ┌───────────┐  ┌────────┐  ┌──────┐              │
│  │  Email   │  │ Condition │  │ Action │  │ Rule │              │
│  ├──────────┤  ├───────────┤  ├────────┤  ├──────┤              │
│  │ sender   │  │ evaluate()│  │execute()  │cond  │              │
│  │ subject  │  │ AND/OR/NOT│  │star()  │  │acts[]│              │
│  │ body     │  │ Sender    │  │move()  │  │prior │              │
│  │ has_att  │  │ Subject   │  │delete()│  │      │              │
│  └──────────┘  └───────────┘  └────────┘  └──────┘              │
└─────────────────────────────────────────────────────────────────┘
            │
            ▼
┌───────────────────────────────────────────────────────────────────┐
│                       RULE ENGINE LAYER                           │
├───────────────────────────────────────────────────────────────────┤
│  ┌─────────────────────────────────────────────────────────┐     │
│  │  RuleEngine                                             │     │
│  │  • add_rules(rules)                                     │     │
│  │  • apply_all_to_emails(emails)                          │     │
│  │  • evaluate_condition(cond, email) → bool               │     │
│  │  • execute_actions(email, actions[])                    │     │
│  │                                                         │     │
│  │  Logic:                                                 │     │
│  │    for email in mailbox:                                │     │
│  │      for rule in sorted_by_priority(rules):             │     │
│  │        if evaluate_condition(rule.cond, email):         │     │
│  │          for action in rule.actions:                    │     │
│  │            action.execute(email, connector)             │     │
│  └─────────────────────────────────────────────────────────┘     │
└──────────────────────────────────────────────────────────────────┘
            │
            ▼
┌──────────────────────────────────────────────────────────────────┐
│                     CONNECTOR LAYER (Backend)                    │
├──────────────────────────────────────────────────────────────────┤
│  ┌─────────────────┐              ┌─────────────────┐            │
│  │ MockConnector   │              │ RealImapConnector│           │
│  ├─────────────────┤              ├─────────────────┤            │
│  │ • in-memory     │              │ • imaplib       │            │
│  │ • sample emails │              │ • Gmail/IMAP    │            │
│  │ • testing       │              │ • production    │            │
│  └────────┬────────┘              └────────┬────────┘            │
│           └──────────────┬─────────────────┘                     │
│                          │                                       │
│           ┌──────────────▼──────────────┐                        │
│           │  EmailConnector Interface   │                        │
│           │  • get_all_emails()          │                       │
│           │  • star_email(msg_id)        │                       │
│           │  • move_email(msg_id, folder)│                       │
│           │  • delete_email(msg_id)      │                       │
│           │  • archive_email(msg_id)     │                       │
│           └──────────────┬──────────────┘                        │
└──────────────────────────────────────────────────────────────────┘
                          │
                          ▼
             ┌────────────────────────┐
             │     Email Server       │
             │  • Gmail (IMAP)        │
             │  • Outlook             │
             │  • Other IMAP servers  │
             └────────────────────────┘
```

---

### Data Flow Diagram

```
┌─────────────┐
│  User Input │  "if sender contains 'invoice' then move to 'Finance';"
└──────┬──────┘
       │
       ▼
┌────────────────────────────────────────┐
│ LEXER (DFA)                            │
│ Tokens: [IF, SENDER, CONTAINS,         │
│          STRING("invoice"), THEN,      │
│          MOVE, TO, STRING("Finance"),  │
│          SEMI]                         │
└──────┬─────────────────────────────────┘
       │
       ▼
┌────────────────────────────────────────┐
│ PARSER (PDA)                           │
│ Parse Tree:                            │
│   rule                                 │
│   ├─ condition (SenderMatch)           │
│   └─ action (MoveAction)               │
└──────┬─────────────────────────────────┘
       │
       ▼
┌────────────────────────────────────────┐
│ VISITOR (AST Builder)                  │
│ Objects:                               │
│   Rule(                                │
│     condition=SenderCondition(         │
│       pattern="invoice",               │
│       operator="contains"              │
│     ),                                 │
│     actions=[MoveAction("Finance")]    │
│   )                                    │
└──────┬─────────────────────────────────┘
       │
       ▼
┌────────────────────────────────────────┐
│ VALIDATOR                              │
│  Folder "Finance" exists?              │
│  Regex syntax valid?                   │
│  Action parameters complete?           │
└──────┬─────────────────────────────────┘
       │
       ▼
┌────────────────────────────────────────┐
│ RULE ENGINE                            │
│ For each email:                        │
│   sender="invoice@acme.com"            │
│   → SenderCondition.evaluate() = True  │
│   → MoveAction.execute(email, conn)    │
└──────┬─────────────────────────────────┘
       │
       ▼
┌────────────────────────────────────────┐
│ CONNECTOR (IMAP)                       │
│ IMAP Commands:                         │
│   COPY msg_id "Finance"                │
│   STORE msg_id +FLAGS (\Deleted)       │
│   EXPUNGE                              │
└──────┬─────────────────────────────────┘
       │
       ▼
┌────────────────────┐
│  Email Moved!      │
└────────────────────┘
```

---

## Summary for Defense

### Key Takeaways (30-second pitch)

**"I built an Email Automation Agent that applies automata theory to solve real-world email management problems. The system uses two ANTLR4 grammars—one for formal DSL rules, one for natural language queries—parsed by a DFA lexer and LL(*) PDA parser. The parser generates domain objects (Condition, Action, Rule) that a rule engine evaluates against emails, executing actions via IMAP or mock connectors. Key innovations include grammar-encoded operator precedence (NOT > AND > OR), visitor-based AST construction, and a testable connector abstraction. The project demonstrates lexical analysis, syntax parsing, semantic validation, and practical application of formal language theory."**

---

### Questions to Anticipate & Prepare

1. **Draw the DFA for the STRING token.**
2. **Walk through the PDA stack trace for parsing `if a AND b then star;`**
3. **Explain how operator precedence is enforced in your grammar.**
4. **What is the time complexity of your parser? Prove it.**
5. **Is your grammar ambiguous? Show test cases.**
6. **How would you extend this to support workflows (sequential actions)?**
7. **What security concerns exist with user-defined rules?**
8. **Demonstrate live: parse a complex rule and show the AST.**

---
grammar EmailRules;

// Parser Rules
program: (rule | workflow)+ EOF;

rule: IF condition THEN action (AND action)* priority? SEMI;

workflow: WORKFLOW IDENTIFIER LBRACE step+ RBRACE;

step: STEP IDENTIFIER COLON action SEMI;

// Conditions (Boolean Logic)
// Precedence: NOT > AND > OR
condition
    : NOT condition                    # NotCondition
    | LPAREN condition RPAREN          # ParenCondition
    | condition AND condition          # AndCondition
    | condition OR condition           # OrCondition
    | simple_condition                 # SimpleConditionRule
    ;

simple_condition
    : SENDER operator STRING           # SenderMatch
    | SENDER IN list                   # SenderInList
    | SUBJECT operator STRING          # SubjectMatch
    | SUBJECT MATCHES REGEX            # SubjectRegex
    | BODY operator STRING             # BodyMatch
    | HAS ATTACHMENT                   # HasAttachment
    | RECEIVED WITHIN NUMBER timeUnit  # ReceivedTime
    ;

// Actions
action
    : TAG STRING                       # TagAction
    | MOVE TO STRING                   # MoveAction
    | DELETE                           # DeleteAction
    | ARCHIVE                          # ArchiveAction
    | STAR                             # StarAction
    | LOG STRING                       # LogAction
    ;

operator
    : CONTAINS 
    | EQUALS 
    | STARTS WITH 
    | ENDS WITH 
    | NOT CONTAINS
    ;

priority: WITH PRIORITY NUMBER;
list: LBRACKET STRING (COMMA STRING)* RBRACKET;
timeUnit: DAYS | HOURS | WEEKS | MONTHS;

// Lexer Rules
IF              : 'if';
THEN            : 'then';
AND             : 'and';
OR              : 'or';
NOT             : 'not';
WORKFLOW        : 'workflow';
STEP            : 'step';

SENDER          : 'sender';
SUBJECT         : 'subject';
BODY            : 'body';
RECEIVED        : 'received';
HAS             : 'has';
ATTACHMENT      : 'attachment';
CONTAINS        : 'contains';
EQUALS          : 'is';
STARTS          : 'starts';
ENDS            : 'ends';
WITHIN          : 'within';
IN              : 'in';

TAG             : 'tag';
MOVE            : 'move';
TO              : 'to';
DELETE          : 'delete';
ARCHIVE         : 'archive';
STAR            : 'star';
LOG             : 'log';

WITH            : 'with';
PRIORITY        : 'priority';
MATCHES         : 'matches';

IDENTIFIER      : [a-zA-Z_][a-zA-Z0-9_]*;
STRING          : '"' (~["\r\n])* '"';
REGEX           : '/' (~[/\r\n])+ '/';
NUMBER          : [0-9]+;

DAYS            : 'days' | 'day';
HOURS           : 'hours' | 'hour';
WEEKS           : 'weeks' | 'week';
MONTHS          : 'months' | 'month';

// Symbols
LPAREN          : '(';
RPAREN          : ')';
LBRACE          : '{';
RBRACE          : '}';
LBRACKET        : '[';
RBRACKET        : ']';
SEMI            : ';';
COMMA           : ',';
COLON           : ':';

WS              : [ \t\r\n]+ -> skip;
COMMENT         : '//' ~[\r\n]* -> skip;

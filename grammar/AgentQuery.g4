grammar AgentQuery;

// Parser Rules
query: command EOF;

command
    : show_cmd
    | action_cmd
    | create_rule_cmd
    | help_cmd
    | status_cmd
    ;

// SHOW/SEARCH commands
show_cmd
    : (SHOW | FIND | LIST | GET) ME? email_filter
    | (SHOW | LIST) MY? RULES
    | (SHOW | LIST) MY? WORKFLOWS
    ;

email_filter
    : (ALL | UNREAD | READ)? EMAILS from_clause? about_clause? time_clause? attach_clause?
    ;

from_clause: FROM email_or_name;
about_clause: ABOUT word_or_phrase;
time_clause: (IN | FROM) THE? LAST? number timeUnit;
attach_clause: WITH ATTACHMENTS;

// ACTION commands
action_cmd
    : action_verb email_reference (match_clause | to_clause)?
    ;

action_verb
    : STAR | DELETE | ARCHIVE | MOVE | TAG
    ;

email_reference
    : THIS EMAILS
    | THESE EMAILS
    | EMAILS
    | ALL EMAILS
    | UNREAD EMAILS
    | THE EMAIL
    | THE EMAILS
    ;

match_clause
    : FROM word_or_phrase
    | ABOUT word_or_phrase
    | WITH ATTACHMENTS
    ;

to_clause
    : TO word_or_phrase
    ;

// CREATE RULE
create_rule_cmd
    : (CREATE | ADD) A? RULE COLON? if_clause THEN action_verb_text
    ;

if_clause: IF condition_text;
action_verb_text: WORD (WORD)*;
condition_text: WORD (WORD)*;

// HELP
help_cmd: HELP | (WHAT CAN YOU DO);

// STATUS
status_cmd: (WHAT RULES | STATUS | SHOW STATS);

// Lexer Rules
SHOW            : 'show';
FIND            : 'find';
LIST            : 'list';
GET             : 'get';
ME              : 'me';
MY              : 'my';
THIS            : 'this';
THESE           : 'these';
ALL             : 'all';
EMAILS          : 'emails' | 'email';
UNREAD          : 'unread' | 'new';
READ            : 'read';
FROM            : 'from';
ABOUT           : 'about' | 'regarding' | 'concerning';
IN              : 'in';
THE             : 'the';
LAST            : 'last' | 'past';
WITH            : 'with';
ATTACHMENTS     : 'attachments' | 'attachment';

MOVE            : 'move';
DELETE          : 'delete' | 'remove';
TAG             : 'tag' | 'label';
ARCHIVE         : 'archive';
MARK            : 'mark';
STAR            : 'star';

CREATE          : 'create' | 'make';
ADD             : 'add';
A               : 'a' | 'an';
RULE            : 'rule';
RULES           : 'rules';
WORKFLOWS       : 'workflows';
IF              : 'if';
THEN            : 'then';

HELP            : 'help' | '?';
WHAT            : 'what';
CAN             : 'can';
YOU             : 'you';
DO              : 'do';
STATUS          : 'status';
STATS           : 'stats';

MATCHING        : 'matching' | 'like' | 'containing';
TO              : 'to';
COLON           : ':';

number          : NUMBER;
NUMBER          : [0-9]+;
timeUnit        : 'days' | 'hours' | 'weeks' | 'months';

email_or_name   : WORD (AT WORD)? | QUOTED_STRING;
word_or_phrase  : QUOTED_STRING | WORD (WORD)*;

WORD            : [a-zA-Z0-9@._-]+;
QUOTED_STRING   : '"' (~["\r\n])* '"';
AT              : '@';

WS              : [ \t\r\n]+ -> skip;
COMMENT         : '//' ~[\r\n]* -> skip;

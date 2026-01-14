#!/bin/bash

echo "Generating ANTLR parsers..."
mkdir -p src/antlr_gen

# Option 1: Using ANTLR4 CLI (if installed)
if command -v antlr4 &> /dev/null; then
    echo "Using antlr4 CLI..."
    antlr4 -Dlanguage=Python3 -visitor -no-listener -o src/antlr_gen grammar/EmailRules.g4
    antlr4 -Dlanguage=Python3 -visitor -no-listener -o src/antlr_gen grammar/AgentQuery.g4
# Option 2: Using ANTLR JAR
elif [ -f "antlr/antlr-4.13.1-complete.jar" ]; then
    echo "Using antlr JAR..."
    java -jar antlr/antlr-4.13.1-complete.jar -Dlanguage=Python3 -visitor -no-listener -o src/antlr_gen grammar/EmailRules.g4
    java -jar antlr/antlr-4.13.1-complete.jar -Dlanguage=Python3 -visitor -no-listener -o src/antlr_gen grammar/AgentQuery.g4
else
    echo "Error: ANTLR4 not found. Install it first:"
    echo "brew install antlr4 (Mac) or download jar"
    exit 1
fi

echo "✓ Parsers generated in src/antlr_gen/"
ls -la src/antlr_gen/

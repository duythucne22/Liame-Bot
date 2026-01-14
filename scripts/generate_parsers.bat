@echo off
echo Generating ANTLR parsers...

if not exist "src\antlr_gen" mkdir "src\antlr_gen"

WHERE antlr4 >nul 2>nul

IF EXIST "antlr\antlr-4.13.1-complete.jar" (
    echo Using antlr JAR...
    java -jar antlr\antlr-4.13.1-complete.jar -Dlanguage=Python3 -visitor -no-listener -o src/antlr_gen grammar/EmailRules.g4
    java -jar antlr\antlr-4.13.1-complete.jar -Dlanguage=Python3 -visitor -no-listener -o src/antlr_gen grammar/AgentQuery.g4
) ELSE (
    echo Error: ANTLR4 not found. Please install it or place the jar in antlr/ folder.
    exit /b 1
)


echo Parsers generated in src/antlr_gen/
dir src\antlr_gen

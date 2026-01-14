"""
src/app.py - Typer CLI application

Commands:
- validate: Parse and validate rule files
- query: Interactive REPL for email queries
- help: Show help
"""

import typer
from rich.console import Console
from rich.table import Table
from src.parser import parse_rules, parse_query
from src.connector import MockConnector, RealImapConnector
from src.engine import RuleEngine
from src.models import Email
from typing import Optional
import sys
import os
try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass # python-dotenv not installed

app = typer.Typer()
console = Console()


def get_connector(real: bool):
    """Factory to get the appropriate connector."""
    if real:
        try:
            return RealImapConnector()
        except Exception as e:
            console.print(f"[bold red]Failed to connect to IMAP: {e}[/bold red]")
            console.print("[yellow]Falling back to Mock Connector...[/yellow]")
            return MockConnector()
    return MockConnector()


def execute_action(action: str, filters: dict, target: str = None, connector=None):
    """Execute an action on filtered emails."""
    if connector is None:
        connector = get_connector(real=False)
    
    # Get all emails and apply filters
    emails = connector.get_all_emails()
    filtered = []
    
    for email in emails:
        match = True
        if filters.get('unread') and email.folder != 'inbox':
            match = False
        if filters.get('from') and filters['from'].lower() not in email.sender.lower():
            match = False
        if filters.get('about') and filters['about'].lower() not in email.subject.lower():
            match = False
        if filters.get('has_attachment') and not email.has_attachment:
            match = False
            
        if match:
            filtered.append(email)
    
    if not filtered:
        return {"status": "error", "message": "No emails match the criteria"}
    
    # Safety check for destructive actions
    if action in ['delete', 'move'] and len(filtered) > 1:
        console.print(f"[bold yellow]⚠️  This will {action} {len(filtered)} emails.[/bold yellow]")
        confirm = console.input("Are you sure? (y/n): ")
        if confirm.lower() != 'y':
            return {"status": "cancelled", "message": "Action cancelled by user"}
    
    # Create appropriate action based on command
    from src.models import StarAction, DeleteAction, ArchiveAction, MoveAction, TagAction
    
    if action == "star":
        action_obj = StarAction()
        action_name = "starred"
    elif action == "delete":
        action_obj = DeleteAction()
        action_name = "deleted"
    elif action == "archive":
        action_obj = ArchiveAction()
        action_name = "archived"
    elif action == "move" and target:
        action_obj = MoveAction(target)
        action_name = f"moved to {target}"
    elif action == "tag" and target:
        action_obj = TagAction(target)
        action_name = f"tagged with {target}"
    else:
        return {"status": "error", "message": f"Unsupported action: {action}"}
    
    # Execute action on each filtered email
    results = []
    for email in filtered:
        result = action_obj.execute(email, connector)
        results.append(f"✓ {email.subject[:30]}...: {result}")
    
    return {
        "status": "success",
        "message": f"Successfully {action_name} {len(filtered)} email(s)",
        "details": results
    }


@app.command()
def validate(file: str = typer.Argument(..., help="Path to DSL rule file")):
    """Parse and validate a DSL rule file."""
    try:
        with open(file, 'r') as f:
            content = f.read()
        
        console.print(f"[bold cyan]Parsing {file}...[/bold cyan]")
        rules = parse_rules(content)
        
        if rules:
            console.print(f"[bold green]✓ Successfully parsed {len(rules)} rules:[/bold green]")
            for i, rule in enumerate(rules, 1):
                console.print(f"  {i}. {rule}")
        else:
            console.print("[bold red]No valid rules found or parse error.[/bold red]")
            
    except FileNotFoundError:
        console.print(f"[bold red]Error: File '{file}' not found.[/bold red]")
    except Exception as e:
        console.print(f"[bold red]Error: {e}[/bold red]")


@app.command()
def query(real: bool = typer.Option(False, "--real", help="Use real IMAP instead of mock data")):
    """Interactive REPL for email queries."""
    connector = get_connector(real)
    header = '''
   __  _
  / / (_) ____  _ _ ____    ___
 / /  | |/ _` || '_ ` _ \  / _ |
/ /___| | (_| || | | | | ||  __/
\____/|_|\__,_||_| |_| |_| \___|
'''
    console.print(header)
    console.print(f"[bold yellow]📧 Email Agent CLI ({'REAL' if real else 'MOCK'})[/bold yellow]")
    console.print("Type 'help' for commands, 'exit' to quit.")
    
    while True:
        try:
            text = console.input("[bold green]agent>[/bold green] ")
            if not text.strip():
                continue
                
            if text.lower() in ('exit', 'quit'):
                break
                
            result = parse_query(text)
            
            if not result:
                console.print("[red]I didn't understand that. Try 'show emails' or 'help'.[/red]")
                continue
                
            action = result.get('action')
            
            if action == 'help':
                console.print(
                    """
                    [bold blue]🔍 EMAIL AGENT CLI - COMMAND REFERENCE[/bold blue]
                    
                    [bold]Basic Commands:[/bold]
                    • show emails [from "name"] [about "topic"] [unread] [with attachments]
                    • show rules
                    • apply-rules <file.dsl>
                    
                    [bold]Action Commands:[/bold]
                    • star/delete/archive emails [from "name"] [about "topic"]
                    • move emails [from "name"] to "folder"
                    • tag emails [about "topic"] with "label"
                    
                    [bold]Examples:[/bold]
                    • show emails from "boss@company.com" unread
                    • star emails about "urgent" with attachments
                    • move emails from "newsletter@" to "Promotions"
                    
                    [bold yellow]⚠️ Safety:[/bold yellow] Destructive actions (delete/move) require confirmation for bulk operations.
                    
                    [bold]System:[/bold]
                    • exit/quit - Exit the CLI
                    • help - Show this help message
                    """
                )
                
            elif action == 'show':
                filters = result.get('filters', {})
                emails = connector.get_all_emails()
                
                # Apply filters
                filtered = []
                for email in emails:
                    match = True
                    if filters.get('unread') and email.folder != 'inbox': # Simplified unread check
                         match = False # Assuming inbox = unread for mock
                    if filters.get('from') and filters['from'].lower() not in email.sender.lower():
                        match = False
                    if filters.get('about') and filters['about'].lower() not in email.subject.lower():
                        match = False
                        
                    if match:
                        filtered.append(email)
                
                table = Table(title=f"Found {len(filtered)} Emails")
                table.add_column("From", style="cyan")
                table.add_column("Subject", style="magenta")
                table.add_column("Folder", style="green")
                
                for email in filtered:
                    table.add_row(email.sender, email.subject, email.folder)
                    
                console.print(table)
                
            elif action == 'list_rules':
                # Load rules from examples/uni.dsl by default or from EMAIL_RULES_FILE
                rules_file = os.getenv('EMAIL_RULES_FILE', 'examples/uni.dsl')
                try:
                    with open(rules_file, 'r') as f:
                        content = f.read()
                    rules = parse_rules(content)
                    if not rules:
                        console.print(f"[bold yellow]No rules found in {rules_file}.[/bold yellow]")
                    else:
                        console.print(f"[bold cyan]Rules from {rules_file}:[/bold cyan]")
                        for i, rule in enumerate(rules, 1):
                            console.print(f"  {i}. {rule}")
                except FileNotFoundError:
                    console.print(f"[bold red]Rules file not found: {rules_file}[/bold red]")
                except Exception as e:
                    console.print(f"[bold red]Error loading rules: {e}[/bold red]")
            
            elif action in ['star', 'delete', 'archive', 'move', 'tag']:
                # Handle action commands
                filters = result.get('filters', {})
                target = result.get('target')
                exec_result = execute_action(action, filters, target, connector)
                
                if exec_result['status'] == 'success':
                    console.print(f"[bold green]✓ {exec_result['message']}[/bold green]")
                    for detail in exec_result.get('details', []):
                        console.print(f"  {detail}")
                elif exec_result['status'] == 'cancelled':
                    console.print(f"[yellow]{exec_result['message']}[/yellow]")
                else:
                    console.print(f"[bold red]✗ {exec_result['message']}[/bold red]")
                
        except KeyboardInterrupt:
            break
        except Exception as e:
            console.print(f"[red]Error: {e}[/red]")


@app.command()
def chat(real: bool = typer.Option(False, "--real", help="Use real IMAP inbox")):
    """
    Chat-like interface for email management.
    Try: 'Show me unread emails from boss' or 'List my rules'
    """
    connector = get_connector(real)
    header = '''
██╗     ██╗ █████╗ ███╗   ███╗███████╗
██║     ██║██╔══██╗████╗ ████║██╔════╝
██║     ██║███████║██╔████╔██║█████╗
██║     ██║██╔══██║██║╚██╔╝██║██╔══╝
███████╗██║██║  ██║██║ ╚═╝ ██║███████╗
╚══════╝╚═╝╚═╝  ╚═╝╚═╝     ╚═╝╚══════╝
    ██████╗  ██████╗ ████████╗███████╗
    ██╔══██╗██╔═══██╗╚══██╔══╝██╔════╝
    ██████╔╝██║   ██║   ██║   ███████╗
    ██╔══██╗██║   ██║   ██║   ╚════██║
    ██████╔╝╚██████╔╝   ██║   ███████║
    ╚═════╝  ╚═════╝    ╚═╝   ╚══════╝
'''
    console.print(header)
    console.print(f"[bold cyan]Email Assistant ({'REAL' if real else 'MOCK'})[/bold cyan]")
    console.print("I can help you manage your inbox. Try asking me something!")
    
    while True:
        try:
            text = console.input("[bold cyan]You:[/bold cyan] ")
            if not text.strip():
                continue
                
            if text.lower() in ('exit', 'quit', 'bye'):
                console.print("[bold cyan]Assistant:[/bold cyan] Goodbye! 👋")
                break
                
            # Parse intent
            result = parse_query(text)
            
            if not result:
                console.print("[bold cyan]Assistant:[/bold cyan] I'm not sure I understand. Could you rephrase that?")
                continue
                
            action = result.get('action')
            
            if action == 'show':
                filters = result.get('filters', {})
                # Fetch emails
                emails = connector.get_all_emails()
                
                # Filter logic (reused)
                filtered = []
                for email in emails:
                    match = True
                    if filters.get('unread') and email.folder != 'inbox':
                         match = False
                    if filters.get('from') and filters['from'].lower() not in email.sender.lower():
                        match = False
                    if filters.get('about') and filters['about'].lower() not in email.subject.lower():
                        match = False
                    if match:
                        filtered.append(email)
                
                if not filtered:
                    console.print("[bold cyan]Assistant:[/bold cyan] I couldn't find any emails matching that description.")
                else:
                    console.print(f"[bold cyan]Assistant:[/bold cyan] I found {len(filtered)} emails for you:")
                    table = Table(show_header=True, header_style="bold magenta")
                    table.add_column("From")
                    table.add_column("Subject")
                    for e in filtered:
                        table.add_row(e.sender, e.subject)
                    console.print(table)
                    
            elif action == 'list_rules':
                console.print("[bold cyan]Assistant:[/bold cyan] Here are your active rules:")
                rules_file = os.getenv('EMAIL_RULES_FILE', 'examples/uni.dsl')
                try:
                    with open(rules_file, 'r') as f:
                        content = f.read()
                    rules = parse_rules(content)
                    if not rules:
                        console.print("[bold yellow]Assistant:[/bold yellow] No rules found.")
                    else:
                        console.print("[bold cyan]Assistant:[/bold cyan] Here are your active rules:")
                        for i, rule in enumerate(rules, 1):
                            console.print(f"  {i}. {rule}")
                except FileNotFoundError:
                    console.print(f"[bold red]Assistant:[/bold red] Rules file not found: {rules_file}")
                except Exception as e:
                    console.print(f"[bold red]Assistant:[/bold red] Error: {e}")
            
            elif action in ['star', 'delete', 'archive', 'move', 'tag']:
                # Handle action commands
                filters = result.get('filters', {})
                target = result.get('target')
                exec_result = execute_action(action, filters, target, connector)
                
                if exec_result['status'] == 'success':
                    console.print(f"[bold cyan]Assistant:[/bold cyan] {exec_result['message']}")
                    for detail in exec_result.get('details', []):
                        console.print(f"  {detail}")
                elif exec_result['status'] == 'cancelled':
                    console.print(f"[bold cyan]Assistant:[/bold cyan] {exec_result['message']}")
                else:
                    console.print(f"[bold cyan]Assistant:[/bold cyan] I couldn't complete that action: {exec_result['message']}")
                
            elif action == 'help':
                console.print("[bold cyan]Assistant:[/bold cyan] I'm here to help you manage your emails! Here's what I can do:")
                console.print("\n[bold]📧 Finding Emails:[/bold]")
                console.print("• Show me my unread emails")
                console.print("• Show emails from my boss")
                console.print("• Find emails about project deadlines")
                
                console.print("\n[bold]✨ Email Actions:[/bold]")
                console.print("• Star important emails from my manager")
                console.print("• Delete old newsletters")
                console.print("• Move promotional emails to a folder")
                console.print("• Tag emails with custom labels")
                
                console.print("\n[bold]📋 Rules & Automation:[/bold]")
                console.print("• Show me my current rules")
                console.print("• Apply rules to organize my inbox")
                
                console.print("\n[bold]💡 Tips:[/bold]")
                console.print("• I'll always ask for confirmation before deleting or moving multiple emails")
                console.print("• Try natural phrases like 'Can you clean up my inbox?'")
                console.print("• Type 'exit' when you're done chatting")
                
                console.print("\n[bold cyan]Assistant:[/bold cyan] What would you like to do today?")
                console.print("- I will ask for confirmation before destructive actions affecting multiple emails")
                
            else:
                console.print(f"[bold cyan]Assistant:[/bold cyan] I understood '{action}' but I don't know how to do that yet.")

        except KeyboardInterrupt:
            break
        except Exception as e:
            console.print(f"[red]Error: {e}[/red]")

@app.command()
def apply_rules(file: str = typer.Argument(..., help="Path to DSL rule file")):
    """Apply rules to all emails and show results"""
    try:
        with open(file, 'r') as f:
            content = f.read()
            rules = parse_rules(content)
            connector = get_connector(True)
            engine = RuleEngine(connector)
            engine.add_rules(rules)
            results = engine.apply_all_to_emails(connector.get_all_emails())
        
        if not results:
            console.print("[yellow]No rules applied to any emails[/yellow]")
            return
            
        table = Table(title="Rule Application Results")
        table.add_column("Email Subject", style="cyan")
        table.add_column("Actions Taken", style="green")
        
        for subject, actions in results.items():
            table.add_row(subject, ", ".join(actions))
        
        console.print(table)
        console.print("\n[bold green]✅ All actions completed successfully![/bold green]")
        
    except Exception as e:
        console.print(f"[bold red]ERROR: {str(e)}[/bold red]")
        import traceback
        console.print(f"[red]{traceback.format_exc()}[/red]")

if __name__ == "__main__":
    app()

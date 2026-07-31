from googleapiclient.discovery import build
import base64
from email.utils import parsedate_to_datetime
from rich.console import Console

console = Console()

class GmailService:
    """
    Service for interacting with Gmail API.
    """
    def __init__(self, creds):
        self.service = build('gmail', 'v1', credentials=creds)

    def list_messages(self, max_results=10):
        """
        Fetches emails from inbox.
        """
        try:
            console.print("[cyan]Fetching Gmail messages...[/cyan]")
            results = self.service.users().messages().list(userId='me', maxResults=max_results).execute()
            messages = results.get('messages', [])

            if not messages:
                console.print("[yellow]No messages found.[/yellow]")
                return []

            formatted_messages = []
            for msg in messages:
                msg_detail = self.service.users().messages().get(userId='me', id=msg['id']).execute()
                headers = msg_detail['payload']['headers']
                
                subject = next((h['value'] for h in headers if h['name'] == 'Subject'), '(No Subject)')
                sender = next((h['value'] for h in headers if h['name'] == 'From'), '(Unknown)')
                
                formatted_messages.append({
                    "From": sender,
                    "Subject": subject,
                    "ID": msg['id']
                })
            
            return formatted_messages

        except Exception as e:
            console.print(f"[bold red]Error fetching emails: {e}[bold red]")
            return []

    def send_email(self, recipient, subject, body):
        """
        Sends an email.
        """
        try:
            message = {
                'raw': base64.urlsafe_b64encode(
                    f"To: {recipient}\r\n"
                    f"Subject: {subject}\r\n\r\n"
                    f"{body}".encode("utf-8")
                ).decode("utf-8")
            }
            
            console.print(f"[cyan]Sending email to {recipient}...[/cyan]")
            result = self.service.users().messages().send(userId="me", body=message).execute()
            return result
        except Exception as e:
            console.print(f"[bold red]Error sending email: {e}[/bold red]")
            return None

    def draft_email(self, prompt):
        """Drafts an email using AI based on the user's prompt."""
        from ai.generator import AIGenerator
        console.print(f"[cyan]🧠 AI Drafting Email: '{prompt}'...[/cyan]")
        generator = AIGenerator()
        draft_content = generator.generate_email_draft(prompt)
        
        if draft_content:
            console.print(f"\n[bold green]Draft Ready:[/bold green]")
            console.print(f"[bold]Subject:[/bold] {draft_content.get('subject')}")
            console.print(f"[bold]Body:[/bold]\n{draft_content.get('body')}\n")
            # In a real app, we'd save this to Gmail drafts. For CLI demo, we print it.
            return True
        return False

    def find_emails(self, query):
        """Searches for emails matching a query."""
        try:
            console.print(f"[cyan]Searching emails for: '{query}'...[/cyan]")
            results = self.service.users().messages().list(userId='me', q=query, maxResults=5).execute()
            messages = results.get('messages', [])
            
            if not messages:
                console.print("[yellow]No emails found matching query.[/yellow]")
                return []
                
            formatted = []
            for msg in messages:
                msg_detail = self.service.users().messages().get(userId='me', id=msg['id']).execute()
                headers = msg_detail['payload']['headers']
                subject = next((h['value'] for h in headers if h['name'] == 'Subject'), '(No Subject)')
                sender = next((h['value'] for h in headers if h['name'] == 'From'), '(Unknown)')
                formatted.append({"From": sender, "Subject": subject})
                
            from utils.formatter import Formatter
            Formatter.print_table(f"Search Results: {query}", ["From", "Subject"], [[m["From"], m["Subject"]] for m in formatted])
            return formatted
        except Exception as e:
            console.print(f"[bold red]Error finding emails: {e}[/bold red]")
            return []

    def archive_emails(self, query):
        """Archives emails matching a query."""
        try:
            console.print(f"[cyan]Archiving emails matching: '{query}'...[/cyan]")
            results = self.service.users().messages().list(userId='me', q=query).execute()
            messages = results.get('messages', [])
            
            if not messages:
                console.print("[yellow]No emails found to archive.[/yellow]")
                return False
                
            for msg in messages:
                self.service.users().messages().modify(userId='me', id=msg['id'], body={'removeLabelIds': ['INBOX']}).execute()
            
            console.print(f"[green]Successfully archived {len(messages)} emails.[/green]")
            return True
        except Exception as e:
            console.print(f"[bold red]Error archiving emails: {e}[/bold red]")
            return False

    def reply_to_latest(self, prompt):
        """Replies to the latest unread email."""
        console.print(f"[cyan]🧠 AI Drafting Reply to latest unread email...[/cyan]")
        results = self.list_messages(max_results=1)
        if not results:
            return False
            
        latest = results[0]
        console.print(f"[dim]Replying to: {latest['Subject']} from {latest['From']}[/dim]")
        
        from ai.generator import AIGenerator
        generator = AIGenerator()
        draft_content = generator.generate_email_draft(f"Reply to {latest['From']} about {latest['Subject']}. Details: {prompt}")
        
        if draft_content:
            console.print(f"\n[bold green]Reply Draft Ready:[/bold green]")
            console.print(f"[bold]To:[/bold] {latest['From']}")
            console.print(f"[bold]Subject:[/bold] Re: {latest['Subject']}")
            console.print(f"[bold]Body:[/bold]\n{draft_content.get('body')}\n")
            return True
        return False

import typer, asyncio
from core.cloner import SiteCloner
from auth.consent import CampaignAuthorization

app = typer.Typer(help="Veilith — Authorized Phishing Simulation Platform")

@app.command()
def clone(
    url: str = typer.Argument(..., help="Target URL to clone"),
    campaign_id: str = typer.Option(..., "--id", help="Campaign identifier"),
    auth_token: str = typer.Option(..., "--auth", help="Authorization token"),
    scope: list[str] = typer.Option(..., "--scope", help="Authorized IP scope"),
):
    """Clone a login page for an authorized simulation campaign."""
    try:
        with open("auth_token.txt") as f:
            saved_token = f.read().strip()
        if auth_token != saved_token:
            typer.echo("[BLOCKED] Invalid authorization token.", err=True)
            raise typer.Exit(1)
    except FileNotFoundError:
        typer.echo("[BLOCKED] No auth token found. Run scripts/gen_token.py first.", err=True)
        raise typer.Exit(1)

    typer.echo(f"[+] Authorization confirmed. Cloning {url}...")
    result = asyncio.run(SiteCloner().clone(url, campaign_id))
    typer.echo(f"[+] Cloned successfully → {result['path']}")
    typer.echo(f"[+] Forms detected: {result['forms_detected']}")

if __name__ == "__main__":
    app()

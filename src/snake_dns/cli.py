import typer
from .helpers.query import query_dns


app = typer.Typer(help="A simple DNS server CLI application.", no_args_is_help=True)

app.command()(query_dns)


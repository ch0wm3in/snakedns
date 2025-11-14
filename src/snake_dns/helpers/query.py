import dns.resolver
from rich import print
import typer
from typing_extensions import Annotated
from .recordtypes import RecordType



def query_dns(domain: str, record_type: Annotated[RecordType, typer.Option("--type", "-t", help="Type of DNS record to query")] = RecordType.A) -> None:
    """Query DNS records for a given domain and record type."""
    try:
        resolver = dns.resolver.Resolver()
        resolver.timeout = 10  # Set timeout to 10 seconds
        answers = resolver.resolve(domain, record_type)
        print("\n".join([rdata.to_text() for rdata in answers]))
    except Exception as e:
        print(f"An error occurred: {e}")
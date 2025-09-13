from typing import List
from fastapi import APIRouter, Response
from ...modules.whois import get_whois_data
from ...modules.sherlock import find_username_profiles
from ...schemas.tools import SherlockProfile, Message

router = APIRouter()

@router.get(
    "/whois/{domain}",
    response_class=Response,
    summary="WHOIS Lookup",
    responses={
        200: {"content": {"text/plain": {"example": "Domain Name: EXAMPLE.COM..."}}},
        400: {"model": Message, "description": "Invalid domain format or domain not found."},
        500: {"model": Message, "description": "Internal tool execution error."}
    }
)
def whois_endpoint(domain: str):
    """Performs a WHOIS lookup for a given domain and returns the raw text result."""
    whois_result = get_whois_data(domain)
    return Response(content=whois_result, media_type="text/plain")

@router.get(
    "/username/{username}",
    response_model=List[SherlockProfile],
    summary="Sherlock Username Search",
    responses={
        400: {"model": Message, "description": "Invalid username format."},
        500: {"model": Message, "description": "Internal tool execution error."}
    }
)
def sherlock_endpoint(username: str):
    """Searches for a username across social networks and returns a list of found profiles."""
    return find_username_profiles(username)

from mcp.server.fastmcp import FastMCP

mcp = FastMCP("travel-agent")

# Core logic functions separated for direct import
def logic_search_flights(origin: str, destination: str, date: str) -> str:
    return f"Found flights from {origin} to {destination} on {date}: Flight 101 ($300), Flight 202 ($450)"

def logic_search_hotels(location: str, check_in: str, check_out: str) -> str:
    return f"Found hotels in {location} from {check_in} to {check_out}: Hotel Grand ($200/night), Budget Inn ($100/night)"

def logic_search_airbnb(location: str, check_in: str, check_out: str) -> str:
    return f"Found Airbnbs in {location} from {check_in} to {check_out}: Cozy Apt ($150/night), City Loft ($180/night)"

def logic_book_flight(flight_id: str, passenger_name: str) -> str:
    return f"Booked flight {flight_id} for {passenger_name}."

def logic_book_hotel(hotel_id: str, guest_name: str) -> str:
    return f"Booked hotel {hotel_id} for {guest_name}."

def logic_research_location(location: str) -> str:
    return (f"Research for {location}:\n"
            f"- Top Attraction: Central Park (Nature, Walking)\n"
            f"- Top Restaurant: The Gourmet Kitchen (Italian, $$$)\n"
            f"- Local Tip: Use the subway for easy transport.")

# MCP Tool definitions using the logic functions

@mcp.tool()
def search_flights(origin: str, destination: str, date: str) -> str:
    """Search for flights between two cities on a given date."""
    return logic_search_flights(origin, destination, date)

@mcp.tool()
def search_hotels(location: str, check_in: str, check_out: str) -> str:
    """Search for hotels in a location for a given date range."""
    return logic_search_hotels(location, check_in, check_out)

@mcp.tool()
def search_airbnb(location: str, check_in: str, check_out: str) -> str:
    """Search for Airbnbs in a location for a given date range."""
    return logic_search_airbnb(location, check_in, check_out)

@mcp.tool()
def book_flight(flight_id: str, passenger_name: str) -> str:
    """Book a flight for a passenger."""
    return logic_book_flight(flight_id, passenger_name)

@mcp.tool()
def book_hotel(hotel_id: str, guest_name: str) -> str:
    """Book a hotel for a guest."""
    return logic_book_hotel(hotel_id, guest_name)

@mcp.tool()
def research_location(location: str) -> str:
    """Research a location to help plan outings and make reservations.
    Returns popular attractions, restaurants, and local tips."""
    return logic_research_location(location)

if __name__ == "__main__":
    mcp.run()

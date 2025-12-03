import os
import sys
from typing import Any, Text, Dict, List
from rasa_sdk import Action, Tracker
from rasa_sdk.executor import CollectingDispatcher
from rasa_sdk.events import SlotSet

# Add the project root to sys.path so we can import tools
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from tools.travel_mcp_server import (
    logic_search_flights,
    logic_search_hotels,
    logic_search_airbnb,
    logic_book_flight,
    logic_book_hotel,
    logic_research_location
)

class ActionSearchOptions(Action):
    def name(self) -> Text:
        return "action_search_options"

    def run(self, dispatcher: CollectingDispatcher,
            tracker: Tracker,
            domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:

        destination = tracker.get_slot("destination")
        origin = tracker.get_slot("origin") or "New York" # Default origin if not set
        dates = tracker.get_slot("travel_dates")

        dispatcher.utter_message(text=f"Searching for flights and accommodations in {destination} for {dates}...")

        # Call the actual tool logic
        flight_results = logic_search_flights(origin, destination, dates)
        hotel_results = logic_search_hotels(destination, dates, dates) # Simplified dates
        airbnb_results = logic_search_airbnb(destination, dates, dates)

        message = "Found the following options:\n\n"
        message += f"Flights: {flight_results}\n"
        message += f"Hotels: {hotel_results}\n"
        message += f"Airbnbs: {airbnb_results}\n"

        dispatcher.utter_message(text=message)

        return []

class ActionPresentOptions(Action):
    def name(self) -> Text:
        return "action_present_options"

    def run(self, dispatcher: CollectingDispatcher,
            tracker: Tracker,
            domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:

        # This logic is partly handled in ActionSearchOptions for this simple demo
        dispatcher.utter_message(text="Which option would you like to book? (Note: In this demo, we will proceed to payment directly)")
        return []

class ActionProcessPayment(Action):
    def name(self) -> Text:
        return "action_process_payment"

    def run(self, dispatcher: CollectingDispatcher,
            tracker: Tracker,
            domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:

        cc_number = tracker.get_slot("credit_card_number")

        if not cc_number:
             dispatcher.utter_message(text="Payment failed. Missing credit card details.")
             return []

        # SECURITY WARNING: In a real production environment, you should NEVER store or log
        # raw credit card details. This is a demo only.
        # Use a secure payment gateway tokenization instead.

        # Mock payment processing
        dispatcher.utter_message(text="Processing payment...")
        # import time
        # time.sleep(1)

        return []

class ActionConfirmBooking(Action):
    def name(self) -> Text:
        return "action_confirm_booking"

    def run(self, dispatcher: CollectingDispatcher,
            tracker: Tracker,
            domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:

        dispatcher.utter_message(text="Booking confirmed! Your itinerary has been sent to your email.")
        return []

class ActionResearchLocation(Action):
    def name(self) -> Text:
        return "action_research_location"

    def run(self, dispatcher: CollectingDispatcher,
            tracker: Tracker,
            domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:

        destination = tracker.get_slot("destination")

        # Call the MCP tool logic
        research_results = logic_research_location(destination)

        dispatcher.utter_message(text=research_results)
        return []

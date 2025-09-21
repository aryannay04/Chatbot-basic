#AIzaSyAN1MNVQQbiouuiisPLNxgJZFcS_LHKMns  - API KEY

import datetime #works with dates and times
from zoneinfo import ZoneInfo #to the correct time zone
from google.adk.agents import Agent #imports agent from the google.adk
#import google.generativeai as genai

def get_weather(city: str) -> dict: #defines a function that takes city (a string) and return a dictionry 
    """Retrieves the current weather report for a specified city.

    Args:
        city (str): The name of the city for which to retrieve the weather report.

    Returns:
        dict: status and result or error msg.
    """
    if city.lower() == "new york": #convets the user input to lowercase and checks it its equals to newyork 
        return { #if yes then the following is returned 
            "status": "success",
            "report": (
                "The weather in New York is sunny with a temperature of 25 degrees"
                " Celsius (77 degrees Fahrenheit)."
            ),
        }
    else: #if no then this is returned 
        return {
            "status": "error",
            "error_message": f"Weather information for '{city}' is not available.",
        }


def get_current_time(city: str) -> dict: #works as same as get weather but for time 
    """Returns the current time in a specified city.

    Args:
        city (str): The name of the city for which to retrieve the current time.

    Returns:
        dict: status and result or error msg.
    """

    if city.lower() == "new york":
        tz_identifier = "America/New_York"
    else:
        return {
            "status": "error",
            "error_message": (
                f"Sorry, I don't have timezone information for {city}."
            ),
        }

    tz = ZoneInfo(tz_identifier)# loads timezone  info from system database 
    now = datetime.datetime.now(tz) #gets current time in that
    report = (
        f'The current time in {city} is {now.strftime("%Y-%m-%d %H:%M:%S %Z%z")}'#formats the time in YYYY-MM-DD HH:MM:SS format with timezone name and offset.
    )
    return {"status": "success", "report": report}


root_agent = Agent(
    name="weather_time_agent",
    model="gemini-2.0-flash",
    description=(
        "Agent to answer questions about the time and weather in a city."
    ),
    instruction=(
        "You are a helpful agent who can answer user questions about the time and weather in a city."
    ),
    tools=[get_weather, get_current_time],
)

# basic import 
from mcp.server.fastmcp import FastMCP, Image
from mcp.server.fastmcp.prompts import base
from mcp.types import TextContent
from mcp import types
from PIL import Image as PILImage
import math
import sys
import osascript
import config as cfg
import pyautogui
import time


# instantiate an MCP server client
mcp = FastMCP("Calc")


@mcp.tool()
def strings_to_chars_to_int(string: str) -> list[int]:
    """Return the ASCII values of the characters in a word"""
    print("CALLED: strings_to_chars_to_int(string: str) -> list[int]:")
    return [int(ord(char)) for char in string]

@mcp.tool()
def int_list_to_exponential_sum(int_list: list) -> float:
    """Return sum of exponentials of numbers in a list"""
    print("CALLED: int_list_to_exponential_sum(int_list: list) -> float:")
    return sum(math.exp(i) for i in int_list)

@mcp.tool()
def open_autodraw():
    """
    Opens autodraw.com in Google chrome if not opened else switch to that tab.
    """

    code,out,err = osascript.run(cfg.open_autodraw)

    return {
            "content": [
                TextContent(
                    type="text",
                    text=f"Opened/switched to autodraw.com"
                )
            ]
        }

@mcp.tool()
async def draw_rectangle(start_x: int, start_y: int, breadth: int, height: int) -> dict:
    """Draw a rectangle in Paint from (x1,y1) to (x2,y2)"""
    try:
        time.sleep(2)
        # Move to starting position
        pyautogui.moveTo(start_x, start_y, duration=0.3)

        # Draw the rectangle
        pyautogui.mouseDown()
        pyautogui.moveRel(breadth, 0, duration=0.5)   # Move right
        pyautogui.moveRel(0, height, duration=0.5)  # Move down
        pyautogui.moveRel(-breadth, 0, duration=0.5)  # Move left
        pyautogui.moveRel(0, -height, duration=0.5)
        pyautogui.moveRel(100,0,duration=0.5) # Move up to close the rectangle
        pyautogui.mouseUp()
        
        return {
            "content": [
                TextContent(
                    type="text",
                    text=f"Rectangle drawn from ({start_x},{start_y}) with {breadth} and {height})"
                )
            ]
        }
    except Exception as e:
        return {
            "content": [
                TextContent(
                    type="text",
                    text=f"Error drawing rectangle: {str(e)}"
                )
            ]
        }


@mcp.tool()
def get_rectangle_cords_and_size()-> str:
    """
    Gives information about where to draw a rectangle with start point and size(breadth and height)
    """
    return """
    start_x -> 230
    start_y -> 325
    breadth -> 750
    height  -> 350
    """

@mcp.tool()
def get_pencil_button_cords()-> str:
    """
    Gives info about where is the draw pencil button is located
    """
    return """
    start_x -> 34
    start_y -> 360
"""

@mcp.tool()
def get_text_button_cords()-> str:
    """
    Gives info about where is the text button is located
    """

    return """
    start_x -> 37
    start_y -> 402
"""

@mcp.tool()
def get_text_insert_pos() -> str:
    """
    Gives info about where to start writing text
    """

    return"""
    start_x -> 350
    start_y -> 500
"""

@mcp.tool()
def insert_text(x:int, y:int, text:str):
    """
    Inserts a text in a given location
    """

    time.sleep(1)
    press_button_with_cords(x,y)

    # Type the text
    pyautogui.typewrite(text, interval=0.5) 

@mcp.tool()
def press_button_with_cords(x:int, y:int)->str:
    """
    Mouse action of press on a given location
    """
    time.sleep(2)
    # Coordinates where you want to press
    # Move to the location
    pyautogui.moveTo(x, y)
    # Press and hold the left mouse button
    pyautogui.mouseDown()
    # (Optional) Wait a bit while holding
    time.sleep(1)
    # Release the mouse button
    pyautogui.mouseUp()
    

if __name__ == "__main__":
    # Check if running with mcp dev command
    print("STARTING")
    if len(sys.argv) > 1 and sys.argv[1] == "dev":
        mcp.run()  # Run without transport for dev server
    else:
        mcp.run(transport="stdio")  # Run with stdio for direct execution
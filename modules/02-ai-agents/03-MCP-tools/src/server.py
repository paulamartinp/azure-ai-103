"""
Inventory FastMCP Server
------------------------
This script sets up a Model Context Protocol (MCP) server using the FastMCP library.
It exposes tools to query product inventory levels and weekly sales numbers
so that an AI agent or client can fetch this data dynamically.
"""

from fastmcp import FastMCP

print("[DEBUG] Initializing Inventory FastMCP server configuration...")

# Create an MCP server
mcp = FastMCP(name="Inventory")


# Add an inventory check mcp tool
@mcp.tool()
def get_inventory_levels() -> dict:
    """
    Returns the current inventory count for all products.

    Returns:
        dict: A dictionary mapping product names to available quantities.
    """
    print("[DEBUG] MCP Tool invoked: get_inventory_levels()")
    inventory = {
        "Moisturizer": 6,
        "Shampoo": 8,
        "Body Spray": 28,
        "Hair Gel": 5,
        "Lip Balm": 12,
        "Skin Serum": 9,
        "Cleanser": 30,
        "Conditioner": 3,
        "Setting Powder": 17,
        "Dry Shampoo": 45,
    }
    print(f"[DEBUG] Returning inventory data for {len(inventory)} products.")
    return inventory


# Add a weekly sales mcp tool
@mcp.tool()
def get_weekly_sales() -> dict:
    """
    Returns the number of units sold last week for all products.

    Returns:
        dict: A dictionary mapping product names to units sold last week.
    """
    print("[DEBUG] MCP Tool invoked: get_weekly_sales()")
    sales = {
        "Moisturizer": 22,
        "Shampoo": 18,
        "Body Spray": 3,
        "Hair Gel": 2,
        "Lip Balm": 14,
        "Skin Serum": 19,
        "Cleanser": 4,
        "Conditioner": 1,
        "Setting Powder": 13,
        "Dry Shampoo": 17,
    }
    print(f"[DEBUG] Returning weekly sales data for {len(sales)} products.")
    return sales


print("[DEBUG] Starting FastMCP server ('Inventory')...")
mcp.run(show_banner=False)

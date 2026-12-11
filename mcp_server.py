"""MCP server exposing the RoboDK robot tools (robot_tools.py) over stdio.

Register it in an MCP host (LM Studio, Goose, Claude Code, ...) with:
    command: /path/to/robodk-smoke-test/.venv/bin/python
    args:    ["/path/to/robodk-smoke-test/mcp_server.py"]
RoboDK must be running with the drawing station active.
"""
from mcp.server.mcpserver import MCPServer

import robot_tools as rt

mcp = MCPServer(
    name="robodk",
    instructions=(
        "Controls an ABB robot in a RoboDK simulation with a two-finger Picker and a pen. "
        "Call list_station first to see the boxes, their colours and positions. "
        "Positions are in mm on the plate. If a tool returns 'Refused', nothing moved: "
        "fix the request or report the reason to the user instead of retrying the same call."
    ),
)


def _run(fn, *args, **kwargs) -> str:
    try:
        return fn(*args, **kwargs)
    except rt.ToolRefused as err:
        return f"Refused: {err}"
    except Exception as err:  # RoboDK errors, lost connection, ...
        return f"Error: {type(err).__name__}: {err}"


@mcp.tool()
def list_station() -> str:
    """Describe the station: robot, simulation speed and every box on the plate
    (name, colour, position in mm, stacking). Read-only. Call this first."""
    return _run(rt.list_station)


@mcp.tool()
def pick_place(box: str, x: float, y: float) -> str:
    """Pick one box (e.g. "Box 3") and place it on the plate at (x, y) mm.
    Plate: x 60..940, y 60..1940. The box must have nothing on top."""
    return _run(rt.pick_place, box, x, y)


@mcp.tool()
def stack(base: str, boxes: list[str]) -> str:
    """Stack the listed boxes, in the given order, on top of the base box.
    Example: base="Box 1", boxes=["Box 2", "Box 3"]. Max tower height 650 mm."""
    return _run(rt.stack, base, boxes)


@mcp.tool()
def add_boxes(count: int = 10, seed: int | None = None) -> str:
    """Replace the numbered boxes with `count` (1-15) new 50 mm boxes in different colours
    at random spots on the plate. Use the same seed to get the same layout again."""
    return _run(rt.add_boxes, count, seed)


@mcp.tool()
def draw_svg(file: str = "") -> str:
    """Draw an SVG image on the plate with the pen (clears the previous drawing).
    file: local .svg path or https URL ending in .svg; empty draws the RoboDK logo."""
    return _run(rt.draw_svg, file)


@mcp.tool()
def move_home() -> str:
    """Move the robot to its home position."""
    return _run(rt.move_home)


@mcp.tool()
def set_speed(factor: float) -> str:
    """Set the simulation speed (0.5 to 5; 1 = real time)."""
    return _run(rt.set_speed, factor)


if __name__ == "__main__":
    mcp.run("stdio")

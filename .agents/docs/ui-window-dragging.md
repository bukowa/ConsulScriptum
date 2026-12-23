# Dragging UI windows

## What the game does when a component is dropped

Any component with the Moveable flag can be dragged. On mouse release the game does this, in order:

1. Asks the component's built-in callback (the second `<s>`, `title2`, in the layout XML) whether it handles the drop itself.
2. Fires the Lua event `ComponentMoved`.
3. If the callback did not say yes, or there is no callback, offers the component to whatever is under the cursor, like a unit card. If nothing takes it, moves it back to where the drag started.

Step 3 runs after `ComponentMoved`, so a position set in that event is overwritten. `ComponentMoved` therefore reports the dropped position even when the window ends up somewhere else.

## Which callback to use

An unknown callback name is ignored without an error, and the window then snaps back.

| Game | Callback | Notes |
|---|---|---|
| Rome II | `ChatBar` | Handles the drop, needs nothing else. Does not exist in Attila and Thrones of Britannia. |
| Attila, Thrones of Britannia | `ResizeDragHandle` | Handles the drop, but is made for resizing. Needs both rules below. |

Rules for `ResizeDragHandle` on a window:

- Set the user properties `min_scale` and `max_scale` to `1`. The callback resizes the component's parent. For a window created on the UI root that is the whole game interface, and the default range is 0.5 to 2.
- Call `SetMoveable(true)` after the component is created. The callback switches to the unit card drag style, where the window jumps under the cursor. `SetMoveable(true)` brings back normal dragging.

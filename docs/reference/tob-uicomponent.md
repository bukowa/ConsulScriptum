---
title: "Total War: Thrones of Britannia UI Modding - UIComponent Lua API"
titleTemplate: false
description: "Total War Saga: Thrones of Britannia UI scripting for modders: every UIComponent method, such as Find, SetState and SetStateText, with arguments, return values and pitfalls."
pageClass: engine-api
outline: [2, 3]
---

# Thrones of Britannia UIComponent Reference {#uicomponent}

An element of the game's interface: a button, a panel, a text. It is available in the campaign, in the main menu and in every battle.

::: warning Reverse-engineered, not official
These descriptions come from reading the game's compiled code, not from Creative Assembly documentation. They can be wrong. Test anything you depend on in game, especially the notes on crashes and edge cases.
:::

To find the name of a component, see [Debugging The UI](../guide/debugging-the-ui).

```lua
-- in the UICreated event, context.component is the root of the interface
local root = UIComponent(context.component)

-- Find() and Parent() return an address: wrap it
local address = root:Find("menu_bar")
if address then
    local menu = UIComponent(address)
    menu:SetVisible(false)
end
```

<div class="api-body">
<div class="api-note"><p class="title">Note</p><ul><li>Pass arguments of the right type. After one wrong argument, e.g. <code>Find(nil)</code> or <code>SetVisible("yes")</code>, the game stops reading arguments, and later <code>UIComponent</code> calls fail too.</li><li><code>UIComponent(nil)</code> gives an empty object: most of its methods do nothing and return nothing.</li></ul></div>
<div class="api-crash"><p><strong>Wrap an address only once.</strong> <code>UIComponent(UIComponent(address))</code> can crash the game.</p></div>
<div class="api-crash"><p><strong>Do not keep these objects for long.</strong> Using one after the game has destroyed the component can crash the game.</p></div>
</div>

<p class="api-group">Finding components</p>
<div class="api-methods names">
<a href="#uicomponent-Address">Address</a>
<a href="#uicomponent-CallbackId">Callback<wbr>Id</a>
<a href="#uicomponent-ChildCount">Child<wbr>Count</a>
<a href="#uicomponent-Find">Find</a>
<a href="#uicomponent-Id">Id</a>
<a href="#uicomponent-Parent">Parent</a>
<a href="#uicomponent-SequentialFind">Sequential<wbr>Find</a>
</div>

<p class="api-group">State and visibility</p>
<div class="api-methods names">
<a href="#uicomponent-CurrentState">Current<wbr>State</a>
<a href="#uicomponent-Highlight">Highlight</a>
<a href="#uicomponent-IsDragged">Is<wbr>Dragged</a>
<a href="#uicomponent-IsInteractive">Is<wbr>Interactive</a>
<a href="#uicomponent-IsMouseOverChildren">Is<wbr>Mouse<wbr>Over<wbr>Children</a>
<a href="#uicomponent-IsMoveable">Is<wbr>Moveable</a>
<a href="#uicomponent-PropagateVisibility">Propagate<wbr>Visibility</a>
<a href="#uicomponent-RestoreUIHeirarchy">Restore<wbr>UIHeirarchy</a>
<a href="#uicomponent-SaveUIHeirarchy">Save<wbr>UIHeirarchy</a>
<a href="#uicomponent-SetDisabled">Set<wbr>Disabled</a>
<a href="#uicomponent-SetInteractive">Set<wbr>Interactive</a>
<a href="#uicomponent-SetMoveable">Set<wbr>Moveable</a>
<a href="#uicomponent-SetState">Set<wbr>State</a>
<a href="#uicomponent-SetVisible">Set<wbr>Visible</a>
<a href="#uicomponent-Visible">Visible</a>
</div>

<p class="api-group">Text and tooltips</p>
<div class="api-methods names">
<a href="#uicomponent-FindPositionIntoCurrentText">Find<wbr>Position<wbr>Into<wbr>Current<wbr>Text</a>
<a href="#uicomponent-FindTextSnapPosition">Find<wbr>Text<wbr>Snap<wbr>Position</a>
<a href="#uicomponent-GetStateText">Get<wbr>State<wbr>Text</a>
<a href="#uicomponent-GetTooltipText">Get<wbr>Tooltip<wbr>Text</a>
<a href="#uicomponent-IsCharPrintable">Is<wbr>Char<wbr>Printable</a>
<a href="#uicomponent-SetStateText">Set<wbr>State<wbr>Text</a>
<a href="#uicomponent-SetTooltipText">Set<wbr>Tooltip<wbr>Text</a>
<a href="#uicomponent-SetTooltipTextWithRLSKey">Set<wbr>Tooltip<wbr>Text<wbr>With<wbr>RLSKey</a>
<a href="#uicomponent-TextDimensions">Text<wbr>Dimensions</a>
<a href="#uicomponent-WidthOfTextLine">Width<wbr>Of<wbr>Text<wbr>Line</a>
</div>

<p class="api-group">Size and position</p>
<div class="api-methods names">
<a href="#uicomponent-Bounds">Bounds</a>
<a href="#uicomponent-Dimensions">Dimensions</a>
<a href="#uicomponent-DockingPoint">Docking<wbr>Point</a>
<a href="#uicomponent-Height">Height</a>
<a href="#uicomponent-Layout">Layout</a>
<a href="#uicomponent-MoveTo">Move<wbr>To</a>
<a href="#uicomponent-Position">Position</a>
<a href="#uicomponent-Resize">Resize</a>
<a href="#uicomponent-SetDockingPoint">Set<wbr>Docking<wbr>Point</a>
<a href="#uicomponent-Width">Width</a>
</div>

<p class="api-group">Colours, opacity and effects</p>
<div class="api-methods names">
<a href="#uicomponent-CurrentAnimationId">Current<wbr>Animation<wbr>Id</a>
<a href="#uicomponent-Opacity">Opacity</a>
<a href="#uicomponent-PopulateTextures">Populate<wbr>Textures</a>
<a href="#uicomponent-PropagateImageColour">Propagate<wbr>Image<wbr>Colour</a>
<a href="#uicomponent-PropagateOpacity">Propagate<wbr>Opacity</a>
<a href="#uicomponent-SetImageColour">Set<wbr>Image<wbr>Colour</a>
<a href="#uicomponent-SetImageRotation">Set<wbr>Image<wbr>Rotation</a>
<a href="#uicomponent-SetOpacity">Set<wbr>Opacity</a>
<a href="#uicomponent-SetStateColours">Set<wbr>State<wbr>Colours</a>
<a href="#uicomponent-ShaderTechniqueGet">Shader<wbr>Technique<wbr>Get</a>
<a href="#uicomponent-ShaderTechniqueSet">Shader<wbr>Technique<wbr>Set</a>
<a href="#uicomponent-ShaderVarsGet">Shader<wbr>Vars<wbr>Get</a>
<a href="#uicomponent-ShaderVarsSet">Shader<wbr>Vars<wbr>Set</a>
<a href="#uicomponent-TextShaderTechniqueSet">Text<wbr>Shader<wbr>Technique<wbr>Set</a>
<a href="#uicomponent-TextShaderVarsGet">Text<wbr>Shader<wbr>Vars<wbr>Get</a>
<a href="#uicomponent-TextShaderVarsSet">Text<wbr>Shader<wbr>Vars<wbr>Set</a>
<a href="#uicomponent-TriggerAnimation">Trigger<wbr>Animation</a>
</div>

<p class="api-group">Clicks, keys and focus</p>
<div class="api-methods names">
<a href="#uicomponent-ClearSound">Clear<wbr>Sound</a>
<a href="#uicomponent-LockPriority">Lock<wbr>Priority</a>
<a href="#uicomponent-Priority">Priority</a>
<a href="#uicomponent-PropagatePriority">Propagate<wbr>Priority</a>
<a href="#uicomponent-SimulateClick">Simulate<wbr>Click</a>
<a href="#uicomponent-SimulateKey">Simulate<wbr>Key</a>
<a href="#uicomponent-SimulateLClick">Simulate<wbr>LClick</a>
<a href="#uicomponent-SimulateMouseMove">Simulate<wbr>Mouse<wbr>Move</a>
<a href="#uicomponent-SimulateMouseOff">Simulate<wbr>Mouse<wbr>Off</a>
<a href="#uicomponent-SimulateMouseOn">Simulate<wbr>Mouse<wbr>On</a>
<a href="#uicomponent-SimulateRClick">Simulate<wbr>RClick</a>
<a href="#uicomponent-StealInputFocus">Steal<wbr>Input<wbr>Focus</a>
<a href="#uicomponent-StealShortcutKey">Steal<wbr>Shortcut<wbr>Key</a>
<a href="#uicomponent-TriggerShortcut">Trigger<wbr>Shortcut</a>
<a href="#uicomponent-UnLockPriority">Un<wbr>Lock<wbr>Priority</a>
</div>

<p class="api-group">Creating and moving components</p>
<div class="api-methods names">
<a href="#uicomponent-Adopt">Adopt</a>
<a href="#uicomponent-AttachCustomControl">Attach<wbr>Custom<wbr>Control</a>
<a href="#uicomponent-CreateComponent">Create<wbr>Component</a>
<a href="#uicomponent-DestroyChildren">Destroy<wbr>Children</a>
<a href="#uicomponent-Divorce">Divorce</a>
<a href="#uicomponent-ReorderChildren">Reorder<wbr>Children</a>
</div>

<p class="api-group">Game code of a component</p>
<div class="api-methods names">
<a href="#uicomponent-GetProperty">Get<wbr>Property</a>
<a href="#uicomponent-HasInterface">Has<wbr>Interface</a>
<a href="#uicomponent-InterfaceFunction">Interface<wbr>Function</a>
<a href="#uicomponent-RunScript">Run<wbr>Script</a>
</div>

<p class="api-group">Methods that do nothing</p>
<div class="api-methods names">
<a href="#uicomponent-CurrentStateUI">Current<wbr>State<wbr>UI</a>
<a href="#uicomponent-ForceEvent">Force<wbr>Event</a>
<a href="#uicomponent-GetStateTextDetails">Get<wbr>State<wbr>Text<wbr>Details</a>
<a href="#uicomponent-GlobalExists">Global<wbr>Exists</a>
<a href="#uicomponent-LuaCall">Lua<wbr>Call</a>
<a href="#uicomponent-SetDragged">Set<wbr>Dragged</a>
<a href="#uicomponent-SetEventCallback">Set<wbr>Event<wbr>Callback</a>
<a href="#uicomponent-SetGlobal">Set<wbr>Global</a>
<a href="#uicomponent-SetProperty">Set<wbr>Property</a>
<a href="#uicomponent-SetStateTextDetails">Set<wbr>State<wbr>Text<wbr>Details</a>
<a href="#uicomponent-SetStateTextXOffset">Set<wbr>State<wbr>Text<wbr>XOffset</a>
</div>

## Finding components {#finding-components}

<p class="api-meta">7 methods · <a href="#uicomponent">back to index</a></p>

<div class="api-method">

### <span class="ignore-header api-recv">uicomponent:</span>Address<span class="ignore-header api-args">()</span> {#uicomponent-Address}

<div class="api-body">
<p>The address of the component, for methods that take one, such as <code>Adopt()</code>.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>userdata</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">uicomponent:</span>CallbackId<span class="ignore-header api-args">()</span> {#uicomponent-CallbackId}

<div class="api-body">
<p>The name of the game code attached to the component.</p>
<table class="api-fields"><tbody><tr><th>Returns</th><td>An empty string if there is none.</td></tr><tr><th>Return type</th><td><em>string</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">uicomponent:</span>ChildCount<span class="ignore-header api-args">()</span> {#uicomponent-ChildCount}

<div class="api-body">
<p>How many direct children the component has.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>integer</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">uicomponent:</span>Find<span class="ignore-header api-args">(target[, assert_on_fail])</span> {#uicomponent-Find}

<div class="api-body">
<p>Finds a component below this one, by name or by position.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>target</strong> (<em>string</em> | <em>integer</em>) – A name, searched at every depth, or the position of a direct child, from 0 to <code>ChildCount() - 1</code>.<br><strong>assert_on_fail</strong> (<em>boolean</em>, optional) – Read, but not used.</td></tr><tr><th>Returns</th><td>The address of the component, or <code>nil</code> if there is none with that name. Wrap it in <code>UIComponent(...)</code> before you call methods on it.</td></tr><tr><th>Return type</th><td><em>userdata</em> | <em>nil</em></td></tr></tbody></table>
<div class="api-crash"><p><strong>A position outside the range is not checked and can crash the game.</strong></p></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">uicomponent:</span>Id<span class="ignore-header api-args">()</span> {#uicomponent-Id}

<div class="api-body">
<p>The name of the component.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>string</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">uicomponent:</span>Parent<span class="ignore-header api-args">([target, assert_on_fail])</span> {#uicomponent-Parent}

<div class="api-body">
<p>The parent of the component, or one further up.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>target</strong> (<em>string</em> | <em>integer</em>, optional) – The name of the ancestor to look for, or how many levels to go up.<br><strong>assert_on_fail</strong> (<em>boolean</em>, optional) – Read, but not used.</td></tr><tr><th>Returns</th><td>The address of the component, or <code>nil</code> if there is none. Wrap it in <code>UIComponent(...)</code> before you call methods on it.</td></tr><tr><th>Return type</th><td><em>userdata</em> | <em>nil</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">uicomponent:</span>SequentialFind<span class="ignore-header api-args">(...)</span> {#uicomponent-SequentialFind}

<div class="api-body">
<p>Walks down the tree: finds the first target below this component, the next one below that, and so on.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>...</strong> (<em>string</em> | <em>integer</em>) – Names, or positions of direct children counted from 0.</td></tr><tr><th>Returns</th><td>The last component found, already wrapped.</td></tr><tr><th>Return type</th><td><a href="#uicomponent"><em>UIComponent</em></a></td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Raises a Lua error when a step finds nothing: "Sequential find failed at step 2". Use <code>Find()</code> when the component may be missing.</li></ul></div>
</div>

</div>

## State and visibility {#state-and-visibility}

<p class="api-meta">15 methods · <a href="#uicomponent">back to index</a></p>

<div class="api-method">

### <span class="ignore-header api-recv">uicomponent:</span>CurrentState<span class="ignore-header api-args">()</span> {#uicomponent-CurrentState}

<div class="api-body">
<p>The name of the state the component is in, e.g. <code>active</code> or <code>inactive</code>.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>string</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">uicomponent:</span>Highlight<span class="ignore-header api-args">(highlight)</span> {#uicomponent-Highlight}

<div class="api-body">
<p>Turns the highlight of the component on or off.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>highlight</strong> (<em>boolean</em>)</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">uicomponent:</span>IsDragged<span class="ignore-header api-args">()</span> {#uicomponent-IsDragged}

<div class="api-body">
<p>Whether the component is being dragged now.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">uicomponent:</span>IsInteractive<span class="ignore-header api-args">()</span> {#uicomponent-IsInteractive}

<div class="api-body">
<p>Whether the current state of the component reacts to the mouse.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">uicomponent:</span>IsMouseOverChildren<span class="ignore-header api-args">()</span> {#uicomponent-IsMouseOverChildren}

<div class="api-body">
<p>Whether the mouse is over the component or anything below it.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">uicomponent:</span>IsMoveable<span class="ignore-header api-args">()</span> {#uicomponent-IsMoveable}

<div class="api-body">
<p>Whether the player can drag the component.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">uicomponent:</span>PropagateVisibility<span class="ignore-header api-args">(visible)</span> {#uicomponent-PropagateVisibility}

<div class="api-body">
<p>Shows or hides the component and everything below it.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>visible</strong> (<em>boolean</em>)</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Children that the game keeps hidden are shown as well.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">uicomponent:</span>RestoreUIHeirarchy<span class="ignore-header api-args">(saved)</span> {#uicomponent-RestoreUIHeirarchy}

<div class="api-body">
<p>Puts the component and everything below it back into the states saved by <code>SaveUIHeirarchy()</code>. The name is misspelled in the game.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>saved</strong> (<em>table</em>) – What <code>SaveUIHeirarchy()</code> returned.</td></tr><tr><th>Returns</th><td>The components that were taken away, by name: <code>Component</code>, <code>Parent</code> (addresses) and <code>Index</code>.</td></tr><tr><th>Return type</th><td><em>table</em></td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Components that are not in the saved table are disabled and taken away from their parent.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">uicomponent:</span>SaveUIHeirarchy<span class="ignore-header api-args">()</span> {#uicomponent-SaveUIHeirarchy}

<div class="api-body">
<p>Saves the names and states of the component and everything below it. The name is misspelled in the game.</p>
<table class="api-fields"><tbody><tr><th>Returns</th><td><code>Id</code>, <code>CurrentState</code> and <code>Children</code>, a table of the same kind for each child, by name.</td></tr><tr><th>Return type</th><td><em>table</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">uicomponent:</span>SetDisabled<span class="ignore-header api-args">(disabled)</span> {#uicomponent-SetDisabled}

<div class="api-body">
<p>Disables or enables the component in all its states. A disabled component cannot be clicked.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>disabled</strong> (<em>boolean</em>)</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">uicomponent:</span>SetInteractive<span class="ignore-header api-args">(interactive)</span> {#uicomponent-SetInteractive}

<div class="api-body">
<p>Makes the component react to the mouse, or not, in all its states.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>interactive</strong> (<em>boolean</em>)</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">uicomponent:</span>SetMoveable<span class="ignore-header api-args">(moveable)</span> {#uicomponent-SetMoveable}

<div class="api-body">
<p>Lets the player drag the component, or not.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>moveable</strong> (<em>boolean</em>)</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">uicomponent:</span>SetState<span class="ignore-header api-args">(state[, allow_callback])</span> {#uicomponent-SetState}

<div class="api-body">
<p>Switches the component to another state.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>state</strong> (<em>string</em>) – The name of a state this component has.<br><strong>allow_callback</strong> (<em>boolean</em>, optional) – Read, but not used.</td></tr><tr><th>Returns</th><td><code>true</code> if the component is now in that state, <code>false</code> if it has no such state.</td></tr><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">uicomponent:</span>SetVisible<span class="ignore-header api-args">(visible)</span> {#uicomponent-SetVisible}

<div class="api-body">
<p>Shows or hides the component.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>visible</strong> (<em>boolean</em>)</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>The children keep their own setting. <code>PropagateVisibility()</code> changes them too.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">uicomponent:</span>Visible<span class="ignore-header api-args">([recursive])</span> {#uicomponent-Visible}

<div class="api-body">
<p>Whether the component is set to be shown.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>recursive</strong> (<em>boolean</em>, optional) – <code>true</code> also checks every parent. Default <code>false</code>.</td></tr><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Without <code>recursive</code> it can be <code>true</code> for a component you do not see, because a parent is hidden.</li></ul></div>
</div>

</div>

## Text and tooltips {#text-and-tooltips}

<p class="api-meta">10 methods · <a href="#uicomponent">back to index</a></p>

<div class="api-method">

### <span class="ignore-header api-recv">uicomponent:</span>FindPositionIntoCurrentText<span class="ignore-header api-args">(text, x)</span> {#uicomponent-FindPositionIntoCurrentText}

<div class="api-body">
<p>Which letter of a text is at a given place, e.g. under the mouse.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>text</strong> (<em>string</em>) – The text to measure.<br><strong>x</strong> (<em>integer</em>) – Distance from the left edge of the component, in pixels.</td></tr><tr><th>Returns</th><td>Position in the text.</td></tr><tr><th>Return type</th><td><em>integer</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">uicomponent:</span>FindTextSnapPosition<span class="ignore-header api-args">(text, position)</span> {#uicomponent-FindTextSnapPosition}

<div class="api-body">
<p>Where in the component a given letter of a text starts. The reverse of <code>FindPositionIntoCurrentText()</code>.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>text</strong> (<em>string</em>) – The text to measure.<br><strong>position</strong> (<em>integer</em>) – Position in the text.</td></tr><tr><th>Returns</th><td>Distance from the left edge of the component, in pixels.</td></tr><tr><th>Return type</th><td><em>integer</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">uicomponent:</span>GetStateText<span class="ignore-header api-args">()</span> {#uicomponent-GetStateText}

<div class="api-body">
<p>The text of the component and its size.</p>
<table class="api-fields"><tbody><tr><th>Returns</th><td>The text of the current state.<br>Width of the text, in pixels.<br>Height of the text, in pixels.<br>Number of lines.</td></tr><tr><th>Return type</th><td><em>string</em> | <em>integer</em> | <em>integer</em> | <em>integer</em></td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Only the text is returned if the game cannot measure it.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">uicomponent:</span>GetTooltipText<span class="ignore-header api-args">()</span> {#uicomponent-GetTooltipText}

<div class="api-body">
<p>The tooltip of the component.</p>
<table class="api-fields"><tbody><tr><th>Returns</th><td>The tooltip of the current state, or the one shared by all states.</td></tr><tr><th>Return type</th><td><em>string</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">uicomponent:</span>IsCharPrintable<span class="ignore-header api-args">(character)</span> {#uicomponent-IsCharPrintable}

<div class="api-body">
<p>Whether the font of the component has a given character.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>character</strong> (<em>string</em>) – Only the first character is checked.</td></tr><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">uicomponent:</span>SetStateText<span class="ignore-header api-args">(text[, shrink_to_fit, max_lines])</span> {#uicomponent-SetStateText}

<div class="api-body">
<p>Changes the text of the component.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>text</strong> (<em>string</em>) – The text to show.<br><strong>shrink_to_fit</strong> (<em>boolean</em>, optional) – <code>true</code> makes the font smaller until the text fits. <code>false</code> makes the component bigger, if <code>max_lines</code> is above 0.<br><strong>max_lines</strong> (<em>integer</em>, optional) – The most lines the text may take.</td></tr><tr><th>Returns</th><td>Width of the text, in pixels.<br>Height of the text, in pixels.<br>Number of lines.</td></tr><tr><th>Return type</th><td><em>integer</em> | <em>integer</em> | <em>integer</em></td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Changes the text in the current state only.</li><li>Pass one argument or all three. With two, the second is read as <code>max_lines</code>, which is an error.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">uicomponent:</span>SetTooltipText<span class="ignore-header api-args">(text[, all_states])</span> {#uicomponent-SetTooltipText}

<div class="api-body">
<p>Changes the tooltip of the component.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>text</strong> (<em>string</em>) – The text to show.<br><strong>all_states</strong> (<em>boolean</em>, optional) – <code>true</code> sets one tooltip for all states, <code>false</code> only for the current one. Default <code>false</code>.</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">uicomponent:</span>SetTooltipTextWithRLSKey<span class="ignore-header api-args">(key[, all_states])</span> {#uicomponent-SetTooltipTextWithRLSKey}

<div class="api-body">
<p>Changes the tooltip to a text from the <code>random_localisation_strings</code> table.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>key</strong> (<em>string</em>) – Key in <code>random_localisation_strings</code>.<br><strong>all_states</strong> (<em>boolean</em>, optional) – <code>true</code> sets one tooltip for all states, <code>false</code> only for the current one. Default <code>false</code>.</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">uicomponent:</span>TextDimensions<span class="ignore-header api-args">()</span> {#uicomponent-TextDimensions}

<div class="api-body">
<p>The size of the text the component shows.</p>
<table class="api-fields"><tbody><tr><th>Returns</th><td>Width, in pixels.<br>Height, in pixels.<br>Number of lines.</td></tr><tr><th>Return type</th><td><em>integer</em> | <em>integer</em> | <em>integer</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">uicomponent:</span>WidthOfTextLine<span class="ignore-header api-args">(text)</span> {#uicomponent-WidthOfTextLine}

<div class="api-body">
<p>How wide a text would be in the font of this component.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>text</strong> (<em>string</em>) – One line of text.</td></tr><tr><th>Returns</th><td>Pixels.</td></tr><tr><th>Return type</th><td><em>integer</em></td></tr></tbody></table>
</div>

</div>

## Size and position {#size-and-position}

<p class="api-meta">10 methods · <a href="#uicomponent">back to index</a></p>

<div class="api-method">

### <span class="ignore-header api-recv">uicomponent:</span>Bounds<span class="ignore-header api-args">()</span> {#uicomponent-Bounds}

<div class="api-body">
<p>The size of the area taken by the component together with its direct children.</p>
<table class="api-fields"><tbody><tr><th>Returns</th><td>Width, in pixels.<br>Height, in pixels.</td></tr><tr><th>Return type</th><td><em>number</em> | <em>number</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">uicomponent:</span>Dimensions<span class="ignore-header api-args">()</span> {#uicomponent-Dimensions}

<div class="api-body">
<p>The size of the component.</p>
<table class="api-fields"><tbody><tr><th>Returns</th><td>Width, in pixels.<br>Height, in pixels.</td></tr><tr><th>Return type</th><td><em>number</em> | <em>number</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">uicomponent:</span>DockingPoint<span class="ignore-header api-args">()</span> {#uicomponent-DockingPoint}

<div class="api-body">
<p>The side or corner of the parent the component is attached to.</p>
<table class="api-fields"><tbody><tr><th>Returns</th><td>Horizontal: 1 left, 2 right, 3 centre, 0 not attached.<br>Vertical: 4 top, 3 centre, 5 bottom, 0 not attached.</td></tr><tr><th>Return type</th><td><em>integer</em> | <em>integer</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">uicomponent:</span>Height<span class="ignore-header api-args">()</span> {#uicomponent-Height}

<div class="api-body">
<p>The height of the component.</p>
<table class="api-fields"><tbody><tr><th>Returns</th><td>Pixels.</td></tr><tr><th>Return type</th><td><em>number</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">uicomponent:</span>Layout<span class="ignore-header api-args">()</span> {#uicomponent-Layout}

<div class="api-body">
<p>Arranges the children again, e.g. after you added or hid some in a list.</p>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">uicomponent:</span>MoveTo<span class="ignore-header api-args">(x, y)</span> {#uicomponent-MoveTo}

<div class="api-body">
<p>Moves the component to a place on the screen.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>x</strong> (<em>number</em>) – Left edge, in pixels.<br><strong>y</strong> (<em>number</em>) – Top edge, in pixels.</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">uicomponent:</span>Position<span class="ignore-header api-args">()</span> {#uicomponent-Position}

<div class="api-body">
<p>Where the top left corner of the component is on the screen.</p>
<table class="api-fields"><tbody><tr><th>Returns</th><td>x, in pixels.<br>y, in pixels.</td></tr><tr><th>Return type</th><td><em>number</em> | <em>number</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">uicomponent:</span>Resize<span class="ignore-header api-args">(width, height[, resize_children, recalculate_text])</span> {#uicomponent-Resize}

<div class="api-body">
<p>Changes the size of the component.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>width</strong> (<em>number</em>) – Pixels.<br><strong>height</strong> (<em>number</em>) – Pixels.<br><strong>resize_children</strong> (<em>boolean</em>, optional) – Also resize the children. Default <code>true</code>.<br><strong>recalculate_text</strong> (<em>boolean</em>, optional) – Lay the text out again. Default <code>true</code>.</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>The layout file can forbid resizing in one or both directions. That direction then stays as it was.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">uicomponent:</span>SetDockingPoint<span class="ignore-header api-args">(horizontal, vertical)</span> {#uicomponent-SetDockingPoint}

<div class="api-body">
<p>Attaches the component to a side or corner of its parent and moves it there.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>horizontal</strong> (<em>integer</em>) – 1 left, 2 right, 3 centre.<br><strong>vertical</strong> (<em>integer</em>) – 4 top, 3 centre, 5 bottom.</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Other values detach the component.</li><li>The offset from the docking point is reset to 0.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">uicomponent:</span>Width<span class="ignore-header api-args">()</span> {#uicomponent-Width}

<div class="api-body">
<p>The width of the component.</p>
<table class="api-fields"><tbody><tr><th>Returns</th><td>Pixels.</td></tr><tr><th>Return type</th><td><em>number</em></td></tr></tbody></table>
</div>

</div>

## Colours, opacity and effects {#colours-opacity-and-effects}

<p class="api-meta">17 methods · <a href="#uicomponent">back to index</a></p>

<div class="api-method">

### <span class="ignore-header api-recv">uicomponent:</span>CurrentAnimationId<span class="ignore-header api-args">()</span> {#uicomponent-CurrentAnimationId}

<div class="api-body">
<p>The name of the last animation started on the component.</p>
<table class="api-fields"><tbody><tr><th>Returns</th><td>An empty string if there was none.</td></tr><tr><th>Return type</th><td><em>string</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">uicomponent:</span>Opacity<span class="ignore-header api-args">()</span> {#uicomponent-Opacity}

<div class="api-body">
<p>The opacity of the first image of the current state, or of the text if there is no image.</p>
<table class="api-fields"><tbody><tr><th>Returns</th><td>0 (invisible) to 255.</td></tr><tr><th>Return type</th><td><em>integer</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">uicomponent:</span>PopulateTextures<span class="ignore-header api-args">(load)</span> {#uicomponent-PopulateTextures}

<div class="api-body">
<p>Loads or releases the images of the component and everything below it.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>load</strong> (<em>boolean</em>) – <code>true</code> loads them, <code>false</code> releases them.</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>The game does this itself when a component is shown or hidden.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">uicomponent:</span>PropagateImageColour<span class="ignore-header api-args">(red, green, blue, alpha)</span> {#uicomponent-PropagateImageColour}

<div class="api-body">
<p>Tints all images of the component and of everything below it.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>red</strong> (<em>integer</em>) – 0 to 255.<br><strong>green</strong> (<em>integer</em>) – 0 to 255.<br><strong>blue</strong> (<em>integer</em>) – 0 to 255.<br><strong>alpha</strong> (<em>integer</em>) – 0 to 255.</td></tr><tr><th>Returns</th><td>Always <code>true</code>.</td></tr><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>An image never becomes more opaque than its original opacity.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">uicomponent:</span>PropagateOpacity<span class="ignore-header api-args">([all_states, ]opacity)</span> {#uicomponent-PropagateOpacity}

<div class="api-body">
<p>Changes the opacity of the component and everything below it.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>all_states</strong> (<em>boolean</em>, optional) – <code>true</code> changes every state of the component, <code>false</code> only the current one. Default <code>false</code>.<br><strong>opacity</strong> (<em>integer</em>) – 0 (invisible) to 255.</td></tr><tr><th>Returns</th><td>Always <code>true</code>.</td></tr><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>The flag comes first: <code>PropagateOpacity(true, 120)</code>. After the other arguments it is a wrong type, see the note at the top of the page.</li><li>An image never becomes more opaque than its original opacity.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">uicomponent:</span>SetImageColour<span class="ignore-header api-args">([all_images, ]image, red, green, blue, alpha)</span> {#uicomponent-SetImageColour}

<div class="api-body">
<p>Tints an image of the component.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>all_images</strong> (<em>boolean</em>, optional) – <code>true</code> tints every image and ignores <code>image</code>. Default <code>false</code>.<br><strong>image</strong> (<em>integer</em>) – Which image, from 0.<br><strong>red</strong> (<em>integer</em>) – 0 to 255.<br><strong>green</strong> (<em>integer</em>) – 0 to 255.<br><strong>blue</strong> (<em>integer</em>) – 0 to 255.<br><strong>alpha</strong> (<em>integer</em>) – 0 to 255.</td></tr><tr><th>Returns</th><td><code>false</code> if there is no such image.</td></tr><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>The flag comes first: <code>SetImageColour(true, 0, 255, 0, 0, 255)</code>. After the other arguments it is a wrong type, see the note at the top of the page.</li><li>An image never becomes more opaque than its original opacity.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">uicomponent:</span>SetImageRotation<span class="ignore-header api-args">(image, angle[, pivot_x, pivot_y])</span> {#uicomponent-SetImageRotation}

<div class="api-body">
<p>Rotates an image of the component.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>image</strong> (<em>integer</em>) – Which image, from 0. A negative number rotates all of them.<br><strong>angle</strong> (<em>number</em>) – Radians.<br><strong>pivot_x</strong> (<em>number</em>, optional) – The point to rotate around.<br><strong>pivot_y</strong> (<em>number</em>, optional) – The point to rotate around.</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Pass both pivot values or neither.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">uicomponent:</span>SetOpacity<span class="ignore-header api-args">([all_states, ]opacity)</span> {#uicomponent-SetOpacity}

<div class="api-body">
<p>Changes the opacity of the images and text of the component.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>all_states</strong> (<em>boolean</em>, optional) – <code>true</code> changes every state of the component, <code>false</code> only the current one. Default <code>false</code>.<br><strong>opacity</strong> (<em>integer</em>) – 0 (invisible) to 255.</td></tr><tr><th>Returns</th><td>Always <code>true</code>.</td></tr><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>The flag comes first: <code>SetOpacity(true, 120)</code>. After the other arguments it is a wrong type, see the note at the top of the page.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">uicomponent:</span>SetStateColours<span class="ignore-header api-args">(alpha, red, green, blue)</span> {#uicomponent-SetStateColours}

<div class="api-body">
<p>Sets the colour of all images and text of the component, in all its states.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>alpha</strong> (<em>integer</em>) – 0 to 255.<br><strong>red</strong> (<em>integer</em>) – 0 to 255.<br><strong>green</strong> (<em>integer</em>) – 0 to 255.<br><strong>blue</strong> (<em>integer</em>) – 0 to 255.</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Alpha is the first argument here, not the last.</li><li>An image never becomes more opaque than its original opacity.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">uicomponent:</span>ShaderTechniqueGet<span class="ignore-header api-args">()</span> {#uicomponent-ShaderTechniqueGet}

<div class="api-body">
<p>The effect used by the current state of the component.</p>
<table class="api-fields"><tbody><tr><th>Returns</th><td>The number of the effect, not its name.</td></tr><tr><th>Return type</th><td><em>integer</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">uicomponent:</span>ShaderTechniqueSet<span class="ignore-header api-args">(technique[, all_states, include_text])</span> {#uicomponent-ShaderTechniqueSet}

<div class="api-body">
<p>Applies a graphical effect to the component, such as greyscale.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>technique</strong> (<em>string</em> | <em>integer</em>) – Name or number of the effect. Useful names: <code>normal_t0</code> (none), <code>set_greyscale_t0</code>, <code>brighten_t0</code>, <code>red_pulse_t0</code>, <code>red_and_alpha_t0</code>, <code>glow_pulse_t0</code>, <code>drop_shadow_t0</code>, <code>text_outline_t0</code>.<br><strong>all_states</strong> (<em>boolean</em>, optional) – <code>true</code> changes every state of the component, <code>false</code> only the current one. Default <code>false</code>.<br><strong>include_text</strong> (<em>boolean</em>, optional) – Also apply it to the text. Default <code>true</code>.</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>An unknown name removes the effect.</li><li>Given as a number, the effect is never applied to the text.</li><li>Some effects need values, see <code>ShaderVarsSet()</code>.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">uicomponent:</span>ShaderVarsGet<span class="ignore-header api-args">()</span> {#uicomponent-ShaderVarsGet}

<div class="api-body">
<p>The values used by the effect of the component.</p>
<table class="api-fields"><tbody><tr><th>Returns</th><td>Value 1.<br>Value 2.<br>Value 3.<br>Value 4.</td></tr><tr><th>Return type</th><td><em>number</em> | <em>number</em> | <em>number</em> | <em>number</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">uicomponent:</span>ShaderVarsSet<span class="ignore-header api-args">(value1, value2, value3, value4[, all_states, include_text])</span> {#uicomponent-ShaderVarsSet}

<div class="api-body">
<p>Sets the values used by the effect of the component. What they mean depends on the effect.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>value1</strong> (<em>number</em>)<br><strong>value2</strong> (<em>number</em>)<br><strong>value3</strong> (<em>number</em>)<br><strong>value4</strong> (<em>number</em>)<br><strong>all_states</strong> (<em>boolean</em>, optional) – <code>true</code> changes every state of the component, <code>false</code> only the current one. Default <code>false</code>.<br><strong>include_text</strong> (<em>boolean</em>, optional) – Also set them for the text. Default <code>true</code>.</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li><code>set_greyscale_t0</code> takes the amount of grey and the opacity, both 0 to 1. <code>brighten_t0</code> takes the brightness. <code>glow_pulse_t0</code> takes the lowest and highest brightness and the length of a pulse. <code>drop_shadow_t0</code> takes the x and y offset, the opacity from 0 to 1 and the colour (0 black, 1 white). <code>text_outline_t0</code> takes red, green, blue and alpha.</li><li>Always pass four values; <code>nil</code> leaves one as it is. With fewer, they are taken as the last ones.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">uicomponent:</span>TextShaderTechniqueSet<span class="ignore-header api-args">(technique[, all_states])</span> {#uicomponent-TextShaderTechniqueSet}

<div class="api-body">
<p>Applies a graphical effect to the text of the component only.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>technique</strong> (<em>string</em> | <em>integer</em>) – Name or number of the effect. Useful names: <code>normal_t0</code> (none), <code>set_greyscale_t0</code>, <code>brighten_t0</code>, <code>red_pulse_t0</code>, <code>red_and_alpha_t0</code>, <code>glow_pulse_t0</code>, <code>drop_shadow_t0</code>, <code>text_outline_t0</code>.<br><strong>all_states</strong> (<em>boolean</em>, optional) – <code>true</code> changes every state of the component, <code>false</code> only the current one. Default <code>false</code>.</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>An unknown name removes the effect.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">uicomponent:</span>TextShaderVarsGet<span class="ignore-header api-args">()</span> {#uicomponent-TextShaderVarsGet}

<div class="api-body">
<p>The values used by the effect of the text.</p>
<table class="api-fields"><tbody><tr><th>Returns</th><td>Value 1.<br>Value 2.<br>Value 3.<br>Value 4.</td></tr><tr><th>Return type</th><td><em>number</em> | <em>number</em> | <em>number</em> | <em>number</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">uicomponent:</span>TextShaderVarsSet<span class="ignore-header api-args">(value1, value2, value3, value4[, all_states])</span> {#uicomponent-TextShaderVarsSet}

<div class="api-body">
<p>Sets the values used by the effect of the text. See <code>ShaderVarsSet()</code>.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>value1</strong> (<em>number</em>)<br><strong>value2</strong> (<em>number</em>)<br><strong>value3</strong> (<em>number</em>)<br><strong>value4</strong> (<em>number</em>)<br><strong>all_states</strong> (<em>boolean</em>, optional) – <code>true</code> changes every state of the component, <code>false</code> only the current one. Default <code>false</code>.</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Always pass four values; <code>nil</code> leaves one as it is. With fewer, they are taken as the last ones.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">uicomponent:</span>TriggerAnimation<span class="ignore-header api-args">(animation)</span> {#uicomponent-TriggerAnimation}

<div class="api-body">
<p>Starts an animation of the component.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>animation</strong> (<em>string</em>) – The name of an animation this component has.</td></tr><tr><th>Returns</th><td><code>false</code> if it has no such animation or cannot play it now.</td></tr><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
</div>

</div>

## Clicks, keys and focus {#clicks-keys-and-focus}

<p class="api-meta">15 methods · <a href="#uicomponent">back to index</a></p>

<div class="api-method">

### <span class="ignore-header api-recv">uicomponent:</span>ClearSound<span class="ignore-header api-args">()</span> {#uicomponent-ClearSound}

<div class="api-body">
<p>Removes the sounds of the component, such as the click.</p>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">uicomponent:</span>LockPriority<span class="ignore-header api-args">([priority])</span> {#uicomponent-LockPriority}

<div class="api-body">
<p>Blocks clicks on every component with a lower priority, as the game does behind a dialog.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>priority</strong> (<em>integer</em>, optional) – Default: the priority of this component.</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Call <code>UnLockPriority()</code> on the same component when you are done.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">uicomponent:</span>Priority<span class="ignore-header api-args">()</span> {#uicomponent-Priority}

<div class="api-body">
<p>The priority of the component. It matters while a priority lock is on, see <code>LockPriority()</code>.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>integer</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">uicomponent:</span>PropagatePriority<span class="ignore-header api-args">(priority)</span> {#uicomponent-PropagatePriority}

<div class="api-body">
<p>Changes the priority of the component and everything below it.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>priority</strong> (<em>integer</em>)</td></tr><tr><th>Returns</th><td>The priority the component had before.</td></tr><tr><th>Return type</th><td><em>integer</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">uicomponent:</span>SimulateClick<span class="ignore-header api-args">([x, y])</span> {#uicomponent-SimulateClick}

<div class="api-body">
<p>The same as <code>SimulateLClick()</code>.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>x</strong> (<em>number</em>, optional) – Place to click, in pixels from the left edge of the component. Default: the middle.<br><strong>y</strong> (<em>number</em>, optional) – The same from the top edge.</td></tr><tr><th>Returns</th><td>Whether the component, or one below it, took the click.</td></tr><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Pass both <code>x</code> and <code>y</code> or neither.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">uicomponent:</span>SimulateKey<span class="ignore-header api-args">(key)</span> {#uicomponent-SimulateKey}

<div class="api-body">
<p>Presses and releases a key.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>key</strong> (<em>string</em>) – The name of the key, e.g. <code>A</code>, <code>1</code>, <code>F1</code>, <code>ESCAPE</code>, <code>RETURN</code>, <code>SPACE</code>, <code>LSHIFT</code>, <code>NUMPAD1</code>, <code>PAGE_UP</code>.</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>An unknown name does nothing.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">uicomponent:</span>SimulateLClick<span class="ignore-header api-args">([x, y])</span> {#uicomponent-SimulateLClick}

<div class="api-body">
<p>Clicks the component with the left mouse button.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>x</strong> (<em>number</em>, optional) – Place to click, in pixels from the left edge of the component. Default: the middle.<br><strong>y</strong> (<em>number</em>, optional) – The same from the top edge.</td></tr><tr><th>Returns</th><td>Whether the component, or one below it, took the click.</td></tr><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Pass both <code>x</code> and <code>y</code> or neither.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">uicomponent:</span>SimulateMouseMove<span class="ignore-header api-args">(x, y)</span> {#uicomponent-SimulateMouseMove}

<div class="api-body">
<p>Tells the interface that the mouse moved to a place on the screen. The real cursor stays where it is.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>x</strong> (<em>number</em>) – Pixels from the left edge of the screen.<br><strong>y</strong> (<em>number</em>) – Pixels from the top edge of the screen.</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">uicomponent:</span>SimulateMouseOff<span class="ignore-header api-args">()</span> {#uicomponent-SimulateMouseOff}

<div class="api-body">
<p>Tells the component that the mouse left it.</p>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">uicomponent:</span>SimulateMouseOn<span class="ignore-header api-args">()</span> {#uicomponent-SimulateMouseOn}

<div class="api-body">
<p>Makes the game treat this component as the one under the mouse.</p>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">uicomponent:</span>SimulateRClick<span class="ignore-header api-args">([x, y])</span> {#uicomponent-SimulateRClick}

<div class="api-body">
<p>Clicks the component with the right mouse button.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>x</strong> (<em>number</em>, optional) – Place to click, in pixels from the left edge of the component. Default: the middle.<br><strong>y</strong> (<em>number</em>, optional) – The same from the top edge.</td></tr><tr><th>Returns</th><td>Whether the component, or one below it, took the click.</td></tr><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Pass both <code>x</code> and <code>y</code> or neither.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">uicomponent:</span>StealInputFocus<span class="ignore-header api-args">([steal])</span> {#uicomponent-StealInputFocus}

<div class="api-body">
<p>Sends all keyboard input to this component, or stops that.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>steal</strong> (<em>boolean</em>, optional) – <code>true</code> takes the keyboard, <code>false</code> or nothing gives it back.</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">uicomponent:</span>StealShortcutKey<span class="ignore-header api-args">([steal, key])</span> {#uicomponent-StealShortcutKey}

<div class="api-body">
<p>Sends a key to this component instead of its usual shortcut.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>steal</strong> (<em>boolean</em>, optional) – <code>false</code> gives back all keys this component took. Default <code>true</code>.<br><strong>key</strong> (<em>string</em>, optional) – The name of the key, e.g. <code>A</code>, <code>1</code>, <code>F1</code>, <code>ESCAPE</code>, <code>RETURN</code>, <code>SPACE</code>, <code>LSHIFT</code>, <code>NUMPAD1</code>, <code>PAGE_UP</code>. Without it, all keys are taken.</td></tr><tr><th>Returns</th><td><code>false</code> if there is no such key.</td></tr><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">uicomponent:</span>TriggerShortcut<span class="ignore-header api-args">(shortcut)</span> {#uicomponent-TriggerShortcut}

<div class="api-body">
<p>Tells the component that a shortcut was pressed.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>shortcut</strong> (<em>string</em>) – The name of the shortcut, as in <code>default_keys.xml</code>.</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">uicomponent:</span>UnLockPriority<span class="ignore-header api-args">()</span> {#uicomponent-UnLockPriority}

<div class="api-body">
<p>Removes the priority lock set on this component. An earlier lock, if any, applies again.</p>
</div>

</div>

## Creating and moving components {#creating-and-moving-components}

<p class="api-meta">6 methods · <a href="#uicomponent">back to index</a></p>

<div class="api-method">

### <span class="ignore-header api-recv">uicomponent:</span>Adopt<span class="ignore-header api-args">(child[, index])</span> {#uicomponent-Adopt}

<div class="api-body">
<p>Moves a component under this one. It leaves its old parent first.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>child</strong> (<em>userdata</em>) – The address of the component: <code>child:Address()</code>.<br><strong>index</strong> (<em>integer</em>, optional) – Position among the children, from 0. By default it goes last.</td></tr></tbody></table>
<div class="api-crash"><p><strong>Crashes the game when <code>child</code> is <code>nil</code> or an already wrapped component.</strong></p></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">uicomponent:</span>AttachCustomControl<span class="ignore-header api-args">(control)</span> {#uicomponent-AttachCustomControl}

<div class="api-body">
<p>Attaches an internal game object that draws the component.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>control</strong> (<em>userdata</em>) – The internal object.</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>No other method gives you such an object.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">uicomponent:</span>CreateComponent<span class="ignore-header api-args">(name, path)</span> {#uicomponent-CreateComponent}

<div class="api-body">
<p>Creates a component from a layout file, as a child of this one.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>name</strong> (<em>string</em>) – The name of the new component.<br><strong>path</strong> (<em>string</em>) – Path of the layout file, e.g. <code>ui/common ui/tab_completer</code>.</td></tr><tr><th>Returns</th><td>The address of the new component. Nothing if it could not be created. Wrap it in <code>UIComponent(...)</code> before you call methods on it.</td></tr><tr><th>Return type</th><td><em>userdata</em> | <em>nil</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">uicomponent:</span>DestroyChildren<span class="ignore-header api-args">()</span> {#uicomponent-DestroyChildren}

<div class="api-body">
<p>Removes and destroys all children of the component.</p>
<div class="api-crash"><p><strong>Do not use objects of the removed components afterwards: that can crash the game.</strong></p></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">uicomponent:</span>Divorce<span class="ignore-header api-args">(child)</span> {#uicomponent-Divorce}

<div class="api-body">
<p>Takes a child away from this component. It is not destroyed, and another component can <code>Adopt()</code> it.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>child</strong> (<em>userdata</em>) – The address of the child: <code>child:Address()</code>.</td></tr><tr><th>Returns</th><td>The position the child had, from 0.</td></tr><tr><th>Return type</th><td><em>integer</em></td></tr></tbody></table>
<div class="api-crash"><p><strong>Crashes the game when <code>child</code> is <code>nil</code> or an already wrapped component.</strong></p></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">uicomponent:</span>ReorderChildren<span class="ignore-header api-args">(children)</span> {#uicomponent-ReorderChildren}

<div class="api-body">
<p>Changes the order of the children.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>children</strong> (<em>table</em>) – A list of child positions (from 0) or addresses, in the new order. Children you leave out follow at the end.</td></tr><tr><th>Returns</th><td><code>false</code> if the list has more entries than there are children; nothing changes then.</td></tr><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
<div class="api-crash"><p><strong>A position outside the range is not checked and can crash the game.</strong></p></div>
</div>

</div>

## Game code of a component {#game-code-of-a-component}

<p class="api-meta">4 methods · <a href="#uicomponent">back to index</a></p>

<div class="api-method">

### <span class="ignore-header api-recv">uicomponent:</span>GetProperty<span class="ignore-header api-args">(name)</span> {#uicomponent-GetProperty}

<div class="api-body">
<p>Reads a property set for the component in its layout file.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>name</strong> (<em>string</em>) – The name of the property.</td></tr><tr><th>Returns</th><td>An empty string if there is no such property.</td></tr><tr><th>Return type</th><td><em>string</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">uicomponent:</span>HasInterface<span class="ignore-header api-args">()</span> {#uicomponent-HasInterface}

<div class="api-body">
<p>Whether game code is attached to the component. <code>InterfaceFunction()</code> needs it.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">uicomponent:</span>InterfaceFunction<span class="ignore-header api-args">(name, ...)</span> {#uicomponent-InterfaceFunction}

<div class="api-body">
<p>Calls a function of the game code attached to the component.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>name</strong> (<em>string</em>) – The name of the function.<br><strong>...</strong> (<em>any</em>) – Arguments for that function.</td></tr><tr><th>Returns</th><td>Depends on the function.</td></tr><tr><th>Return type</th><td><em>any</em></td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Which functions exist depends on the component. Examples from the game scripts: <code>QuitForScript</code> on the root component, <code>set_objective</code> on the objectives panel.</li><li>Does nothing if no game code is attached.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">uicomponent:</span>RunScript<span class="ignore-header api-args">()</span> {#uicomponent-RunScript}

<div class="api-body">
<p>Puts the component and everything below it back into the default state and runs their start-up code again.</p>
</div>

</div>

## Methods that do nothing {#methods-that-do-nothing}

<p class="api-meta">11 methods · <a href="#uicomponent">back to index</a></p>

<div class="api-method">

### <span class="ignore-header api-recv">uicomponent:</span>CurrentStateUI<span class="ignore-header api-args">()</span> {#uicomponent-CurrentStateUI}

<div class="api-body">
<p>Does nothing.</p>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">uicomponent:</span>ForceEvent<span class="ignore-header api-args">()</span> {#uicomponent-ForceEvent}

<div class="api-body">
<p>Does nothing.</p>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">uicomponent:</span>GetStateTextDetails<span class="ignore-header api-args">()</span> {#uicomponent-GetStateTextDetails}

<div class="api-body">
<p>Does nothing.</p>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">uicomponent:</span>GlobalExists<span class="ignore-header api-args">()</span> {#uicomponent-GlobalExists}

<div class="api-body">
<p>Does nothing.</p>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">uicomponent:</span>LuaCall<span class="ignore-header api-args">()</span> {#uicomponent-LuaCall}

<div class="api-body">
<p>Does nothing.</p>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">uicomponent:</span>SetDragged<span class="ignore-header api-args">()</span> {#uicomponent-SetDragged}

<div class="api-body">
<p>Does nothing: no change is made.</p>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">uicomponent:</span>SetEventCallback<span class="ignore-header api-args">()</span> {#uicomponent-SetEventCallback}

<div class="api-body">
<p>Does nothing: no change is made.</p>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">uicomponent:</span>SetGlobal<span class="ignore-header api-args">()</span> {#uicomponent-SetGlobal}

<div class="api-body">
<p>Does nothing: no change is made.</p>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">uicomponent:</span>SetProperty<span class="ignore-header api-args">()</span> {#uicomponent-SetProperty}

<div class="api-body">
<p>Does nothing: no change is made.</p>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">uicomponent:</span>SetStateTextDetails<span class="ignore-header api-args">()</span> {#uicomponent-SetStateTextDetails}

<div class="api-body">
<p>Does nothing: no change is made.</p>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">uicomponent:</span>SetStateTextXOffset<span class="ignore-header api-args">()</span> {#uicomponent-SetStateTextXOffset}

<div class="api-body">
<p>Does nothing: no change is made.</p>
</div>

</div>


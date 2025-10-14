
import FreeSimpleGUI as SG# (Caps also included)
import todo_functions

# .Text for label
# .InputText with tooltip for input box
# .Button for button (obviously)
# .Window with title and layout (in rows) for one main window holding title, label, textbox and button

label = SG.Text("Type in a todo")
input_box = SG.InputText(tooltip="Enter todo")
add_button = SG.Button("Add")

# window below holds 2 main and  total 4 elements
# layout inside window expects list (can contain anything)
window = SG.Window('My Todo App', layout=[[label], [input_box, add_button]]) # Instance of a window
# double [[ because each list is one single row
window.read() # method displays the window
# Program waits here for user action
# In this case, it closes after pressing any button for example
print("Hey boi")
window.close() # method closes the window if any button is pressed
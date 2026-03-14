import pygame
import pygwidgets
import sys

pygame.init()

# Window setup
WINDOW_WIDTH = 500
WINDOW_HEIGHT = 400
window = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
pygame.display.set_caption('Temperature Converter')

# Colors
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)

# Text input for temperature
tempInput = pygwidgets.InputText(
    window,
    (50, 50),
    '',
    fontSize=24,
    width=200
)

# Radio buttons (without groupID)
toFahrenheit = pygwidgets.TextRadioButton(
    window,
    (50, 120),
    'toF',
    'Convert to Fahrenheit',
    True  # Initial value True
)

toCelsius = pygwidgets.TextRadioButton(
    window,
    (50, 160),
    'toC',
    'Convert to Celsius',
    False  # Initial value False
)

# Convert button
convertButton = pygwidgets.TextButton(
    window,
    (50, 220),
    'Convert'
)

# Restart button
restartButton = pygwidgets.TextButton(
    window,
    (200, 220),
    'Restart'
)

# Output display
outputText = pygwidgets.DisplayText(
    window,
    (50, 300),
    'Result will appear here',
    fontSize=24,
    textColor=BLACK
)

# Conversion function
def doConversion():
    text = tempInput.getValue()
    try:
        temp = float(text)

        if toFahrenheit.getValue():
            result = temp * 9/5 + 32
            outputText.setValue(str(round(result, 2)) + " °F")
        else:
            result = (temp - 32) / (9/5)
            outputText.setValue(str(round(result, 2)) + " °C")

    except:
        outputText.setValue("Invalid input")

# Restart function
def restart():
    tempInput.setValue('')
    outputText.setValue('Result will appear here')
    # Reset radio buttons: Fahrenheit default
    toFahrenheit.setValue(True)
    toCelsius.setValue(False)

# Ensure only one radio button can be selected at a time
def handleRadioButtons():
    if toFahrenheit.getValue():
        toCelsius.setValue(False)
    elif toCelsius.getValue():
        toFahrenheit.setValue(False)

# Main loop
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        # Enter key in input triggers conversion
        if tempInput.handleEvent(event):
            doConversion()

        # Handle radio buttons manually
        if toFahrenheit.handleEvent(event):
            handleRadioButtons()
        if toCelsius.handleEvent(event):
            handleRadioButtons()

        # Convert button triggers conversion
        if convertButton.handleEvent(event):
            doConversion()

        # Restart button clears everything
        if restartButton.handleEvent(event):
            restart()

    # Draw everything
    window.fill(WHITE)

    tempInput.draw()
    toFahrenheit.draw()
    toCelsius.draw()
    convertButton.draw()
    restartButton.draw()
    outputText.draw()

    pygame.display.update()
   

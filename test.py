################################################################
# Add octave-cli.exe to the Windows path:
# C:\Program Files\GNU Octave\Octave-10.2.0\mingw64\bin\
#
# Create a python environment
# >python -m venv octave_env
#
# Activate
# >octave_env\Scripts\activate
#
# Install Oct2Py in python env
# (octave_env)> pip install oct2py
################################################################

import os
from oct2py import Oct2Py
import numpy as np


# Option A: Using raw string (r'...')
octave = r'C:\Program Files\GNU Octave\Octave-10.2.0\mingw64\bin\octave-cli.exe'

# Option B: Using forward slashes
# octave = 'C:/Program Files/GNU Octave/Octave-10.2.0/mingw64/bin/octave-cli.exe'

oc = Oct2Py(executable=octave)

# Test if it works
print(oc.eval('"The bridge is working!"'))

# This redirects Octave's internal output so Python can see it
#oc.eval('disp("Manual Check")', verbose=True)

# This assigns a value to a Python variable
result = oc.eval('5 + 5')

print(result)
# Output: 10.0

# 1. Create a NumPy array in Python
data = np.array([1, 2, 3, 4, 5])

# 2. Pass it to Octave and square it
# We use oc.push to send the variable to Octave's workspace
oc.push('x', data)
oc.eval('y = x.^2;')

# 3. Pull it back to Python
squared_data = oc.pull('y')

print(f"Original: {data}")
print(f"Squared by Octave: {squared_data}")



# List all directories Octave is currently searching
print("Octave Search Path:", oc.eval('path'))

# Check if Octave can find the file by name
existence = oc.eval('exist("octave_function.m")')
print(f"Does Octave see the function? (Expected 2 or 3): {existence}")



#current_dir = os.getcwd()
#oc.addpath(current_dir)
result = oc.octave_function(10, 20)
#print(f"This is the result of calling the m file {result}")

import os
from oct2py import Oct2Py
import numpy as np

# SET THE OCTAVE-CLI.EXE
# Option A: Using raw string (r'...')
octave = r'C:\Program Files\GNU Octave\Octave-10.2.0\mingw64\bin\octave-cli.exe'
oc = Oct2Py(executable=octave)
# Test if it works
print(oc.eval('"The bridge is working!"'))

# THIS DOES NOT WORK
# This redirects Octave's internal output so Python can see it
#oc.eval('disp("Manual Check")', verbose=True)

# GENERAL FUNCTIONALLITY
# ----------------------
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

# CLLAING M FILES
# ---------------

# Set the search path if necessary
#oc.addpath(os.getcwd())

# List all directories Octave is currently searching
print("Octave Search Path:", oc.eval('path'))

# Check if Octave can find the file by name
existence = oc.eval('exist("add_two.m")')
print(f"Does Octave see the function 'add_two.m' (Expected 2 or 3): {int(existence)}")
print(f"This is the result of calling the 'add_two.m'file {oc.add_two(5)}")

existence = oc.eval('exist("octave_fumction.m")')
print(f"Does Octave see the function 'octave_fumction' (Expected 2 or 3): {int(existence)}")
result = oc.octave_function(10, 20)
print(f"This is the result of calling the 'octave_fumction.m' file {result}")



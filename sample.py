################################################################
# https://gemini.google.com/share/0387d329f0d5
# https://oct2py.readthedocs.io/en/latest
# https://github.com/WillRWhite/oct2py
# https://github.com/WillRWhite/Octave
#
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

#Configure the logger to output to your terminal (stdout)
#logging.basicConfig(stream=sys.stdout, level=logging.DEBUG, format='%(levelname)s:%(name)s:%(message)s')

# SET UP THE OCTAVE-CLI.EXE
#octave = r'C:\Program Files\GNU Octave\Octave-10.2.0\mingw64\bin\octave-cli.exe'
# octave = 'C:/Program Files/GNU Octave/Octave-10.2.0/mingw64/bin/octave-cli.exe'
#oc = Oct2Py(executable=octave)

# This is all that is needed if octave-cli.exe is on the path:
oc = Oct2Py()

# Test if it works
print(oc.eval('"The bridge is working!"'))

# THIS DOES NOT WORK (USE OCTAVE LOGS?)
# This redirects Octave's internal output so Python can see it
#oc.eval('disp("Manual Check")', verbose=True)

# GENERAL FUNCTIONALLITY
# ----------------------
# This assigns a value to a Python variable
result = oc.eval('5 + 5')
print(f"The result should be 10: result = {result}")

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

existence = oc.eval('exist("octave_function.m")')
print(f"Does Octave see the function 'octave_function' (Expected 2 or 3): {int(existence)}")
result = oc.octave_function(10, 20)
print(f"This is the result of calling the 'octave_fumction.m' file {result}")



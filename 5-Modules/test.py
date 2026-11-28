# Use karne ke do tareeke (notebook me):

from package.maths import addition
print(addition(2, 3))             # 5



from package import maths
print(maths.addition(2, 3))       # 5



from package.maths import *
from package.subpackages.mult import multiply
print(addition(2, 3))      # 5
print(substraction(4, 3))  # 1
print(multiply(4, 5))      # 20
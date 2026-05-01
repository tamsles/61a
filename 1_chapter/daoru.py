from time import sleep
from torch import *
import my_package.m1
from my_package import m2

sleep(10)

tensor(1)

s = my_package.m1.add(1, 2)
cha = m2.add(1, 2)
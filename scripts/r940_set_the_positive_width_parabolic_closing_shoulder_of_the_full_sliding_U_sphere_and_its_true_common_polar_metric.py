"""Use the broad smooth meridional cap shoulder at every phase, including the fixed reference time."""
import numpy as np
import tube40 as factory
factory.DC=.50
factory.LC=np.pi*factory.RC/2+factory.DC/2
factory.CQ=factory.table(factory.capturn,factory.LC)
factory.b=float(factory.CQ(factory.LC)[1])
factory.H=float(factory.CQ(factory.LC)[0])
from tube40 import *

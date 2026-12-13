"""Joint full-width R876 shell and one R881 ambient coefficient vector across both cores and lips."""
import numpy as np
from scipy.sparse.linalg import LinearOperator,lsmr
import consistent_prefix_mixed_type_system as previous
import rotating_meridian_world_flow as rotation

PositionTangents, JointRotation = rotation.joint_equations(rotation, LinearOperator, lsmr)


class Problem(JointRotation, previous.Problem):
    """Use the joint rotation solve with this meridian model."""

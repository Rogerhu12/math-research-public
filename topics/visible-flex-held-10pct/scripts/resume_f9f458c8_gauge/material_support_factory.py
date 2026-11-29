#!/usr/bin/env python3
"""Parameterize the original planar support by its odd-index sum and its higher coefficients."""
import importlib.util
import math
from pathlib import Path
import sys

import numpy as np
import fixed_metric_mode3_core as reference_module

transfer = Path(__file__).resolve().parents[1] / "resume_transfer"
sys.path.insert(0,str(transfer))
from material_flattened_support_core import MaterialFlattenedSupportCore, parameter_jets

# The portable loader replaces the imported module's class with its selected
# factory. Resolve the physical class from its original file even on a second load.
spec = importlib.util.spec_from_file_location("original_gauge_support_core",reference_module.__file__)
reference = importlib.util.module_from_spec(spec)
spec.loader.exec_module(reference)


def make_factory(settings):
    if float(settings.get("homotopy",0.)) != 0.:
        raise ValueError("The odd-support gauge uses the plain support family")
    design = float(settings["gauge_design"])
    scale = float(settings["q_scale"])
    if not np.isfinite(design) or not np.isfinite(scale) or scale<=0:
        raise ValueError("Expected a finite design gauge and a positive state scale")
    arc = int(settings.get("original_arc_nodes",8192))
    ratio = design/scale

    class GaugeSupport:
        def __init__(self,q,corrections=(),base_mode=3):
            corrections=np.asarray(corrections,dtype=float)
            self.gauge_argument=float(q)
            self.gauge=design*(self.gauge_argument/scale)
            first=self.gauge-math.fsum(corrections[1::2])
            if not 1e-7<first<.124:
                raise FloatingPointError("Physical primary support amplitude left the original positive search domain")
            self.physical=reference.PlanarSupportCore(first,corrections,base_mode,arc)

        def __getattr__(self,name):
            return getattr(self.physical,name)

        def change_columns(self,columns):
            values=np.array(columns,copy=True)
            values[2::2]-=columns[0]
            values[0]*=ratio
            return values

        def parameter_derivatives(self,theta):
            return self.change_columns(self.physical.parameter_derivatives(theta))

        def jet_parameter_derivatives(self,theta):
            return tuple(self.change_columns(a) for a in parameter_jets(self.physical,theta))

        def summary(self):
            record=self.physical.summary()
            record.update(core_kind="plain_planar_support_in_odd_sum_gauge",
                          gauge_design=design,q_scale=scale,gauge_argument=self.gauge_argument,
                          gauge_current=self.gauge,
                          physical_odd_coefficient_sum=math.fsum(self.physical.coefficients[::2]),
                          correction_meaning="physical support coefficients a2 through aM with a1 determined by the odd-index sum")
            return record

    return GaugeSupport

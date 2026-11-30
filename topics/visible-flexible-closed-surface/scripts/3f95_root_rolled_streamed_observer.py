"""Observe every prescribed point, retaining only one time slice of six jets.

The same Grid.evaluate is called on each literal time slice. The resulting
maxima and minima are reduced over all slices. No spatial or time sample is
removed. This is a finite independent observation, not a continuous proof.
"""
import gc
import hashlib
import importlib.util
from pathlib import Path
import resource
import sys


def module(name):
    spec = importlib.util.spec_from_file_location(name, Path(__file__).with_name(name+'.py'))
    result = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(result)
    return result


S = module('3f95_root_rolled_streamed_spacetime')
R = S.R


class TimeSliceGrid(S.DiskGrid):
    def evaluate(self, c, details=False):
        if details:
            raise ValueError('This observer does not supply solver residual arrays.')
        original = self.h, self.T, self.base, self.point_shape
        rows = []
        try:
            for k in range(len(original[0])):
                self.h = original[0][k:k+1]
                self.T = original[1][k:k+1]
                self.base = original[2][k:k+1]
                self.point_shape = self.base.shape[:3]
                row = S.OriginalGrid.evaluate(self, c)
                rows.append(row)
                R.emit('actual-independent-time-slice', slice=k, **row,
                       max_rss_KiB=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
                gc.collect()
        finally:
            self.h, self.T, self.base, self.point_shape = original
        peak = max(rows, key=lambda x:x['peak'])
        curvature = max(rows, key=lambda x:x['K'])
        result = dict(peak=peak['peak'], at=peak['at'], K=curvature['K'],
                      K_at=curvature['K_at'], grid=self.label,
                      actual_points=self.npoints, actual_time_slices=len(rows))
        for key in ('offset', 'diameter_sample'):
            result[key] = max(x[key] for x in rows)
        for key in ('support', 'rho_min', 'minimum_area'):
            result[key] = min(x[key] for x in rows)
        return result


if __name__ == '__main__':
    if '--observe' not in sys.argv:
        raise ValueError('An exact saved field is required.')
    R.B.Grid = TimeSliceGrid
    R.emit('independent-streamed-observer-source',
           source=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
           training_points_removed=False, time_slices_removed=False)
    R.main()

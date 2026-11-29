"""The original safe moment and actual two-end shell on the repaired, independently defined R895 core."""
import safe_moment_five_arc_world as previous
import full_polynomial_material_director as material

control=previous.control
size,lift=previous.size,previous.lift
tc=previous.tc
original=previous.original


class World(previous.World):
    def __init__(self,sp,family,design,z,level=1.):
        super().__init__(sp,family,design,z,level)
        self.donor=material.Director(max(80,round(sp["director_divisions"]*level)))
        self.guide=previous.base.geometry.Guide(self.donor,height=self.height,translated=True)
        self.gc_cache.clear()
        self.gc_reports.clear()
        self.gc_failures.clear()
        self.cache.clear()
        self.cache_words=None

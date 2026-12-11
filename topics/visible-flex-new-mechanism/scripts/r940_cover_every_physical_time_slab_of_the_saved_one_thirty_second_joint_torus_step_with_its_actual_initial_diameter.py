"""Cover every physical time slab of the retained one-thirty-second torus, independently of its sampled metric descent."""
import inspect
from pathlib import Path
import numpy as np
import next_two_physical_world_updates as incoming
import cover_released_conformal as tube


def actual():
    # Run the incoming source's archive checks and integer-world restoration only.
    fn=inspect.getsource(incoming.main)
    fn=fn[:fn.index("    old.seven.CACHE['audit']")]+"""    stage=inspect.getsource(fit.main).split('    seed_details=None')[0]
    stage+="    return K,ts,g['maps'],proof\\n"
    replay={**fit.__dict__,'restore_selected_steps':restore}
    exec(compile(stage,'restore-the-exact-registered-torus-before-building-any-sampled-stations','exec'),replay)
    return replay['main']([old.seven.TAG+str(j).zfill(4) for j in range(1,n+1)],continue_frozen=True)
"""
    namespace=dict(incoming.__dict__)
    exec(compile(fn,'recover-the-matching-two-registered-world-increments','exec'),namespace)
    K,ts,maps,proof=namespace['main']()
    if incoming.fit.digest(K)!='543129787d545947505276c236f9386a8203f2035899bce7922007f98b926e57' or len(K)!=len(ts):
        raise ArithmeticError('wrong recovered continuous world')
    return K,ts,maps,proof


def main():
    tube.actual=actual
    report=tube.report
    def record(o,name,information):
        information['integer_world']='543129787d545947505276c236f9386a8203f2035899bce7922007f98b926e57'
        report(o,'continuous_geometry_of_the_saved_one_thirty_second_joint_physical_torus.json',information)
    tube.report=record
    tube.main()


if __name__=='__main__':main()

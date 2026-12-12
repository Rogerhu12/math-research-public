"""Cover the selected graph world's physical image on every one of its actual time intervals."""
from pathlib import Path
import attained_dyadic_world_continuous_verifier as check
import actual_graph_world as graph


def main():
    p=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    K,tk,den,ep,_,_,D=graph.restore(p)
    check.DEN=den;check.OUT=out
    check.RESULT='continuous_focal_and_double_normal_check_on_the_registered_knot_graph_world.json'
    check.verify(K,tk,ep,graph.RUN,graph.HASH,['registered_physical_knot_path',graph.CHOICE])


if __name__=='__main__':main()

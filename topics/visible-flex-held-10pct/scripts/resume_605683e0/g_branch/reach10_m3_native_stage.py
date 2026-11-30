"""Use the original complete Jacobian and its literal centered additive-delta column."""
import hashlib
import inspect
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SCRIPTS = HERE.parents[1]
sys.path[:0] = [str(SCRIPTS), str(SCRIPTS/'resume_20261128/design')]
import analytic_delta_jac_adapter as adapter
import resume_f9f458c8_gauge_run as owner

def literal_column(cls):
    # V5 has already installed the analytical state and all support-control columns.
    source = inspect.getsource(cls.fun_jac)
    marker = ("step=2e-6*max(.1,self.cfg['delta']+p[0]);plus=p.copy();"
              "minus=p.copy();plus[0]+=step;minus[0]-=step;"
              "PJ[:,0,:]=(self.fun(t,y,plus)-self.fun(t,y,minus))/(2*step);"
              "self.initial(p)")
    if source.count(marker) != 1:
        raise ValueError('Missing complete original centered delta column')
    return dict(method='literal original centered difference', full_original_jacobian=True,
                source_sha256=hashlib.sha256(source.encode()).hexdigest())


if __name__ == '__main__':
    command = json.loads(Path(sys.argv[1]).read_bytes())['command']
    profile = Path(command[command.index('--profile')+1])
    if hashlib.sha256(profile.read_bytes()).hexdigest() != '7f54c415fd4ef49004d437fb5e9431f32794764f811b3cddd1d6ac1877e94720':
        raise ValueError('This entry is for the actual compact 67/20 shoulder')
    adapter.install = literal_column
    owner.main()

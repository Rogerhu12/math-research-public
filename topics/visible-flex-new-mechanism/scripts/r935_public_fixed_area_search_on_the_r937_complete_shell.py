"""Run the R935 area search on the R937 physical shell, two exact open wings and one frozen core tensor."""
import argparse,json
from pathlib import Path
from r935_direct_public_search_on_the_shared_open_wings import public_solver
from r935_two_true_hard_wings_and_one_calibrated_core_metric import World,source_descriptor
from r935_true_core_Gram_and_complete_closed_shell_observations import Observations,snapshot
from r935_common_core_metric_and_entire_r937_geometry_certificate import run


def main():
    p=argparse.ArgumentParser();p.add_argument('--config',required=True,type=Path)
    p.add_argument('--seed-json',type=Path)
    args=p.parse_args();cfg=json.loads(args.config.read_bytes());initial=cfg.get('initial')
    if args.seed_json:
        s=json.loads(args.seed_json.read_bytes())
        initial=s['current']['candidate'] if 'current' in s else s['last']['d']
    public_solver(cfg,cfg['output'],World,Observations,source_descriptor,run,snapshot,initial)


if __name__=='__main__':main()

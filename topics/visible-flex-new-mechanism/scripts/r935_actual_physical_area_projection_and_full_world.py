"""Run the R935 complete physical area projection, all-angle fixed target and final directed aperture on public Actions."""
import argparse,json
from pathlib import Path
from r933_direct_public_whole_annulus_search import public_solver
from r935_area_projected_world_and_calibrated_material import World,source_descriptor
from r935_full_closed_snapshots_and_independent_area import Observations,snapshot
from r935_joint_physical_projection_and_whole_metric_certificate import run


def main():
    p=argparse.ArgumentParser();p.add_argument('--config',required=True,type=Path)
    p.add_argument('--seed-json',type=Path)
    args=p.parse_args();cfg=json.loads(args.config.read_bytes());initial=cfg.get('initial')
    if args.seed_json:
        s=json.loads(args.seed_json.read_bytes())
        initial=s['current']['candidate'] if 'current' in s else s['last']['d']
    public_solver(cfg,cfg['output'],World,Observations,source_descriptor,run,snapshot,initial)


if __name__=='__main__':main()

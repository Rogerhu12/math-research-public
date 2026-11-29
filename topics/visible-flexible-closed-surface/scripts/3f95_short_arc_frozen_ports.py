"""Recover the literal physical ports of a saved whole-gentle or two-cut target."""
import importlib.util
from pathlib import Path
import numpy as np

HERE=Path(__file__).resolve().parent


def module(name):
    spec=importlib.util.spec_from_file_location(name,HERE/(name+".py"))
    obj=importlib.util.module_from_spec(spec);spec.loader.exec_module(obj)
    return obj


def arguments(parser):
    for name in ("endpoint-report","endpoint-cache","parent-report","parent-cache"):
        parser.add_argument("--"+name,type=Path)


def actual(base,manifest,data,packet,rotation,donor,options):
    with np.load(packet,allow_pickle=False) as f:
        if "incoming" not in f:
            p=base.GentlePorts(manifest,data)
            if p.payload_sha!=donor:raise ValueError("Different archived complete donor")
            return base.reg.registered(p,rotation)
        cut=float(f["incoming"])
        representation=str(f["representation"]) if "representation" in f else None
        d=tuple(map(float,f["physical"]));rep_source=str(f["source_sha"])
        src=str(f["incoming_source"])
        endpoint=str(f["receiver_endpoint_sha"]);report=str(f["receiver_endpoint_report_sha"])
    if src!=base.arc.hashfile(HERE/"3f95_short_arc_incoming_cut.py"):
        raise ValueError("Different native incoming-cut field definition")
    inc=module("3f95_short_arc_incoming_cut")
    family=inc.IncomingCuts(manifest,data)
    if family.original.payload_sha!=donor:raise ValueError("Different complete native finite field")
    if endpoint:
        if (options.endpoint_cache is None or options.endpoint_report is None
            or base.arc.hashfile(options.endpoint_cache)!=endpoint or base.arc.hashfile(options.endpoint_report)!=report):
            raise ValueError("Need the exact frozen common-corrected receiving surface")
        common=module("3f95_short_r349_common_receiver")
        common.install(family.original,data,options.endpoint_report,options.endpoint_cache,
                       options.parent_cache,options.parent_report)
    prepared=family.at(cut,rotation)
    if representation is None:return prepared
    component=HERE/"3f95_short_arc_native_homotopy.py"
    native=module(component.stem)
    if representation!=native.DEFINITION or base.arc.hashfile(component)!=rep_source:
        raise ValueError("Different true native interior field definition")
    return native.NativeSegment(prepared,d).at(1.)

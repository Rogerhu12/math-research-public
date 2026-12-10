#!/usr/bin/env python3
"""Historical command tool. Shared slices are half-open, zero-based source lines.

Run normally for the original CLI. To materialize the exact standalone source
in a separate directory: python THIS.py --restore-standalone DIRECTORY.
"""
def _materialize_report_reader():
    import hashlib, pathlib, sys, tempfile
    here = pathlib.Path(__file__).resolve()
    base = here.with_name('launch_frequency_refined_material_envelope_so3_actions.py').read_bytes().decode().splitlines(True)
    src = ''.join(p if isinstance(p,str) else ''.join(base[slice(*p)]) for p in (
        (0, 1),
        '"""Execute current eight-column PCG with unchanged normalized-parent full SOC.\n',
        (2, 3),
        '--print-command is pure stdlib argv preparation, never a field fixture.\n',
        '--install-torch executes the official pinned CPU pip command only in public\n',
        'Actions. The complete actual parent and all history are bound by the driver.\n',
        (7, 9),
        (10, 20),
        "DRIVER_SHA = 'a0e27f36692d565d333b1ef5a207afa425ec0fc9a120164a0df3a3057f3dc743'\n",
        (21, 35),
        "    for name in ('repo', 'parent-bundle', 'parent-report', 'carrier', 'node-report', 'scalar-input', 'outdir'):\n",
        (39, 41),
        (48, 50),
        "    p.add_argument('--reference-cache', type=Path)\n",
        "    p.add_argument('--reference-cache-report', type=Path)\n",
        "    p.add_argument('--eta-start-node', type=int, required=True)\n",
        (50, 66),
        "    p.add_argument('--restoration-interior-margin', type=float, default=1.e-8)\n",
        (66, 67),
        "    p.add_argument('--soc-rounds', type=int, default=8)\n",
        "    p.add_argument('--soc-tau', type=float, default=0.)\n",
        "    p.add_argument('--soc-inward-fraction', type=float, default=.125)\n",
        "    p.add_argument('--soc-feasibility-tolerance', type=float, default=2.e-11)\n",
        (67, 86),
        "    p.add_argument('--scalar-admission-seconds', type=float, default=300.)\n",
        "    p.add_argument('--scalar-integral-tolerance', default='1e-18')\n",
        "    p.add_argument('--scalar-tail-cutoff', default='1/8')\n",
        (119, 122),
        '    if (not 1 <= a.soc_rounds <= 8 or any(not math.isfinite(v) or v < 0\n',
        '            for v in (a.soc_tau, a.soc_inward_fraction, a.soc_feasibility_tolerance))):\n',
        "        raise ValueError('Declare one-to-eight complete SOC rounds and finite nonnegative inward/readback parameters')\n",
        '    if bool(a.reference_cache) != bool(a.reference_cache_report):\n',
        "        raise ValueError('An explicit retained cache needs its actual completed producer report')\n",
        (146, 148),
        (170, 173),
        '            or not 1 <= a.torch_threads <= 4 or a.angles%4 or a.angles < 2048\n',
        (174, 180),
        '                a.inverse_root_tolerance, a.qp_rtol, a.reach_ratio,\n',
        '                a.restoration_interior_margin))):\n',
        (181, 182),
        "    for name in ('repo', 'parent_bundle', 'parent_report', 'carrier', 'node_report',\n",
        (183, 184),
        "                 'reference_cache', 'reference_cache_report'):\n",
        (186, 188),
        (211, 212),
        '    if a.reference_cache_report is not None and a.reference_cache_report not in a.manifest:\n',
        '        # Every supplied actual cache donor also contributes all its permanent locations.\n',
        '        a.manifest.append(a.reference_cache_report)\n',
        (226, 232),
        "    driver = source/'fullclosed_so3_cached_current_pcg_soc.py'\n",
        (233, 238),
        '        if isinstance(value, list):\n',
        (241, 268),
        '    inputs = [args.parent_bundle, args.parent_report, args.carrier, args.node_report,\n',
        '        args.scalar_input, *args.manifest]\n',
        (276, 278),
        '    if args.reference_cache is not None and not args.reference_cache.is_dir():\n',
        '        raise FileNotFoundError(args.reference_cache)\n',
        (284, 292),
        "    record = dict(schema='public-actions-complete-normalized-parent-current-eight-column-PCG-SOC-command-v1',\n",
        (293, 301),
        (315, 316),
        (320, 322),
        '        unit_T_is_final_Fs_claimed=False,\n',
        (337, 338),
        '        restoration_interior_margin=args.restoration_interior_margin,\n',
        '        interior_margin_changes_original_nonlinear_acceptance=False,\n',
        '        reference_cache_directory=None if args.reference_cache is None else str(args.reference_cache),\n',
        '        reference_cache_report=None if args.reference_cache_report is None else str(args.reference_cache_report),\n',
        '        cache_full_identity_and_bytes_verified_by_actual_driver=True,\n',
        '        cache_checksums_claimed_to_exist_in_legacy_report=False,\n',
        '        original_234ac_and_d3f25_methods_unchanged=True,\n',
        '        current_full_QP_eight_column_preconditioner=True,\n',
        '        original_norm_damping_constraints_and_SOC_preserved=True,\n',
        '        preparation_A_and_Astar_costs_are_reported_by_driver=True,\n',
        '        phase_I_uses_original_unpreconditioned_v3=True,\n',
        '        performance_improvement_claimed=False,\n',
        (338, 345),
        '    actual = subprocess.run(command, env=env, cwd=args.repo, check=False)\n',
        '    if actual.returncode:\n',
        '        raise SystemExit(actual.returncode)\n',
        (346, 350),
    )).encode()
    assert len(src) == 11877
    assert hashlib.sha256(src).hexdigest() == '333ea5c5f9c06b434c4f16fcb8e93ec202d7f40decf819c152e26ddcef3257e2'
    if __name__ == '__main__' and sys.argv[1:2] == ['--restore-standalone']:
        if len(sys.argv) != 3:
            raise SystemExit('Supply one output directory')
        root = pathlib.Path(sys.argv[2])
        root.mkdir(parents=True,exist_ok=True)
        with (root / here.name).open('xb') as f:
            f.write(src)
        return
    # Keep the original self-read available also after import.
    hold = tempfile.TemporaryDirectory(prefix='standalone-reader-')
    fpath = pathlib.Path(hold.name) / here.name
    fpath.write_bytes(src)
    globals()['_reader_workspace'] = hold
    globals()['__file__'] = str(fpath)
    exec(compile(src,str(fpath),'exec'),globals())
_materialize_report_reader()

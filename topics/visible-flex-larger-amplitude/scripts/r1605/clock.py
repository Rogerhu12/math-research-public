# Byte-exact historical source shared with the original public workflow.
def _get_original(_caller):
    from pathlib import Path
    import runpy
    helper=Path(_caller).resolve().parents[1]/'restore_embedded_workflow.py'
    return runpy.run_path(str(helper))['recover'](_caller,*('53998cac331ac563c72a2b03e5f9e3f57a54e831', 'larger-6b811939-fourfold-coupled-whole-clock.yml', 48, 292, 10, '6421caf8697d04db82b2130f7949e57593771c109427e9a6e7fb93258e39ef43'))
exec(compile(_get_original(__file__),__file__,'exec'),globals())

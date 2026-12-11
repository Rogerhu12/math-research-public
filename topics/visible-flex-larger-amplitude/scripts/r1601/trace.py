# Byte-exact historical source shared with the original public workflow.
def _get_original(_caller):
    from pathlib import Path
    import runpy
    helper=Path(_caller).resolve().parents[1]/'restore_embedded_workflow.py'
    return runpy.run_path(str(helper))['recover'](_caller,*('53998cac331ac563c72a2b03e5f9e3f57a54e831', 'larger-6b811939-fourfold-trace-outgoing.yml', 48, 297, 10, '23706068ea43b095f3e8741bed29b039b9c13802a2427d37cb07417f30530214'))
exec(compile(_get_original(__file__),__file__,'exec'),globals())

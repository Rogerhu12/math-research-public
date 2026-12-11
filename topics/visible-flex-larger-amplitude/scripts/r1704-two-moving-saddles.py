# Byte-exact historical source shared with the original public workflow.
def _get_original(_caller):
    from pathlib import Path
    import runpy
    helper=Path(_caller).resolve().parents[0]/'restore_embedded_workflow.py'
    return runpy.run_path(str(helper))['recover'](_caller,*('53998cac331ac563c72a2b03e5f9e3f57a54e831', 'larger-6b811939-two-saddle-axial-stroke-with-one-cartesian-film.yml', 48, 167, 10, 'fab4e48017732cbef54ba5c405408220201ddaf3f6c80b19cf951d2f5edb0fbb'))
exec(compile(_get_original(__file__),__file__,'exec'),globals())

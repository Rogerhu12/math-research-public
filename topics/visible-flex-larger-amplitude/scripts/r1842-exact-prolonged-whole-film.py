# Byte-exact historical source shared with the original public workflow.
def _get_original(_caller):
    from pathlib import Path
    import runpy
    helper=Path(_caller).resolve().parents[0]/'restore_embedded_workflow.py'
    return runpy.run_path(str(helper))['recover'](_caller,*('53998cac331ac563c72a2b03e5f9e3f57a54e831', 'larger-6b811939-prolonged-whole-film.yml', 72, 144, 10, 'd066037fb01a8449dbaeb84f8d4a40c54d8425b58240f0955aa2a77b4016f7a5'))
exec(compile(_get_original(__file__),__file__,'exec'),globals())

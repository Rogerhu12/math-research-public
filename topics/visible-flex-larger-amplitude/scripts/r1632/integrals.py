# Byte-exact historical source shared with the original public workflow.
def _get_original(_caller):
    from pathlib import Path
    import runpy
    helper=Path(_caller).resolve().parents[1]/'restore_embedded_workflow.py'
    return runpy.run_path(str(helper))['recover'](_caller,*('53998cac331ac563c72a2b03e5f9e3f57a54e831', 'larger-6b811939-broad-period-inequality.yml', 48, 177, 10, '8ff0b42db2ebcac72c6179793b32d6d7c84db8d07a76516eadc5db74483a6f60'))
exec(compile(_get_original(__file__),__file__,'exec'),globals())

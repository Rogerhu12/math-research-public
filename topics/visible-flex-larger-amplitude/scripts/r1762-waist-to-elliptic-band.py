# Byte-exact historical source shared with the original public workflow.
def _get_original(_caller):
    from pathlib import Path
    import runpy
    helper=Path(_caller).resolve().parents[0]/'restore_embedded_workflow.py'
    return runpy.run_path(str(helper))['recover'](_caller,*('53998cac331ac563c72a2b03e5f9e3f57a54e831', 'larger-6b811939-full-waist-propagation-and-curved-bands.yml', 48, 133, 10, '5bf5a49432cddc7112abf5c4b786613d4a19176b83ffd4659f69cf48e0ee88b9'))
exec(compile(_get_original(__file__),__file__,'exec'),globals())

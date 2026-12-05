"""Finish the actual 0.6 mm 2.5-degree return from its measured index 137 iterate."""
import inspect
from pathlib import Path

import amplitude_actual_H020_H080_return_registered_source_4f20805d as registry
import amplitude_actual_history_mapped_return_search_4f20805d as transport
import amplitude_actual_iteration_cached_history_4f20805d as iteration


def main():
    original=inspect.getsource(transport.attached)
    marker="cached.sha(path)==saved_parent['manifest_sha256']"
    transport.require(original.count(marker)==1,'Different registered source manifest interface')
    scope=dict(transport.attached.__globals__,registered_manifest=registry.registered_manifest)
    code=original.replace(marker,'registered_manifest(path,saved_parent,a.out)')
    exec(compile(code,transport.__file__+'::original_fine_return_manifest','exec'),scope)
    transport.bind(transport.run,attached=scope['attached'])(iteration,__file__)


if __name__=='__main__':
    main()

# Exact historical data copies

The 143 paths listed in the manifest duplicated the bytes of 60 regular files still present in this topic. Their combined redundant size was 259389 bytes. Each retained path is an original file. The manifest records each original path, canonical path, byte count, Git blob SHA-1 and SHA-256. All original scientific producers, parameter obligations and recorded gaps still apply, including the separate 342155-byte Nelder word.

From the repository root, the following command verifies the retained originals and reports which historical aliases are absent. Add `--write` to restore them at their exact original paths. Existing paths must match their recorded bytes. The script uses Python 3.9 or later.

```sh
python topics/visible-flex-larger-amplitude/scripts/20261210-identical-data-copies/restore-identical-copies.py topics/visible-flex-larger-amplitude
```

Each predecessor path and its ordinary file contents were checked against the manifest. A temporary tree containing only the 60 originals was passed to this same restorer. It restored all 143 aliases, and an independent verification pass accepted all 259389 duplicate bytes. The native publication also verifies each original mode, Git object, byte count and SHA-256 before ordinary removal. The manifest has SHA-256 22a7d9c8c147d36d6e719826096524f714c592dc032154d88f735ea77d520d30 and the restorer has SHA-256 41741ac64f2d3f7b7597e8dcb30edd303d690fea1eedad1aa9a182e208510b20.

[All original paths](../scripts/20261210-identical-data-copies/duplicate-byte-map.json) · [Byte-copy restorer](../scripts/20261210-identical-data-copies/restore-identical-copies.py)

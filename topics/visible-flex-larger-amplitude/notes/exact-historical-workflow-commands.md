# Shared literal sources for 8 historical commands

The scripts below execute the exact Python bytes already present in the indicated public workflow. The first source checked is the working copy. The second is the same workflow at the immutable commit 53998cac331ac563c72a2b03e5f9e3f57a54e831. In a sparse checkout include scripts/restore_embedded_workflow.py and the listed workflow, or fetch that one commit. No automatic network operation is added. The helper checks the complete original SHA256 before compiling anything. All original standalone scripts can also be read directly from the same paths at that commit.

All 8 original command bodies have been independently re-extracted and compared byte for byte before sharing. Their original physical definitions, literal constants, commands, budgets, artifacts and results are unchanged. The inventory excludes executable hash pins and consumers by basename in repository producers and workflow files. No scientific calculation is repeated.

| Script | Workflow under .github/workflows | Original bytes | Git blob | SHA256 |
|---|---|---|---|---|
| scripts/r1632/integrals.py | larger-6b811939-broad-period-inequality.yml | 6373 | 23477bcca6466a8c64931c654cd359dea4113b0d | 8ff0b42db2ebcac72c6179793b32d6d7c84db8d07a76516eadc5db74483a6f60 |
| scripts/r1605/clock.py | larger-6b811939-fourfold-coupled-whole-clock.yml | 11637 | 8fb6b492850df212b0a461698c8e5b70c58de5b5 | 6421caf8697d04db82b2130f7949e57593771c109427e9a6e7fb93258e39ef43 |
| scripts/r1601/trace.py | larger-6b811939-fourfold-trace-outgoing.yml | 12009 | 2caf273b5d4544a3de2afb80173ef2f49fab9bc3 | 23706068ea43b095f3e8741bed29b039b9c13802a2427d37cb07417f30530214 |
| scripts/r1762-waist-to-elliptic-band.py | larger-6b811939-full-waist-propagation-and-curved-bands.yml | 5207 | 792d86b62fda8a9a19a671f47d3ab165e4dc1d03 | 5bf5a49432cddc7112abf5c4b786613d4a19176b83ffd4659f69cf48e0ee88b9 |
| scripts/r1850-integral-balanced-whole-film.py | larger-6b811939-integral-balanced-whole-movie.yml | 9280 | 96bd73a47cd736272844a14d9a40b6f5b7771edf | aaae16e4201524618b74f4edbadbe06dd85582eaf0ce99a0baeca9f529f25bc9 |
| scripts/r1842-exact-prolonged-whole-film.py | larger-6b811939-prolonged-whole-film.yml | 6375 | fea9038554770a2e28534b0d1899535ab06fd328 | d066037fb01a8449dbaeb84f8d4a40c54d8425b58240f0955aa2a77b4016f7a5 |
| scripts/r1722-threefold-waist-and-parabolic-poles.py | larger-6b811939-three-reversing-lobes-and-two-parabolic-poles.yml | 8723 | 663ba7f1ff62f2382b409aa657109e0b5ad8a750 | 5fde9fbc2ac3e8f4ec2e6a3721f1a28f7647583551491f6f627294247e50a551 |
| scripts/r1704-two-moving-saddles.py | larger-6b811939-two-saddle-axial-stroke-with-one-cartesian-film.yml | 6925 | 1cf98ba26d1aad438b6034519d1fd5e0560f07ba | fab4e48017732cbef54ba5c405408220201ddaf3f6c80b19cf951d2f5edb0fbb |

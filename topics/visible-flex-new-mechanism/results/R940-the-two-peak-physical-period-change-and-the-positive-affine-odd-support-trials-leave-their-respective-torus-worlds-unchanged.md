# Two physical comparisons on their respective moving tori

## Registered fourth prefix with an accepted late change

Run 48507681644, job 149017616082, restored the accepted late affine field of run 48504768268 and the same static tensor (SHA-256 `2353fd2469e0447f7a060568b11c1a94804e910af6f20f5b3f63ea7bb431edfd`). The run covered all 333 knot periods. The new finite physical proposal used overlapping time profiles with tensor-peak and period rows, including knots 140 and 328. It left both endpoint surfaces and their material registration unchanged.

| Gain | Largest sampled marked period log-ratio | Period at 140 | Period at 328 | Upper registered defect on changed time intervals |
| --- | ---: | ---: | ---: | ---: |
| 1 | .114368371 | .104088947 | .114368371 | .337102651 |
| 1/2 | .114553584 | .106351768 | .111972386 | .336939472 |
| 1/4 | .114785235 | .107531592 | .110812817 | .336857889 |
| 1/8 | .114956851 | .108133367 | .110242878 | .336817100 |
| 1/16 | .115183668 | .108437192 | .109960400 | .336796706 |

All five gains reduced the sampled period maximum. Each exceeded the saved full registered tensor maximum .336776312. No candidate reached the subsequent geometry or directed-new-period stage. The unchanged late parent has directed extrema for the marked period ratio to the initial surface in $[1.11485971837663,1.11488129634915]$ at knot 140 and $[1.11590228519029,1.11592666638004]$ at knot 328. These intervals concern the accepted late parent.

Commit `2941ba1cc25417fe6e4281129de99be4bde8e84f` contains the bound parameter file. Artifact 16388460798 has 3,979 bytes and ZIP SHA-256 `eb8ecdacd2488bb5c4b92a366428e57e0332aff6eb08e3ede3faaaf3ccbe9784`.

## Certified 332-slab full step with its actual initial induced metric

Independent run 48508192714, job 149019366769, restored the full-step world with SHA-256 `eb7f7b728a8820b0d16ac7a28a8aa47087b05d47356af06d8b4ea6f0e2d7e600`. It tested expanding positive world affine maps followed by odd normal supports, with the first surface fixed. The original lower and upper working defects were .476875485 and .946238805. The affine trial gave .476743863 and .946264278. The full odd-support gain raised the lower defect to .495519493 while retaining the upper value .946264278. Every other tested nonzero gain had the same upper value. The original world was retained. Its independent lower and upper defects were .477649354 and .948920272, and its sampled marked-period maximum was .138001132. There was no selected changed world to verify for focal radius. The original full-step continuous tube and displacement certificates remain the geometric references for this input.

Commit `37546ae10e740b151b723b45336b3cd9863563af` selects the source and coefficients. Artifact 16386279984 has 11,347 bytes and ZIP SHA-256 `ed4509304471d13a610f46aef609f8d67d553cd747ea66667289a58d3ee4ab54`.

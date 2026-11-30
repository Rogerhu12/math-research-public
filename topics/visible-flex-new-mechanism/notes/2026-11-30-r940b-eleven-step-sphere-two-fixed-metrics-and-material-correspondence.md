# B11 with two distinct fixed metrics and material correspondence

The public calculation on commit `fb95dd4e6413a77fe0f71ae1766fb6c0b55af4cb` finished on 2026-11-30 at 19:23:01 UTC. Both branches start at the same eleven-update B embedding. Each accepted change below is a spatial change. Neither branch accepted a pure change of material coordinates.

| Fixed metric | New spatial updates | Maximum relative metric error | Sampled diameter used | Maximum sampled curvature times required radius | Maximum signed ball defect | Finite-label lower bound divided by sampled initial diameter |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Original R940B metric | 2 | 0.23934829144988168 | 10.181791560256393 | 0.9081459692909188 | 0.013008556972514684 | 0.0978662794103802 |
| Metric induced once by the physical B11 map at phase zero | 1 | 0.6266258914168357 | 10.242913910879034 | 0.960891476926676 | 0.0028327711546318746 | 0.09624823550271959 |

The table uses the final 104-angle readings. The two accepted original-metric steps and the single accepted induced-metric step cleared the 72-angle rolling checks on replay. The finer readings found a ball violation on both shapes. In the second branch the complete phase-zero map stayed fixed. The original phase-zero shape had a sampled angular generalized-eigenvalue ratio of 1.633477401758565. The branches have separate continuations and separate coefficient vectors.

The displacement calculation uses corresponding material labels, translations and both determinant signs in $O(3)$. The printed summary gives numerical lower bounds for the finite-label rigid minimax problem. The table divides these by a sampled initial diameter; without an enclosing bound for that diameter, this quotient is not a certified lower bound for the continuous ratio $\delta_{\rm mat}/D$. It gives no spatial and temporal covering estimate that would place an upper bound on the continuous displacement. These readings leave $\delta_{\rm mat}\ge 0.3D$ undecided. Both branches report false for exact metric, exact reach and strict image noncongruence verification.

The new exclusive scientific cost is 112832352084 ns. The artifact is `r940b-eleven-frozen-source-and-space-time-and-actual-physical-continuation`, ID `15411849296`, 91329 bytes, SHA-256 `e7df8d0d43cc9d0f613621971c73c3f7559c18bfc244c4c871cf140ca6335e9a`. [Public run and scientific job](https://github.com/Rogerhu12/math-research-public/actions/runs/46494160368/job/142114410235)

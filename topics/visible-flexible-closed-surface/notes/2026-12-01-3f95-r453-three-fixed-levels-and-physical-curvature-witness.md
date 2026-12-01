# A strict fixed-metric decrease and an excluded normal radius on the 48-span R453 successor

Seven actual fixed-target updates on three successively larger physical spaces led to the complete position `a725a0137ece55a9b597559a8e6981e047fcd8883b42843dd5376cd6777e2d98`. Its relative Gram error over every material point and phase is at most $.0038869518206079$, strictly below the original R453 point lower bound $.0039060547805734$. The same field has a directed curvature witness $|\kappa|>2.75003448298659$. Consequently its two-sided reach cannot attain the requested radius $.367$.

## The three physical refinements

[Run 46630233377, job 142582515695](https://github.com/Rogerhu12/math-research-public/actions/runs/46630233377/job/142582515695) checked out `b53d474ec5dff384e55b02145ddfa7739e91d244`, reproduced the three discovery steps of R453 and froze that actual initial first form. The complete reference throughout the seven subsequent accepted steps was `03bc2d7ef056acbce66da6d86b30b187797835bc23e1ea6def54d9b08f6e43b8`. The parent correction archive was `bdd15e2baa605206c9b9285f0998a571ae6bbe490cdd6821b4118987f5634e90` on the same R452 native surface. The tensor bases use Cartesian components, periodic meridian quintics, angular Fourier modes and Legendre time modes. Each successor starts by prolonging the prior fixed correction. The complete position includes both the discovery and fixed corrections.

| Radial spans / angular modes / time degree | True fixed steps | Complete field | Fixed archive | Independent sampled peak | Directed whole-surface interval |
|---|---:|---|---|---:|---|
| 12 / 9 / 2 | 1 | `802f6d24` | `01c02289` | .00409866747444604 | [.0038607297504444, .0046075627307927] |
| 24 / 13 / 3 | 3 | `d79c99a0` | `e7397896` | .004186340247362305 | [.0036789203178534, .0043938267026473] |
| 48 / 17 / 4 | 3 | `a725a013` | `cb0b8e18` | .0030740461793545425 | [.0027243489941553, .0038869518206079] |

The last finite coefficient archive is `cb0b8e1879a465fc54a1b10c6f20511774033b3585a4b1476a85bea5c0d15568`, containing fixed coefficients `d1c03d726dd264d194f98799f939b5a82460b39b122b2f248b82cf484d0bf03d`. Exact prolongation and addition produce the joint controls `e25492ec32723e263851d82f8205fca881ff7d2655b05741e9ed60cf54c6df1b`. All three complete bounds use the same initial metric and the separate actual physical tensors. The first two bounds include the actual maxima of the remaining radial boxes at the last depth. The 48-span pass reached its requested target over every box. Its four layers paid 1,229, 787, 1,446 and 832 radial rows, summing to 4,294 terminal rows of exact total radial mass eight, with 576 angular nodes and 48 temporal intervals. The relative Gram upper bound at level 48 lies at least $.0000191029599654$ below the original R453 true point lower bound. The intervals do not by themselves establish strict pairwise descent between adjacent refinement levels.

## The geometric test

The 48-span field's own all-orthogonal material displacement lower bound is `23138050747937114933307/125000000000000000000000`. Its whole initial diameter is at most $3.6696273223565011$ from 1,536,000 directed tests. The four distinguished endpoint marks and all six of their chords passed the directed checks conditional on embedding. For example, the identified chord from marks 1 to 4 decreases by more than $.00161867519963$.

The radius-$.367$ tube test visited 78,603,136 cells. The fourth refinement ended with 9,774,011 unresolved subcells, and it provided an actual point on radial piece 5, at
$$
 v=5717/32000,\qquad \phi=4127\pi/6144,\qquad h/H=49/128 .
$$
The directed lower bound on absolute normal curvature there is $2.750034482986595$ as printed by the interval kernel. Any closed $C^2$ embedded realization with two-sided reach $r$ has every principal curvature bounded by $1/r$. This point therefore excludes $.367$ for this very field. The independent floating diameter observation $3.665828022859019$ is useful for locating a candidate diameter witness. Excluding every admissible radius $D_0/10$ by this argument would require a directed lower bound on the actual initial diameter.

The worker returned exit 1 after recording the true tube witness. A complete normal tube or endpoint embedding has not been inferred from the earlier R453 certificate. The all-time Gram calculation, material lower bound, diameter upper bound and point curvature lower bound above retain their own proofs. The 883,885-byte complete UTF-8 job log has SHA-256 `2d5563e7e2fff1c570fd3e0e4ef0cba19b31e5e55e87c74922cc830a90332334`. The fixed Gram consumer has SHA-256 `ebf084b6972b522fc4ad170ed8aaa839c385bcde1db9831bcab1ee133fb05f7b` and the tube consumer `1c4968084b0e5426f4bbc591d4f88ebb707e1acba985ef8739ad40aea5e2c015`. The complete command sequence is in `scripts/3f95_r262_r453_fixed_run.py` at the recorded workflow commit.

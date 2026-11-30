# Two Cartesian updates from the 41-step R937 surface

The November 30 public run 46371158541 (job 141688040907 at source `786caad1b6169c607e0dcc24a638e2f3f48607dd`) finished with two accepted physical updates on the original eight-angle metric. Each used the proposal tagged `strain0.002` at scale $1/32$. The material registration retained its entering value. The preceding four updates belong to run 46363965148. These two steps brought that same branch to 43.

| Physical state | Original grid 1 | Original grid 2 | Original grid 3 | Material latitudes, 48 angles | Material latitudes, 73 angles |
|---|---:|---:|---:|---:|---:|
| 42 | 0.6306611891 | 0.6321071511 | 0.6316845196 | 1.0424137661 | 1.0418534866 |
| 43 | 0.6294693547 | 0.6309128326 | 0.6304934750 | 1.0404484035 | 1.0398879380 |

The entries are the largest sampled relative three-component Gram errors. At 43 the two named latitude rules both attain their sampled peak at material radius $0.051875$, at angular labels $0.02225294796$ and $6.23240339853$ radians respectively. Each still exceeds one. The observed geometry selection score went from $-0.0069450000$ at 41 to $-0.0332915311$ at 42 and $-0.0326309273$ at 43. These values certify neither a continuous reach bound nor a uniformly small metric error.

Artifact 15355247114 is 124416 bytes with SHA-256 `0b4147df5c4b9b19ba914e32e1fc03dfc6805b02c33f3acb6a96864dca81f8a8`. Its member `actual-41-raw-harmonic.npz` was assembled on the entering shape 41 before either accepted displacement. Its member `current-cartesian-and-phase-map.npz` contains the outgoing shape 43. The independent continuation that uses the entering harmonic pair starts at 41. A harmonic calculation at 43 requires the changed surface stiffness. [Public run and duration](https://github.com/Rogerhu12/math-research-public/actions/runs/46371158541)

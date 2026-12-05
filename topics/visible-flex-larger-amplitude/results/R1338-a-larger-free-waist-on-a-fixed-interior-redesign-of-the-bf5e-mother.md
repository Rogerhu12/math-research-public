# R1338 · A larger free waist on a fixed interior redesign of the bf5e mother

The fixed meridian `e704` and the single common spatial curve `a240` give a 48-mode Lobatto shoulder with waist gap \(G=.34751520138978254\), and a 626-cell annulus with continuous relative spectral Gram error at most \(1.878572330\,10^{-7}\). The previous \(G=.3203347640040266\) came from the R1334 gain curve on its parent metric. The cap must still be joined to the shoulder. These returns do not establish a closed body, its reach, or a material displacement of \(0.2D\).

## Fixed metric

In meridian arclength use \(g=ds^2+r(s)^2\,du^2\) on both shoulders, with the rest of the R1334 metric unchanged. For parent meridian \(r_0\), put
\[
r(s)=r_0(s)+\tfrac1{25}\sum_i a_i h_i^2(1-((s-c_i)/h_i)^2)_+^4.
\]

| \(c_i\) | \(h_i\) | Exact binary64 \(a_i\) |
|---:|---:|---|
| 1/4 | 21/100 | `-0x1.1a0f14ab28754p-7` |
| 43/100 | 31/100 | `0x1.56d6ab89f7daep-10` |
| 13/20 | 14/25 | `0x1.c8bd263dc0728p-11` |

The parent descriptor SHA256 is `8cbc474e6fba2c4b536974621eb27e6bc9c84af78ed846acba1cc7548ad78991`. The new descriptor hashes to `e704f22e1c2e333532e9b0d1a913b1a1d2af546526397b1a9493a3af6521d480`. Compact support gives a \(C^3\) correction, zero for \(s\le .04\) and \(s\ge1.21\) in the mathematical definition. The suprema of \(|r-r_0|,|(r-r_0)'|,|(r-r_0)''|\) are respectively below .000031140, .000205717, .003451757. These follow by applying the triangle inequality to the three bumps using \(\max |8u(1-u^2)^3|=8(6/7)^3/\sqrt7\) and \(\max_{|u|\le1}|(1-u^2)^2(7u^2-1)|=1\). Thus the waist and terminal cone keep their original metric germs and the polar chart keeps its metric. In binary64, \(s\le.039999\) and \(s\ge1.210001\) also avoid the rounded support endpoints.

## Measured original returns

[Run 47566135873](https://github.com/Rogerhu12/math-research-public/actions/runs/47566135873) at `edccb94b477382e8ba274029439e74884ca7ab3f` recomputes seven native meridian responses and the 137-variable constrained fit using the archived R1334 responses and returns. Its three proposed design controls differ from the frozen words by at most \(3.901953\,10^{-8}\). Only the fit’s 134 spatial/polar controls enter the common curve. The actual shoulder explicitly uses the three frozen words.

| Quantity | R1334 gain | Fixed e704 return |
|---|---:|---:|
| Free-waist gap \(G\) | .320334764 | .347515201 |
| Maximum of 49 shoulder terminal residuals | .002101467 | .002190010 |
| Inner annular DN RMS | .0000246826 | .00000883101 |
| Outer annular DN RMS | .00755977 | .00637170 |
| Annular Gram upper bound | .000000174984 | .000000187858 |

The original shoulder returned on 314 nodes and 313 dense Lobatto cells with discrete interior residual \(3.939\,10^{-14}\) or less. On 1024 independent azimuths its six translated Cartesian discrepancies in order \(X,X_s,X_u,X_{ss},X_{su},X_{uu}\) were (.000153314,.001150212,.000312089,.000366236,.005243365,.000921882), rounded upward. Four decreased relative to R1334 gain. The angular first derivative and mixed second derivative increased. All twelve sampled annular Cartesian maxima decreased. The largest radial second derivative discrepancies were .000995126 at the inner rim and .047834817 at the outer rim. The directed 626-cell certificate gives \(B\ge .112997022\) and graph-gradient norm below .096675713. The sampled shoulder and rim readbacks do not bound the full shoulder error.

The downloaded ZIPs give the following identities. Controls artifact **15952201452** carries common curve `a2405cc3525649c5f408922e3d88d1edbb488ea5f5ee74311781b0bbfea17258`. Shoulder artifact **15952138772** carries field `355e66526386945ff9f34986f47ce29a2914b477b1fa5ad05705ef39c51f90af` and Cartesian jet file `b9363392d9849abccf8aa7df2e712f7d48a469336aeb05d80a1f1c33fc3ec792`. Cap artifact **15952141810** carries field `7fcabf6849012e81d61bd60357ed082c5fa51244796874336a29df85c0619c31` and directed certificate `ad8c635d2fc8cbd1c9bfd13d01589dad817e48e53fe4fdc9ad2592fa3dfc4113`.

## Separate R1334 strict control

[Run 47566136503](https://github.com/Rogerhu12/math-research-public/actions/runs/47566136503), artifact **15952715075**, preserves the Dirichlet return for the strict `d4ed` control on the older target. The job stopped at the original tangential-support guard on cell 625. In a subsequent evaluation of those archived field bytes `d0e7b06623b572ee35b18d39a3c6d9cf352d70e2a8d64c2b9fd62638ad96a5f6`, the original signed polynomial kernel at 4096 angular and 512 radial samples on that cell, with verified norming multiplier 1.025, raises its lower bound from −.002346424 to .076177014. Keeping the 625 other rows gives whole-annulus \(B\ge .019424249\), gradient below .098074527 and relative Gram bound \(9.983455132\,10^{-6}\). Refined row-file SHA256 is `28aeba6ed4989cebe4eae2c326e3c332bce98862dc5ee05c29ed37d6a5cc27d5`. This cap misses one part per million.

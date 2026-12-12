# R2974. Three whole-sphere improvements on the same joint initial metric

At the three indicated binary64 clocks on the **same** $g_X$ of R2958 the true whole-material spectral maxima in ppb satisfy
$$
 E_3(1/3)>1/35,\qquad E_3(17/48)>1/50,\qquad
 1/110<E_4(t)<.01\quad(t=1/3,17/48,31/48).
$$
R2958 already gives $E_3(31/48)>1/35$. The same two grids and changes of moving position are used throughout. No initial coefficient is refitted.

**Proof.** For $1/3$ and $17/48$ respectively take the Z row of the same four-clock array of R2958 and add the corresponding fine vectors from [Run 48988349993 source](https://github.com/Rogerhu12/math-research-public/commit/7ace8f2ab50eca3e4526ec99180ab756b504f79a) parts 1–2. The first is specified in the [input note](../notes/2026-12-12-joint-initial-surface-fine-stress.md). The second is archive 16630836964, ZIP SHA-256 `f48eab1f19c4bcb19697d4ba2b72283a6331166547f7e9b334d6aa7fb0f876f0`, state SHA-256 `07628b2bdfbfb956569169267a6428a2bc38b1821cfe872d302cc4a15d801754`. Both carry exactly the initial arrays of R2958.

Apply the R2958 signed tests with its partition, error reserve and coordinates. For multiplier $10^{11}$ the smaller margins on the 1278 shoulder and 834 disk cells exceed $(.00000138,.0003939)$ and $(.00000519,.01184)$ respectively. For the lower bounds the plus matrix has negative minimum eigenvalue at the following shoulder points. The stated inequalities include the $2\cdot10^{-5}$ reserve.

Time|Level|Multiplier in billions|Cell|Local radius|Angle|Eigenvalue below
---|---|---:|---:|---:|---:|---:
$1/3$|3|35|5|.25|.619728238305799|$-.3005$
$1/3$|4|110|0|.75|.619728238305799|$-.0955$
$17/48$|3|50|461|.5|.30066023442558565|$-.8977$
$17/48$|4|110|547|0|.5645049299419159|$-.00089$

The $1/3$ position can be inserted by the same hat as in R2958. On 784 and 520 cells the additional position and two derivative prices in millionths are below $(3.49,17.99,90.82)$ and $(.183,5.38,.687)$. Both derivative pairs are smaller in Euclidean norm than the corresponding allowances used for $31/48$. The supports are disjoint, so the geometry conclusions there persist. The statement at $17/48$ here concerns the full metric, independently of that insertion.

[Run 48997982571 source](https://github.com/Rogerhu12/math-research-public/commit/5e668363da88eb34e07282ef50795182c0c8ee16) parts 2–3, [Run 49008686203 source](https://github.com/Rogerhu12/math-research-public/commit/0c7de6bbc6378767b2be8ce549a22d5879b3b6bb) parts 0–1 and [Run 48998573623 source](https://github.com/Rogerhu12/math-research-public/commit/aece0c63794f53fa7e257aa9daf5a059211b31e4) part 2. Report SHA-256 in order

```
c345a3eb4e0fe8a195d6ba9f68afad762716ff3ebc55c83dda1b14ba615f387c
a5ec6213d62367125bf163ee70e490eb1d7677ac316be39e5462416d371680ab
dbb1979d5bf12a3e75ad470bbc39c20ebd4e067b0e16c466727d3d9e5a7f52f3
e1c2b4fa18e3bb07823346b7eeafcec40364a36c8e997a2b7f3463affc3fffa4
39148740fc9a04668d292eacf13c5c4474d0a7ce20a0fc395b5518b3cc3fe280
```

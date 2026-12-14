# R4344. A pressure witness in the second annulus

For the same physical map, labels and reference as R4220, the true price on 36 exceeds $.364408$ ppb even when restricted to the annulus $.56<x<.57$.

Use [49361405937](https://github.com/Rogerhu12/math-research-public/actions/runs/49361405937) and the DIRECT_MARK record for $(u,x,q)=(.65,.5626,.145)$, with the R4220 convention of nearest binary64 and then adding $2^{-44}$ only to $x$. The computation is the same as in R4220 with the two spatial coordinates changed. The generalized absolute eigenvalue in ppb is enclosed in $.36441\pm .00000105$. This point lies in the R4195 strip of zero-based index 311 by EXACT_DIRECTION_DATA.

In particular the witness survives any R3924-type change on 36 whose spatial support lies in $x\le .196$ with averaging radius below $.0001$. There the material inverse fixes a neighborhood of this point and the additional averaged displacement vanishes throughout that neighborhood.

SHA-256

    09f9c0640ad96716a6c573a0133e20790e88705bb88f0407c1bac3afc087bca2

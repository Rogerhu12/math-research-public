# R3014. Four strict whole-sphere refinements on the same joint metric

Use $X^*,g^*$ of R3002 with no change to either. The fourth time in its joint solve gives, in ppb,
$$
 E^*_3(.972)>1/35,\qquad 1/280<E^*_4(.972)<1/166.
$$
Thus R3002's upper bound $1/166$ and both strict lower bounds hold simultaneously at all four clocks. This statement is about the actual closed material spheres.

Take the $.972$ Z row of the joint state from R3002. Add the fine field from [run 48998779609](https://github.com/Rogerhu12/math-research-public/commit/cc2da5423a7d3a906c59fd4296e87d4de99f0143) part 3, state SHA-256 `51326b44ac1e223f8c05d6bd5e59c82db0466d5ab4f55bb57ecdbd9aa435a95e`. The initial arrays agree exactly. Apply the same signed tests at multiplier $166\cdot10^9$. Both signs pass the 1278 shoulder and 834 disk cells with margins exceeding $.0000289,.006015$. On disk cell 484 at local radius $-.75$ and angle zero the third-level minus form at multiplier $35\cdot10^9$ has minimum eigenvalue below $-.21218$. On disk cell 491 at $.25$ and grid angle $1.5585244804918115$ the fourth-level plus form at multiplier $280\cdot10^9$ has minimum eigenvalue below $-.69814$. The bounds include the R2958 reserves.

The initial position also passes R2710 with $k=3.02378$ on all $892+602$ cells, with least singular values above $.20997,.81666$ and signed margins above $.00003217,.002708$. The position and focal estimates for a full motion still require transfer to this initial surface.

[Run 49026877216](https://github.com/Rogerhu12/math-research-public/commit/c3311b75af2579195ef8207760805b773f016fcb) parts 2–3 and [run 49031574024](https://github.com/Rogerhu12/math-research-public/commit/c644edca7bd8c1e6fdac824c0376eb15487bb289) parts 0–1. Report SHA-256 in order

```
d054ec0e9dbcb0aa51f4b46105eda9ff8eaf5c2913b1a0902b227f71454ac1b8
506c2218493473d52e43c34f5cb14c06166244bedf1fff624263d0bdcd250966
07a7b8b264107eb23229fe94a2c740d00cdfb7d13a2a3af0ae03888af50f60be
ebfc4d4c5a9500b811bfb84593d40d415a94adaf61e7cf19c68b61399bb90551
```

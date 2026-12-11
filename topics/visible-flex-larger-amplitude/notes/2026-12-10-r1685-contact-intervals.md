# Contact intervals for the asymmetric aperture

**Sampled measurements** for [R1685](../results/R1685-a-closest-point-obstruction-to-closing-a-moving-annulus-in-any-genus.md). Use the selected physical input of the second [R1677 trial](2026-12-10-r1677-unequal-apertures.md). The measured circle is now its last latitude, after the radial derivative has passed one. The new calculation develops the full interval between the two different vertical mirrors on three grids. It examines the angular intervals needed to compare labels across the entire time sweep.

Use [the measurement program generator](../scripts/r1685-contacts.py) with the R1677 selector in the same folder. There is no parameter search. Run from the topic directory.

 
```bash
python3 scripts/r1685-contacts.py > four.cpp
g++ -std=c++17 -O3 -o four four.cpp
./four | tee four.txt
sha256sum four.txt
```

Run 48675302561 gave standard output SHA-256 `d5fb617f544b2dfe51701e80f59544028b4b458125fbe582fd93f13bca4767b5`.

Use $.2505$ as the length unit, so the starting radius is $3.99202$ rounded and $V=1.83068633$. The terminal metric radius is $3.30386173$ and its derivative $1.14154413$, giving $|R'/R|<.346$ at that row. The peak sampled principal curvature in the original units on the finest grid is $3.97838$ rounded up. The maximum horizontal radius of the terminal circle in the new units was below $2.918$. At its central label the sampled horizontal radius is $2.162034$, height $.048145$, absolute scalar product with the normal $.069405$ and angular offset $.000742$, to the precision shown.

The program uses reflections in the two median planes and the resulting half turn in the horizontal variables. Thus the four central labels agree up to those symmetries. For the signed arc take the two signed values on each mirror neighbourhood. For (3) take individual projections onto the respective median, sufficient to bound the half differences. For (4) take the two samples on opposite sides of angle zero, rotate the second one by $\pi$, then project the half difference. The reflected comparisons cover the other sign and centres. Each set of grid indices includes one angular mesh width of padding at the cutoff.

| $N$ | (2) height | (2) tangent | (3) position | (3) tangent | (4) position | (4) tangent |
|---|---|---|---|---|---|---|
| 1040 | 1.06492 | .93416 | 2.44908 | −.42216 | 1.88377 | .21487 |
| 2080 | 1.06492 | .93416 | 2.45243 | −.41894 | 1.88376 | .21486 |
| 4160 | 1.06572 | .93469 | 2.45243 | −.41894 | 1.88527 | .21680 |

The table rounds sampled minima down. These interior margins motivate the theorem's bounds. The development still lacks a validated error estimate. In particular the measurements cannot establish a smooth annulus or its tube. The obstruction applies to every actual input satisfying the inequalities, with the full phase and chord conditions of the theorem.

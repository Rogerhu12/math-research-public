# Six complete spatial octants of the actual maximal saddle star pass the exterior normal-cone bound

For the initial solid $K=\Omega+\overline B_{0.49}$ with kernel $O=(0.08,-1.965,0.525)$, the exact diameter is $4.82$. The required curvature radius of the boundary is $r=0.482$. The sufficient exterior condition on $\Omega$ therefore uses $L=R+r=0.972$ and ball radius $B=2R=0.98$. Octants are centered at the diameter lens center $M$. Octant bits encode positive displacements from $M$ in Cartesian order.

The first edge verification used the whole physical edge and vertex bank from run 47946414501 and retained a complete binary list of unresolved spatial cells. In run 47949986195, only those saved cells enter the solver. It applies the proved disjunction for directions grazing the distal planar rectangle and the spherical arc, the nonexpansiveness of the residual of projection on a segment, and the physical centerline stationarity bound on the true finite-width arc. Each acceptance uses signed integer inequalities. The refined spatial boxes have side $0.002$. The arc bank covers its entire material width. The uniform loss $0.041$ in the tangent stationarity bound comes from two genuine neighboring centerline sites and covers its transverse extent. The two physical tips use the corresponding one-sided conditions.

| Octant | Spatial boxes left at $r=0.482$ | Result |
| --- | ---: | --- |
| 0 | 0 | Full octant covered |
| 1 | 0 | Full octant covered |
| 2 | 23 | Residual spatial cover retained |
| 3 | 9,053 | Residual spatial cover retained |
| 4 | 0 | Full octant covered |
| 5 | 0 | Full octant covered |
| 6 | 0 | Full octant covered |
| 7 | 0 | Full octant covered |

In octant 3, 37 cells survived every directional test down to the diagnostic value $r=0$. The four surviving feature masks contain, respectively, ten, one, nineteen and seven cells. All four masks involve material features 1, 3, 10 and 20. These indicate the upper side of the wide moving strip, its positive longitudinal cutoff, a transverse edge of the stationary rounding, and the true spherical arc. Such a mask encloses every possible actual contact. A mask can retain features that do not meet at a common physical point. The isometric motion of the complete free surface and the required whole-body exterior radius remain open.

The exact diameter proof uses both full separated interior balls and applies independently of this exterior computation. The directional disjunction covers all material times and positions specified in its own source proof. [Exact diameter](../results/R940-the-two-directed-safe-centers-realize-the-full-4point82-diameter-of-the-maximal-saddle-body.md) · [Spherical-arc disjunction](../results/R940-the-entire-distal-planar-saddle-and-the-true-spherical-receiver-arc-have-disjoint-visible-ball-directions.md)

The exact integer station solver is blob `e8d4dd92f46897e3380811b4d26563d6c75b0d63`. The native trigger was `a9f75cebf9217b7328dec07dd4feac214ad56667`. The directed refined arc and the proof of disjunction occupy artifact 16118456983, SHA-256 `9a273596fe965ae05d6c1945d08a917758b65c72feb47e0d54108bc74bffb6eb`. The two residual binary catalogs are artifact 16118314249, SHA-256 `9ac44c0238af5c46074dbce13d65f847eed3169d8bf5bca8022fd759611ed61d`, and artifact 16118925713, SHA-256 `490ef6a3f8a2a8ae02a169b4ef69bb0f55b7a3d17712baccca9368268f1e0543`. Each record stores the true physical cube center in units of $10^{-7}$, half-width, radius-test index and feature bit mask. [Complete original verification](https://github.com/Rogerhu12/math-research-public/actions/runs/47949986195)

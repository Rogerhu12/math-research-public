# Opening the inner equatorial circle on the R395 closed waist

The actual fifth Cartesian increment `b9216abc1d486fa4df374bc07c81ea427e26632a3c9ae5ab7373949bea47ba3e` gives a fourth strict decrease of the complete fixed R395 metric error. It also violates the required reach-to-diameter ratio. Directed estimates, at two distinct points of the initial surface, give (K D>10.00328833).

## The physical field

The retained 216-piece band is `9ac327348a5202ed7e4d8b4f9da5cd5fdc16b34e10a05f955d6578b3f2ce2b3e`. The native complement is `d15d78277c3980e18f72d28f51fa2220bb3fe9c5b499d6b175a98678ba48dfc2`. The material map is `f0006a78fe6ce19f148d7635abef44cff50697e294295ed7c1dffc86cd4279f1`. Use the ordered four physical increments and their complete digests in [the 6ad9 parent proof](2026-12-01-3f95-6ad9-third-closed-meridian-strict-decrease.md). The fifth increment is added once to that sum.

Write (x=28q/L) and let (B) be the centered cubic cardinal B-spline. The new physical space enforces the true Cartesian continuation (Y(-q,u)=-Y(q,u+\pi)). For a spatial mode of odd order, use (B(x)) and (B(x-i)+B(x+i)), (1\le i\le26). For even order, use (B(x-i)-B(x+i)) for the same positive indices. The stored center slots of even order evaluate to zero. These bases allow real position, tangent and curvature changes at the inner equator. At the opposite retained cut all of their derivatives through order two vanish. The spatial expansion uses X and Z cosines through order 11 and Y sines through order 11. The resulting finite coefficient vector has 945 slots. On 97 angular sites the largest observed changes of the inner-circle position, meridional first derivative and second derivative were 0.0000248044086329, 0.000790802021148 and 0.00119563908006. The corresponding inverted upper/lower six-jet discrepancies were less than (3.1\times10^{-18}). Exact matching follows from the formulas above. The original four stationary material marks remain in the closed family.

## Directed complete Gram upper bound

At each true radius the two signed Cartesian comparison matrices have angular degree at most 160. Apply the same two-sided fourth-difference bounds and radial mean value estimate as in the preceding three refinements. The new radial interval calculation forms both reflected arguments before the angular expansion. At 1,080 independently evaluated scalar derivatives, its directed intervals included the values of the physical increment through all six jets. The fixed mark contribution for this bound is at most 0.00035772247585695946.

| Level | Tested radial pieces | Accepted | Requiring subdivision |
|---:|---:|---:|---:|
| 0 | 176 | 35 | 141 |
| 1 | 282 | 83 | 199 |
| 2 | 398 | 86 | 312 |
| 3 | 624 | 512 | 112 |
| 4 | 224 | 222 | 2 |
| 5 | 4 | 4 | 0 |

With 1,024 angular nodes and 2,048 panels per reference regime, the 942 paid leaves cover radial numerator `13273736040497248972947137341947904` over (2^{112}). The 216 unchanged pieces retain their own whole-band certificate. The all-phase marked error is at most **0.08705772247585697**. The true 6ad9 parent point in chart 5 at literal native parameter 0.5166836734693878, phase zero and angle (2\pi(12567/16384)), on the material tangent ((1,-45/512)), has error at least **0.08733332005226047**. The two disjoint bounds compare these two specific closed fields on the same fixed metric. Eight physical training steps preceded this proof. Independent grids of 98×154, 127×191 and 193×227 observed child Gram peaks 0.08560148186737489, 0.08564045753054524 and 0.08555706447039568.

## Directed curvature and diameter witnesses

At phase zero, chart 5, native parameter 0.4086272321428572 and angle (2\pi(4137/16384)), the fixed tangent ((1,-1/128)) gives absolute normal curvature at least 2.61298228654. A second point at native parameter 0.439966777408638 and angle (2\pi(12250/16384)) is in the outer wall, where the upper and lower points are central opposites. Their chord has length at least 3.828303156824665. The full mark supports are in the flat annuli, disjoint from both test points. Both tests used 4,096 reference panels. Their outward product lower bound is 10.00328833628801. Since reach is bounded above by the reciprocal of the curvature supremum, this candidate fails the ten-percent condition. The three-grid curvature maxima were 2.614305323481241, 2.611813142761612 and 2.614502636102054.

The following commands use the checked parent directory with the native field, band, mark and four previous increments. The Gram consumer verifies the complete ancestry and the fifth coefficient digest. The curvature/diameter consumer returns the true point's Rayleigh bound and opposite chord.

```sh
node 3f95_short_waist_d2_inner_equator_continuation.cjs initial FIELD_DIR FIELD_DIR/free-rim-positions.json
node 3f95_short_waist_d2_inner_equator_continuation.cjs gram FIELD_DIR free-rim-positions.json b9216abc1d486fa4df374bc07c81ea427e26632a3c9ae5ab7373949bea47ba3e b921-gram.json 0.0867
node 3f95_short_waist_d2_physical_curvature_point.cjs FIELD_DIR free-rim-positions.json b9216abc1d486fa4df374bc07c81ea427e26632a3c9ae5ab7373949bea47ba3e 0.4086272321428572 4137
node 3f95_short_waist_d2_physical_curvature_point.cjs FIELD_DIR free-rim-positions.json b9216abc1d486fa4df374bc07c81ea427e26632a3c9ae5ab7373949bea47ba3e 0.439966777408638 12250
```

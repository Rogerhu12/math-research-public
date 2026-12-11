# Two opposite marked chord changes force distortion across a positive-width shoulder

**Status: proved for the R1808 metric.** At every northern latitude $0\le x\le.8$, any shoulder with the two prescribed endpoint waists and one-part-per-million meridional strain must shorten one marked chord by more than $.5001$ and lengthen another by more than $.49995$. Even a similarity motion of the interior section is excluded. At $x=.8$ no rigid placement of the R1900 planar oval is compatible with either endpoint waist. All claims include every admitted balanced boost.

Fix the waist marks with labels $(0,\pi)$ or $(\pi/2,3\pi/2)$. Let $w$ be the distance between these marks. At the proposed receiver the marked distance $c$ must obey
$$
 |w-c|\le\sqrt{1+10^{-6}}\sum_{q=q_1,q_2}\int_0^.8\sqrt{g_{xx}(x,q)}\,dx .
$$
This is the triangle inequality on the two physical material meridians. For a R1900 oval of perimeter $L$, put $k_0=2\pi/L$ and let $a$ be the positive arclength between the same marks. Its tangent differs in angle from the unit round tangent by at most $.045/2$. On the shorter joining arc the chord differs from $2\sin(k_0a/2)/k_0$ by at most $.045L/4$. This uses closure for either choice of arc.

The directed integral uses R1836's actual meridian field and the entire $d\in[1.76,6.68]10^{-6}$ at boost $.004$. The $x$ step is $1/640$, with 4,096 angular intervals for the marked arc. The waist-to-oval excess over both available lengths has these strict lower bounds.

| Pair | First endpoint | Last endpoint |
|---|---:|---:|
| $0,\pi$ | .033325 | .311676 |
| $\pi/2,3\pi/2$ | .311553 | .033118 |

For the full strip write $a_h,b_h$ for the first and second marked chord at time $h$. Both connector lengths increase with $x$, so their upper bounds at $.8$, namely $.413836$ and $.414019$, work throughout. The first waist chord is above $2.664023$ initially and below $1.336153$ finally. The second changes from $1.336$ to $2.664$. Thus $a_0-a_1>.5001$, $b_1-b_0>.49995$, $a_0/b_0>1.285$, and $a_1/b_1<.778$ whenever the quotients are defined. In an embedded ring the labeled pairs are distinct. Comparing these ratios, any affine map of the initial marked ring onto the final one must have singular-value ratio greater than $1.65$ on its span. The same bound holds for the upper divided by the lower chord dilation of any labeled bi-Lipschitz correspondence. Opposite chord changes follow without imposing any initial planar shape, choice of pose, or symmetry on the receivers.

At $x=1.6,2.4$ all eight lower bounds are negative. The estimates concern the original material metric. R1900's free annuli can carry a different metric. The present obstruction calls for a shoulder whose inner section follows the actual endpoints.

The immutable scientific branch is `larger-6b811939-osc-frozen-word0-metric`. All sources below use `.github/workflows/larger-6b811939-osc-frozen-metric.yml` at the specified commits. Native run 48797348058 at `bdab99d234709456f33332506d677a1e0f970618` contains the complete marked-length producer. Its external ZIP SHA256 is `91e6a69521912a6020ea588938b19013028322222fa6ee822cf53adef9bdf053`.

Run 48797338331 at `48246f4d3da9311bd3ab73881696ef6c281d8c3d` separately tested normalized tangent interpolation to the oval at $\epsilon=.045$, with the reflection-compatible scalar closing shift. The six cuts/endpoints in increasing cut and endpoint order left 74407, 139206, 180508, 209538, 51852, 69577 unresolved cells after 1536 angular and 64 time divisions plus local subdivision. The end sign check found no opposite signs. The accepted curvature cells alone do not certify any whole path. The external ZIP SHA256 values in the same order are

- `8a5513df662f53aa081280aa526e734c9c4da807a57eea4de37bb1d1602597a5`
- `c951cd0a33dbca24869b949c4cf2bcba1b8816ba88f0857fca014a6bfbcb8faa`
- `7bb548fcb729be0a32db214898bd3e0309e559e979283755a8e430d1f196e7e7`
- `d32af4b827093a412fe8ab2e69de272a45778f375b55b1eeb2d1b050b6b0ecb7`
- `153ee319af91f842a990a3a1ad9f5d2bb35abdde9fa5f5741d8a051f9692ec1c`
- `b0906b75333acb5603c854afc0196059e1ae0d0d284b826c7457325225901a95`

A different physical mother, with the $.005$ potential perturbation, was split at $x=1.6$ in run 48794658180, commit `a5ae12641b8c9bf9dd266ee6f53972f6ff66c790`. Each bank ran its full 20 steps. The independent $67\times191\times37$ audit gave maximum relative $(E,f,G)$ errors $(4.591,3.051,18.004)$ and $(2.256,2.660,16.216)$ rounded up. Minimum squared transverse-speed fractions were below $-.0202$ and $-.0162$. The middle circle's three nominal rows matched at the nodes, but its normal-curvature radicand reached $-.0311$ and its solver's middle angular second-jet error exceeded $.9845$. The two external ZIP SHA256 values are `95fdfa9a7f9010598a8900769f2d584450c890d8b7b76b28448e272b77833db4` and `9f7999001269434b9be2fcf2b96e2cb8f9974ebafe2412ece73f598e86b67191`. The exact original source packet is also embedded in the same workflow at `8c233446e7fd6d063c994eacc157600d3aa4e5da`. These two budgets furnish no all-row shoulder.

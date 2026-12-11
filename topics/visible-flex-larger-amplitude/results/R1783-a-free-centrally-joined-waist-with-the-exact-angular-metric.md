# A free centrally joined waist with the exact angular metric

**Status.** A reflection-equivariant arclength construction releases the entire material waist while retaining its spatial two-jet across the join. Four continuations on the actual balanced affine sphere reached the middle from the two sides. Their independent reconstructed angular Gram errors are below $6.42\,10^{-13}$ on all 16 final grids. The radial and mixed errors remain large.

## The material reflection and its clock

The fixed affine sphere is centrally inverted by $(y,q)\mapsto(-y,q+\pi)$. Its endpoint positions have this symmetry because their radial horizontal factors are even, vertical factors are odd, and both angular displacement frequencies are even. In particular $G(-y,q+\pi)=G(y,q)$. For $v=\sqrt G$, let $H=\langle v\rangle$ on each circle. Use the clock
$$
s(y,q)=q+\partial_q^{-1}(v/H-1),
$$
where the periodic primitive has zero mean. Then $s_q=v/H>0$. The zero-mean normalization gives $s(-y,q+\pi)=s(y,q)+\pi$ exactly, without a latitude-dependent integration constant.

Use the normalized direction construction of [R1779](R1779-normalized-material-arclength-and-latitude-poses-on-the-balanced-sphere.md). Impose
$$
V(-y,u+\pi)=-V(y,u)
$$
on its unnormalized direction. Where the geometric median is regular and unique, it changes sign under the same transformation: the median objective on the opposite circle is its pullback by $c\mapsto-c$. Thus $T=(V-c)/|V-c|$ has the same parity, as does $P=H\partial_u^{-1}T$. In real Fourier coordinates the coefficients of odd angular frequencies are even functions of $y$, and those of even frequencies are odd. The restriction leaves nontrivial values of $V$ and $V_y$ on the waist. It does not require a plane, a circle, a fixed marked chord, or prescribed waist curvatures.

Use a proper pose $R(y)$ satisfying $R'=R[w]_\times$ and a translation satisfying $a'=Rb$. If $w$ is odd, $b$ is even, $\theta$ is even and $a(0)=0$, uniqueness of the ordinary differential equations gives $R(-y)=R(y)$ and $a(-y)=-a(y)$. Consequently the position
$$
X(y,q)=R(y)P(y,s(y,q)+\theta(y))+a(y)
$$
is centrally inverted. With $C^2$ coefficients it joins across the free waist with the required parities of $X,X_y,X_{yy}$. The angular row equals $G$ identically in the regular continuous construction. The radial and mixed equations of R1779 still have to be solved.

## The physical continuation

The polar data are the fixed case 2 Cartesian six-jets of run 48711041092, job 149734123102, at $y=2$. Their original file is 511950 bytes with SHA-256 `e1936364fef869a0ed52d713ff0c8ef7510d3520f6bf4e5828d51e4988c983ee`. The base band is $X+\cos(\pi t)Y$ with an optional $-\sin(\pi t)$ phase-shifted displacement. Each base band matches the polar trace using a quintic correction whose first two jets vanish at the waist. There is no imposed waist jet. Normalize the actual curves to the given material arclength, using a Fourier-evaluated inverse of the centered material clock. The algorithm then varies the first six real angular harmonics in three ambient direction components. Reflected cubic splines implement the even and odd radial conditions. Shape and clock corrections vanish through second order at the polar rim; the pose velocity corrections vanish through first order. At the outer rim the numerical polar trace itself is an interpolant of the supplied material samples. The construction here concerns the central band $-2\le y\le2$.

Two words start near $t=0$ and two near $t=1$. Each advances through four middle phases using the previous coefficients as its next initial state. The numerator of the $qq$ check is obtained by FFT differentiation of the reconstructed **positions** after solving the proper-pose equation. Radial derivatives come independently from a meridional spline of the signed, centrally joined position array. The fine checks use $81\times160$ nonnegative radial and material angular points plus the reflected half.

| Word | Phases $8t$ | Final-resolution maximum of all three rows at those phases | Middle radial, mixed rows |
|---|---|---|---|
| linear forward | 1, 2, 3, 4 | .17366, .30522, .53350, .48707 | .48707, .18854 |
| linear reverse | 7, 6, 5, 4 | .17360, .31029, .52664, .48651 | .48651, .18821 |
| rotated forward | 1, 2, 3, 4 | .06913, .21328, .38707, .35315 | .35315, .08773 |
| rotated reverse | 7, 6, 5, 4 | .06919, .17726, .38164, .35215 | .35215, .08727 |

Across all 16 final grids the independently measured waist discrepancies are below $2.2\,10^{-15}$ for the central position, $3.34\,10^{-16}$ for the radial tangent and $1.51\,10^{-11}$ for the radial second derivative. The angular Gram row is below $6.42\,10^{-13}$. The maximum sampled absolute principal curvature is below 3.020 and the minimum sampled area ratio exceeds .7495. The largest remaining row often occurs at $y=.775$ or $.8$, in the interior of the band. Neither the curvature samples nor the numerical seam establish a global rolling radius for a closed surface. The four continuations do not supply one common-metric movie connecting the physical endpoints.

## Reproduction

[free_reflected_latitudes.py](../scripts/r1783/free_reflected_latitudes.py) imports the R1739, R1747, R1763, R1775 and R1779 physical producers. Use Python 3.12, NumPy 2.2.6, SciPy 1.15.3 and single-thread BLAS. Set `WORLD_CAP` to the original Cartesian polar data directory and select the word with `FREE_HALF`. The two fit grids are $(25,48)$ and $(41,80)$ with 12 and 19 iterations at each time, 11 radial subdivisions and six angular frequencies. Run 48713067250 completed all four words. The NPZs retain the coefficient fields and both boundary position arrays at every stage.

| Word | Job | JSON bytes | JSON SHA-256 | NPZ bytes | NPZ SHA-256 |
|---|---:|---:|---|---:|---|
| rotated_reverse | 149740878536 | 14188 | `df53d2d5b5a4d72036eafbf52a3ee3696fc49c463145ea60671dd56c49bb0855` | 79365 | `81e2a423704970ac5e4bd7ac18e5079d899af5fcdfaf205dc07626488305290f` |
| rotated_forward | 149740878770 | 14166 | `10c907d825253dc5a382229db4f6f2436d02c9f2450ae70b185be5a8751002cd` | 79396 | `4267647cc3ff04f18ae8d0482980d644f3b3407180118cb14be44ef874c82ce0` |
| linear_forward | 149740878824 | 14150 | `967668d002b40cefc21b2de71a57961b79b2fc25431a5eb13371d9ba8d827c77` | 79543 | `09acbd7f68d167a812a5451ef3f38f6c3ff805db9a068accfd9fe8073d4e8f41` |
| linear_reverse | 149740878840 | 14126 | `62492d9be402d38a59b092eba22a44a860da08317a16cb65e76db08c013a7996` | 79638 | `102458a411a31c4cff84922357384cc9079d739034d1c414de4eb01c43fddfef` |

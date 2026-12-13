# R3277. A new center on B at $31/48$

Use the B initial metric $g$ and the third-layer position $X$ of R2959 at the binary64 rounding $s$ of $31/48$. A fourth-layer correction gives a position $F$ of relative Gram price below $.115$ ppb at all labels in every direction. Retain R3398's full motion bound and reach, inserting the new position with a two-sided interval at this price. This improves the price at the designated center. A strict decrease of the full motion's peak does not follow.

## Spectral projection and exact maps

Use the second row of the fourth-layer archive 16664392564 in [run 49062890636](https://github.com/Rogerhu12/math-research-public/actions/runs/49062890636) as the starting field, checking the clock array $(.375,s)$. Keep every lower layer fixed. Use the $(1229,768,92)$ basis, knots and endpoint identifications from R3254. A position with coefficient row $z$ is exactly $X+Az$. First use row 2 of states from [run 49153175855](https://github.com/Rogerhu12/math-research-public/actions/runs/49153175855), artifact 16693116854. Start again from that row in [run 49156257534](https://github.com/Rogerhu12/math-research-public/actions/runs/49156257534), artifact 16694581693, taking row 7. All indices start at zero and all stored binary64 entries are exact. ZIP, report and array SHA-256 in order

    e114ec625b0a2fb81dd76bcf532afaa6fb940f9ee96c3f2b45da696ee6214c35
    8b05f2396c9b7ff326077abbcff73d483dd9b7040818cabbfde71067413f2c31
    934e2d6b1dbc6ec7018590f5fe73530cc8c9560b75095f77a8c084b0bc3ae208
    16ee97d3d0d1e749afdd269184ba15cc3f46068609456b0823f6444df3cf7c3c
    e92d4d40a07b52a5447f83e79748424e728c7802d7eb2b7d9c77712bb276969e
    bca32807209c4f2f1647b8ffe2373e4fca7df0de183d07e612b4d9476f2420dd

The broad active region limits the first direct local projection. At level four, 123 training shoulder cells still exceed $.14$ ppb. For the spectral step normalize the Gram residual $R$ by the initial metric and use orthonormal symmetric coordinates $(r_{11},\sqrt2 r_{12},r_{22})$. Project $R$ onto an operator-norm ball by clipping its eigenvalues. With the current projected value $T$ and dual $U$, solve the weighted linearized equations for $R-T+U$ by a shifted band factorization, imposing zero increment at the waist mark. In the second run correct the solution by solving with the quadratic differential of the step as right hand residual, then check the nonlinear residual $S$. Project
$$
 V=U+1.61 S-.61T,\qquad T_{\rm new}=\Pi V,\qquad U_{\rm new}=V-T_{\rm new}.
$$
Test smaller fractions of the step before choosing a new base position. The two held grids in the second run gave prices below $.114356,.114385$ ppb at row 7. All claims below use the exact fields.

## Certificates

On each common knot interval use R2698's two integer Gram tests with the B initial form $g$. For a bound $h/1000$ ppb test $g\pm m(g_F-g)$ with $m=\lceil10^{12}/h\rceil$, and for variance test $g-m\,d(F-X)^T d(F-X)$. All cells pass after the $2\cdot10^{-5}$ reserve. For both curvature signs use the R3225 regular test at $3.02378$ with reserve $6\cdot10^{-6}$ on the whole unscaled chord, using the mean and half-difference of the two jets.

The first selected map alone gives shoulder and disk prices below $.130,.090$ ppb, and variance to the original fourth layer below $.010$ ppb. Signed curvature margins there exceed $.00019844,.39810$. [First check](https://github.com/Rogerhu12/math-research-public/actions/runs/49156257482), [second check](https://github.com/Rogerhu12/math-research-public/actions/runs/49159240688). SHA-256 for each selected row and the two reports in chart order

    84a764217c3462657572db091cb30ae45b628c327f2d0c02976582695c5a4327
    0e4e3ea5101c99376deb193d788358d460a7be3b4a78dfbbf434b53181343879
    52330364ab1f943f9dac1ecdf4527c735054124b067074f5826f3cab68c7e185
    b0b776be957ec3e674026e940270b416283935a97f2762f5233a575e63efdc34
    7dc9dc512114f6a6fafe2e48f8029da8a6d2921ffaa13cb4b77b1064a40a5ef4
    63605f2c03577fcb4ef93bd498777194c5a24016f77496feb6b19ebec448ae0a

For the second selected map the variance and signed chord are taken directly against $X$.

Chart | Cells | Negative, positive price | Variance | Stretch, signed margin
---|---:|---:|---:|---:
Shoulder | 1234 | $.115,.114$ | $2.5$ | $.21763,.00035784$
Disk | 802 | $.110,.110$ | $.010$ | $.70740,.39786$

The least Gram margin exceeds $2.55\cdot10^{-8}$. Relative to R2151 the position and chart differential differences are below $.000102,.001635,.002668$ in the order of R3225.

## Changing the motion

Set $D=F-X$. Take $K$ as the field $A$ applied to the correction array K from [run 49161943406](https://github.com/Rogerhu12/math-research-public/actions/runs/49161943406), artifact 16695409216, and use
$$
 H(v)=X+vD+4v(1-v)K,\qquad 0\le v\le1.
$$
Fixing the mark increment in the linearized solves, target $dK^T d(X+D/2)+d(X+D/2)^T dK+dK^T dK=\tfrac14dD^TdD$. This is the midpoint discrepancy equation for affine interpolation of the metrics.

The solver saved its arrays and first held test before a name collision stopped the second held test. The first sampled discrepancy was below $.000402$ ppb. Use only the saved arrays in the proof. ZIP, first report, array and K-row SHA-256

    db7e04a6b6305008f89ba5738108b54c0f19b9575d8973286780880ad4839977
    a7e256baa769f17e843ab009940fde479dd9b5ebdc93b7056375faa9a3c6022b
    05e5b736381d1f30dc46d09c26ceaa6e8e175275c2515b67ffefae3b22e6cef7
    8d6cda55f12d8447fa08ee4fd7e87e854ac908568c313f2b7802a1ea7cb3416c

Use [the verifier](https://github.com/Rogerhu12/math-research-public/actions/runs/49162990683) with quadratic Bernstein controls $X,X+D/2+2K,F$ and R3225's polarized products. For $j=1,2,3$, let $B_j$ be the coefficient of degree four of the Gram form of $H$, minus $(1-j/4)g_X+(j/4)g_F$. Put $w_j=j(4-j)/12$. Test both signs of
$$
 g\pm\left\lceil\frac{10^9}{c\,w_j}\right\rceil B_j .
$$
The products are combined as integers before division by $4\binom4j$. The absolute tail and rounding charges are bounded by twice the single product charge by positivity of the polarization weights and of the endpoint weights. At $c=.120$ the multiplier is below $5\cdot10^{10}$, within the usual $2\cdot10^{-5}$ reserve. The endpoint discrepancies vanish and the $w_j$ are the Bernstein coefficients of $v(1-v)$. The resulting price is below
$$
 (1-v)\,.312495+v\,.115+c\,v(1-v)\le .312495.
$$
The first endpoint bound is R2959. For a lower bound use the right endpoint of shoulder cell 617 in the verifier's common partition at angle $51\pi/512$. At this point the computed least eigenvalue of $g-3333333333(g_X-g)$ is below $-.02033$. Even adding the point reserve $2\cdot10^{-5}$ proves a price above $.300$ ppb at $X$. The least signed Gram margin is above $.04781$. For the quadratic curve, write $x=2v-1$ and denote the three Bernstein controls by $J_i$. The Chebyshev jet coefficients are $(3J_0+2J_1+3J_2)/8,(J_2-J_0)/2,(J_0-2J_1+J_2)/8$. The regular stretches and signed curvature margins exceed $.21763,.00035763$ on the shoulder and $.70740,.39786$ on the disk.

Compared with R2151 at $s$, position and chart differential changes on the three controls, hence on the whole arc, are below $.000102,.00167,.00282$ respectively. Indeed the shoulder column bounds are $.000371,.001621$ and the disk bounds $.000985,.002639$. With reference stretches $.22777,.86250$, unit normal distances are below $.008$ by R3157. This leaves R2694 support slack above $.11476-.000102-.008(1.987947+2\cdot.3308)>.093$ and yields reach $>.3307$.

For example compress the original half-intervals $[s-2^{-20},s]$ and $[s,s+2^{-20}]$ affinely into their outer halves. Over the middle half traverse $H$ to $F$ at $s$ and back to $X$, using constant parameter speed on each leg. The two legs have price below $.115$ ppb on some closed neighborhood of $s$ by compactness and strictness at $F$. This preserves the previous image of the motion as a subset, the unchanged external interfaces and both endpoint maps. It requires no monotonicity at this inserted excursion.

Report SHA-256 in chart order

    2a6c421a1acb5581d9e3e65e6e19dd75bfd67d4dfad5ab1c7558e24eaeae8afd
    636192615b189ab85cf7d999c8c8fab986445d07844fb8b2834c7aee8c3fbd1c

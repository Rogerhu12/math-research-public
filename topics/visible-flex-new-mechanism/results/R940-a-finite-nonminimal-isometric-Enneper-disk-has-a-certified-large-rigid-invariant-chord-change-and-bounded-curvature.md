# A complete finite nonminimal realization of the smaller Enneper metric

**Proved.** On the closed material disk $x^2+y^2\le q^2$, $q=.8352$, the metric $(1+x^2+y^2)^2(dx^2+dy^2)$ has a smooth immersion with both absolute principal curvatures below **2.121756**. Relative to the original Enneper immersion, its maximum marked displacement after infimizing over all of $O(3)$ and all translations exceeds **.07047518**. With the common pole frame fixed, a particular material point moves by more than **.18700805** and its unit normal changes by more than **.53197428**. The immersion agrees with the original surface on the open central square $|x|,|y|<.12$.

The data are the [eight exact decimal rows of signed controls](../computations/r940-selected-four-signed-saddle-trace-coefficients-at-the-first-variable-material-pose.txt) selected in the [middle-phase inverse problem](R940-the-linearized-smaller-saddle-has-four-separable-characteristic-controls-and-three-independent-spatial-observables-on-each-released-sector.md). In each row the onset and width precede the four weights for $+x,-x,+y,-y$. The common step is $[1+\exp(1/t-1/(1-t))]^{-1}$ in $(0,1)$ with its constant smooth continuations. All decimals in the rows are taken as exact rationals. This theorem concerns an immersed disk. The global ordinary normal tube, embedding of an attached sphere and compatibility of its complete metric at all phases remain separate.

## The four whole characteristic regions

Use $D=1+x^2+y^2$, and $L,M,N$ for the coordinate second form. The variables
$$L=\frac{4A}{1-AB},\qquad M=\frac{2(1+AB)}{1-AB},\qquad N=\frac{4B}{1-AB}$$
satisfy the Gauss equation identically. Use the [characteristic form of Codazzi](R940-a-wide-characteristic-square-preserves-four-endpoint-marks-and-a-complete-normal-strip-on-an-exactly-isometric-saddle-disk.md) and write $x_\alpha=P,\ y_\beta=Q,\ F=2(A+B)(y+Ax)/D,\ G=2(A+B)(x+By)/D$. The semilinear integrals used in the certificate have derivatives
$$
 (x,B,Q)_\alpha=(P,GP,(AG-F)PQ/(1-AB)),\quad
 (y,A,P)_\beta=(Q,FQ,(BF-G)PQ/(1-AB)).
$$
On $\beta=0$ prescribe $x=\alpha,\ P=1,\ A=a(\alpha),\ y=-\int_0^\alpha a$. Prescribe the interchanged data on $\alpha=0$. In particular $x_\beta=-BQ$ and $y_\alpha=-AP$ everywhere. Differentiating their residuals in the opposite direction gives zero by the two displayed equations, and their incoming traces vanish.

For each signed quadrant the integer staircase consists of entire squares of side $1/n$ whose far corner fits within label radius $m/n$. The proof encloses the incoming three functions along each edge, including the signed antiderivative over any partial last cell. Monotonicity of each individual smooth step before multiplication by its signed coefficient supplies its slab enclosure. In a cell let $z_0$ be the six componentwise incoming edge intervals. Let $h=1/n$ and $f$ be the six right-hand sides. The range box $Z$ must satisfy $z_0+[0,h]f(Z)\subset Z$ and avoid $1-AB=0$. Volterra iteration starting at the actual incoming traces remains in this box. On this compact set $f$ is Lipschitz. The Volterra map is a contraction in an equivalent norm with a sufficiently strong exponential weight in $\alpha+\beta$. This gives the unique solution on the cell. The outgoing edge enclosures use $z_0+h f(Z)$ with its actual direction of integration. Smooth tracing and differentiation of the semilinear equations extend smoothness to adjacent cells. All finite comparisons in the three reported successful calculations use outward bounds.

The following lower and upper bounds have been rounded outward. The column called boundary norm squared refers to the physical parameter point $(x,y)$ on the whole outer staircase, and the dot denotes $(x,y)\cdot(\alpha,\beta)$ after undoing reflections.

| Quadrant | $n,m$ | Cells | Lower Jacobian | Lower $P,Q$ | Lower boundary norm squared | Lower boundary dot | Upper absolute curvature on required disk |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| $+,-$ | 896, 921 | 665271 | .70626 | .62980 | .78546 | .88210 | 2.020518 |
| $+,+$ | 896, 921 | 665271 | .50680 | .62994 | .76250 | .88730 | 2.020695 |
| $-,-$ | 384, 394 | 121512 | .88842 | .99308 | 1.08935 | 1.04208 | 2.000001 |
| $-,+$ | 2048, 2211 | 3837159 | .27411 | .60535 | .71886 | .90789 | 2.121756 |

The last quadrant needs more label space. At $n=3600$ on the shorter domain its curvature estimate had already fallen to 2.118184, while its boundary norm squared lower estimate was only .68129. The enlarged computation supplies the domain needed for the theorem. On the common axes all solutions have the same signed Cauchy data, with their other states obtained by the same tangential system. Where unequal staircase sizes expose additional pieces of axes, the appropriate physical coordinate equals the signed label itself, whose absolute value there is at least $\min(m-2)/n>1$, with the minimum taken over these four pairs. Thus those pieces satisfy the outer norm and positive dot tests as well. The assembled outer boundary winds once around the origin in physical coordinates by the positive dot homotopy to the label boundary. Its squared distance from the origin exceeds $q^2$. The degree is therefore one throughout the physical disk, while every preimage has positive Jacobian $(1-AB)PQ$. This yields exactly one preimage of each point and a smooth inverse on the required disk. The compatible first and second forms develop on the simply connected disk by Gauss–Weingarten with the original oriented pole frame. On a region covering the disk the certified curvature bound uses
$$ |H|+\sqrt{H^2+4/D^4},\qquad H=\frac{2(A+B)}{D^2(1-AB)} .$$

The [directed trace integrals](../scripts/r940_enclose_the_real_four_selected_saddle_axis_traces_and_their_integrals_on_each_characteristic_cell.py) and [tightened cell bounds](../scripts/r940_tighten_only_the_two_remaining_characteristic_quadrants_by_inward_boxes_for_the_selected_global_saddle.cpp) give the following distinct records.

| Quadrants completed | Run / job | Artifact, bytes | SHA-256 |
| --- | --- | --- | --- |
| $+,-$ and $+,+$ | 47652140767 / 146090391018 | 15988831587, 1345 | a271eed6b111c40e7d635bb3bb627e84f27ec47bf9503f0c8d35bc4f5c5900cf |
| $-,-$ | 47652411620 / 146091228352 | 15988792141, 1387 | a09cc1db7f1cf94ebfa661d3812cedcb8b99c30cd95abae6bab35808c2b00440 |
| $-,+$ on enlarged domain | 47652584711 / 146091741007 | 15988323823, 958 | 00fe07daa431dba2eab31c283d352e02b18a8d8f741999b20d71d4ab4a575207 |

## A spatial distance that survives every rigid registration

In the natural horizontal frame the original position is
$$F_0(x,y)=(x+x^3/3-xy^2,\ y+y^3/3-x^2y,\ 2xy).$$
Let $E=(F_x/D,F_y/D,N_F)$ be the moving frame, $\sigma=\log D$. Along the horizontal characteristic $x=t,\ y=-\int_0^t a$ the material tangent is $(1,-a)$. The formulas above give $L-aM=2a,\ M-aN=2$. Thus $E'=E[\omega]_\times$ and $F'=E v$, with
$$ \omega=(2/D,-2a/D,-\sigma_y-a\sigma_x),\qquad v=D(1,-a,0).$$
On the vertical characteristic $y=t,\ x=-\int_0^t b$ the pair is
$$ \omega=(2b/D,-2/D,\sigma_x+b\sigma_y),\qquad v=D(-b,1,0). $$
These identities depend only on the one signed trace on the chosen curve and provide an independent directed three-dimensional test.

On a cell of length $h$, take exact dyadic centers $\omega_0,v_0$ of enclosures of the two speeds. Let $e_\omega,e_v$ bound the norms of their differences throughout the cell. The nominal frame uses its exact Rodrigues increment and the nominal position uses $hE_{\rm nom}\exp(h[\omega_0]_\times/2)v_0$. Bi-invariance of rotation angle shows that the terminal angle error increases by at most $h e_\omega$. Throughout this cell the angle from the nominal midpoint frame is at most $\theta+h e_\omega+h|\omega_0|/2$, with $\theta$ the accumulated error at entry. Consequently the position-error increment is bounded by $h[e_v+\sup|v|(\theta+h e_\omega+h|\omega_0|/2)]$. Directed Arb operations enclose the nominal products and all error bounds.

At step $1/10000$ the [four-curve development](../scripts/r940_develop_the_four_true_incoming_characteristic_curves_and_certify_their_changed_spatial_chords.py) retains 327 audited positions including the pole. All lie inside the required physical disk and the accumulated position error stays below .000209224. At negative vertical label $-.8$ the true position and normal differences from the original exceed .18700805 and .53197428. Between this label and the negative horizontal label $-.82$, half the absolute difference of the two true spatial chord lengths exceeds **.07047518**. For every Euclidean congruence between the realizations this last quantity is bounded by the larger endpoint position error, by the triangle inequality. The inequalities in the opening statement follow. A minimal immersion on the entire disk is real analytic in these conformal coordinates by harmonicity, and would equal the original everywhere since they coincide on the central open square. Hence the new realization is nonminimal.

Run **47653685001**, job **146095151034**, artifact **15988943174**, 39271 bytes, SHA-256 **5aabb456166e5fe8a1bd51e8c75d5441749ec2bf335011b6e65979e5d5543493**.

## Stronger body radii and a different computed intermediate disk

The curvature and chord theorem above uses the fixed 32-coefficient source. Its earlier middle placement passed a weaker set of comparisons at radius .397. For the original small complete initial body the necessary radius is at least .46351754. Using only .463, the unchanged 32-coefficient middle placement violates the expanded 448-by-1088 sampled body constraints by .21973097, including .07046483 in a physical upper chord bound. The old 73-by-646 points alone give an opposite-sphere penetration .17063566. Run 47652042171, job 146090075378, artifact 15987789579, SHA-256 72a215a3d42c6f6a4d4d66f6f3fb6c9646a39382ec2bf31fd303f9aaeef75304.

A distinct 48-coefficient disk and six-degree-of-freedom proper pose were then fitted using both sets of material comparisons, direction-dependent tangent losses and finite curvature observations. Eight actual nonlinear steps reduced the combined working maximum from .21973475 to .15763529. Two independent higher-resolution developments required enlargement only in the $-,+$ sector, to 1.106 and 1.122. They give .15762920 and .15763114. The new physical curvature samples reach 2.12202817. These are finite numerical results for a second object which still violates the necessary constraints. They do not constitute a new complete surface. Their retained sources and outputs allow any different initial path geometry to be tested without repeating these eight moves.

The [strong-radius fitter](../scripts/r940_fit_the_large_characteristic_saddle_at_its_necessary_thickness_on_all_strong_middle_phase_material_comparisons.py) is run 47652863928, job 146092614248. It retained eight actual steps in artifact 15988928921, 3844465 bytes, SHA-256 ba51428b1f17a9366a61c5e7801de14d5b095ceebe4f5a041b4be434886b91f2. Its first independent read met the original source boundary. The [two completed independent readouts](../scripts/r940_complete_the_independent_necessary_radius_readouts_of_the_eight_saved_nonzero_saddle_steps.py) restore that artifact and extend the required sector in run 47653584054, job 146094840991, artifact 15989057541, 32354288 bytes, SHA-256 58dfd62d126177b6eee26ac9843655e340cf6511e291413c4226046c439ec7d6.

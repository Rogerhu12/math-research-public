# One returned coherent motion fails every common metric at the required accuracy

Consider the strong sphere with the actual coherent polynomial-integral position and the coefficient array `7f39be47e399de33287d0856139cbb5ff5267ae8dd898e887463a2e9c59ac9cb`. Physical time is $t=1-s$. Write $h_0$ for its compact first form and $h_1$ for its wide first form. The time path and material identification are fixed in this result. The reference state has $h_1=g$ exactly by its position formula.

**At one material label, even a newly chosen common metric has relative operator error greater than $10^{-4}$.** The positive-width normal-ball test also gives an absolute upper bound $0.048$ on the radius of any embedded normal tube of the images in its time interval.

## The two endpoint forms

Use the cube label $(2,-1,-0.540411764705882,0.042823529411765)$. Its true material ray meets the open lower planar part of the rounded prism. The two unscaled material coordinates of the intersection lie inside $(-.268,-.267)$ and $(.005,.006)$, strictly inside the longitudinal and lateral hinge thresholds. The third coordinate equals $-R$. On this chart the ray multiplier is constant. The wide reference separates into a curve in the first and third coordinates and its unchanged second coordinate. Consequently $g$ is diagonal in the two cube-coordinate directions here.

For $\nu=\nabla F$ of the defining material level, put $T(B)=|\nu|^2\operatorname{tr}B-\nu^TB\nu$ on ambient tangent-form representatives. This is $|\nu|^2$ times the Euclidean trace of their restrictions to the tangent plane. Positive semidefinite tangent forms have nonnegative $T$. Put $e=10^{-6}$. At $s=1$ the published outward two-jet evaluation gives

$$
 T(h_0-(1-e)g)<-.024834,\qquad T((1+e)g-h_0)<.025057.
$$

Adding these inequalities gives $2eT(g)<.000223$, so $T(g)<111.5$. In particular

$$
 T(h_0-(1-.0002)g)<-.024834+.000199(111.5)<0.
$$

There is a nonzero tangent vector $v$ with $h_0(v,v)<(1-.0002)g(v,v)$. If a positive definite form $M$ had relative operator error at most $10^{-4}$ at both endpoints, the two Loewner bounds would give $h_0\ge (1-10^{-4})M\ge [(1-10^{-4})/(1+10^{-4})]g$. Its scalar factor exceeds $1-.0002$, a contradiction. This uses only two endpoints and the original material label.

The contradiction also covers the three component tests with tolerance $e$ when component $ij$ is normalized by $\sqrt{M_{ii}M_{jj}}$ in this chart. For either endpoint the quadratic error on $w$ is at most $2e\sum_i M_{ii}w_i^2$. Also $M_{ii}\le g_{ii}/(1-e)$ by the wide-end diagonal tests. Since $g$ is diagonal here, the two endpoint inequalities would imply $h_0(w,w)\ge[1-4e/(1-e)]g(w,w)$, again contradicting $v$. Keeping these same positions and changing the common tensor alone therefore cannot qualify them.

## An actual ordered chord

Set $t=1-s$ for $s\in[.7899847412109375,.7900152587890625]$. Use the two distinct positive third-face material labels with first free coordinate $.8037049589725231$ and second free coordinates $.5597708310739475$ and $.5647708310739475$. In each order, the implicit level derivative and the physical cofactor give a nonzero unnormalised normal $c$. After division by the same positive squared material scale, denote the signed ball expressions at radius $R_*=.082$ by $M_+,M_-$. Their mean $A$ is $|c|$ times the squared physical chord divided by that scale. The source printed the following outward intervals. The arguments below only round their upper endpoints upwards.

| Source | Satisfied sign | Violated sign |
| --- | --- | --- |
| Smaller second coordinate | $[.64038,.76277]$ | $[-.32816,-.20577]$ |
| Larger second coordinate | $[.63334,.75511]$ | $[-.32509,-.20332]$ |

These are enclosures of the true chord and true material normals over the entire indicated time interval. The quadrature observations used to locate the pair are independent of these enclosures. In both orders $0<A<.28$ since $2A=M_++M_-$. The violated expression is $A-B<-.203$ with $B$ proportional to radius. The critical radius for this pair is thus $R_*A/B<.082(.28)/(.28+.203)<.048$. The tangent-ball necessity proves the asserted reach ceiling whenever the image is an embedded surface. No assumption that $.082$ equals one tenth of the physical diameter enters this absolute bound.

The same run proves immersion on both inspected true material cells. On the occupied positive-width cell at the first label of this pair, both relative stretch tests and one signed curvature test fail throughout. At the compact endpoint the negative determinant of the other signed curvature row also gives a strict failure there. Each conclusion concerns the recorded position family. Both physical shape fields can change in a subsequent trial.

## The public return

Six visits produced 24 complete numerical trials and zero retained changes. The new exclusive cost was 1,328,804,094,663 ns. The sampled maximum relative Gram error was $0.6366313042940772$ at physical time zero. The sampled maxima of $\tau|\kappa|$ and of the ordered normal-ball ratio were $2.2607156254994556$ and $2.2334756757416927$, both at physical time $0.20999999999999996$. For the former one-ulp-separated labels with last coordinates $.036$ and $.036000000000000004$, both orders on the wide endpoint returned $0.7809523809523812$ under the integrated small-chord evaluation.

The unchanged endpoint had continuous diameter upper bound $452911700396867/554153860399104$, registered material displacement-to-diameter lower bound $58112484018885721202893534041426153/159354137901489683321784893440000000$, and independently positive image displacement lower bound $24413379681600925/283726776524341248$. These endpoint statements coexist with the strict failures above. The official archive 15462866064 contains 338,853 bytes and has SHA-256 `d551f50f88dcb5143251d1894d28b57d3a217903617bbb47b7a2c979d6edcef2`. The source commit was `6cccab2f12ed8b0ae0fd0518c7f194ee842ce8cd`, job 142461571438 completed at 07:23:21 UTC on 1 December 2026. [Public run and outward bounds](https://github.com/Rogerhu12/math-research-public/actions/runs/46594933194)

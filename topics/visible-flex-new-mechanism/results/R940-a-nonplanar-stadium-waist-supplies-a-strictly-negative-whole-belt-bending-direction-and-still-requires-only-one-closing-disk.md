# A nonplanar waist supplies a strictly negative whole-belt bending direction and still permits one-cap closure

Take the $d=.18$, $W=.30$ [constant negative-curvature stadium belt](R940-weighted-angular-derivatives-continue-the-whole-stadium-cauchy-belt-until-an-explicit-amplitude-bound.md). A space-curve waist supplies a free torsion function in addition to the curvature of the planar waist. The central gluing uses one upper disk. The specific torsion direction below has strictly negative linearized Herglotz integral on the **entire** initial half-belt, so its effect on a prospective full cap survives propagation away from the waist. This supplies boundary controls for the [asymmetric fixed cap metric](R940-a-one-sided-cut-breaks-the-intrinsic-stadium-cap-half-turn-without-sacrificing-the-whole-normal-tube.md). Solving the disk's complete metric equations remains open.

## Exact Cauchy data and central closure

Use the true arclength $s$, period $L$, tangent angle $\theta$, planar unit tangent $e=(\cos\theta,0,\sin\theta)$ and $\kappa=\theta_s=1/R(\theta)$. Let $f(\theta+\pi)=-f(\theta)$ and $\sin\phi=\varepsilon f$. Replace the unit tangent by $\widetilde T=\cos\phi\,e+\sin\phi\,e_y$. Its integral has a unique centered primitive $\widetilde C(s+L/2)=-\widetilde C(s)$. This is an actual closed unit-speed spatial curve. With primes denoting $\theta$ derivatives, its curvature and signed torsion are
$$
 k=\kappa\sqrt{\cos^2\phi+(\phi')^2},\qquad
 m=-\kappa\frac{\cos\phi\,\phi''+\sin\phi\,(\cos^2\phi+2(\phi')^2)}
                  {\cos^2\phi+(\phi')^2}.
$$
These follow by differentiating the tangent on the unit sphere and evaluating $\kappa\det(\widetilde T,\widetilde T_\theta,\widetilde T_{\theta\theta})/|\widetilde T_\theta|^2$. Set $N=\widetilde T_s/k$, $V=N\times \widetilde T$. The frame at $v=0$ is $(\widetilde T,V,N)$, and the genuine geodesic Cauchy data for $g=dv^2+\cosh^2(dv)\,ds^2$ are $k$, $m$ and $n=(m^2-d^2)/k$. The two initial tangent variables in the earlier transport are $(d+m)/k,(d-m)/k$; both are positive for $|m|<d$. The weighted derivative estimate gives a smooth periodic solution wherever its comparison is finite, and works on the full compact target width for sufficiently small $\varepsilon$. The closed actual initial frame and position give the identity frame monodromy and zero translational period everywhere by flatness. Piecewise $C^3$ angular controls with continuously matching third derivatives already give $C^2$ immersions. Smooth controls follow by approximation or by beginning with a smooth $f$.

Since $T,N,k,n,m,V$ have respective half-period parities $-,-,+,+,-,+$, a whole upper-disk family that matches these initial data glues exactly to the centrally inverted lower family
$$
 F_\tau(s,v)=-Y_\tau(s+L/2,-v)\quad(v\le0).
$$
Both mixed derivatives agree and $F_{vv}=nN$ agrees across the waist. Pull back the fixed upper metric by this same material involution to obtain the fixed lower metric. This solves the matching across the waist even when its curve is nonplanar. The Herglotz flux across the waist remains zero: $X\cdot V$ is odd, $X\cdot T$ is even, $k$ is even and $m$ is odd under the material half-period. Its complete integral vanishes.

At $\varepsilon=0$ the curvature derivative is zero and $\dot m=-\kappa(f''+f)$. Every smooth anti-periodic torsion control with $\int\dot m\,e\,ds=0$ is attained by this equation. The two kernel directions $\cos\theta,\sin\theta$ can then enforce $\int f\,ds=0$ on both first and second material quarter-arcs: their integrals are precisely the rows $(A_\tau,b_\tau)$ and $(-A_\tau,b_\tau)$ of the planar endpoint-displacement matrix, with nonzero determinant. Anti-periodicity enforces the other two arcs as well. The four actual waist marks stay at the same vertical height for **finite** $\varepsilon$, while their horizontal changes are bounded by $L\varepsilon^2\|f\|_\infty^2$. This leaves the strict macroscopic material displacement bound of the original stadium waist intact for sufficiently small controls. If an additional material phase translation is imposed, the quarter integrals for fixed labels must be evaluated on the corresponding shifted intervals. The archived shifted numerical fields compensate the geometric axes; their fixed labels can instead be preserved by the finite-dimensional chord corrections in the [complete-cap compatibility calculation](R940-exact-waist-controls-and-membrane-compatibility-through-second-order-on-the-complete-asymmetric-stadium-cap.md).

## One strict negative direction through the entire half-belt

At phase zero put $\theta_0=\pi/2+.04$. On $|\theta-\theta_0|\le.7$ use the bump
$$
 f_b=\sin^4\!\left(\frac{\pi(\theta-\theta_0+.7)}{1.4}\right).
$$
Put its negative at the antipodal interval and zero elsewhere. Add the two kernel tilts just described and divide by $25$. For this specific input the entire $0\le v\le.30$ collar exists for all $|\varepsilon|\le.004$ and all planar phases, including the three phases and four nonzero amplitudes in the saved fields. Indeed the two initial quarter lengths are each below $5.005$ and $\min(A_\tau,b_\tau)>1.33$. Each rigid-tilt compensating coefficient has magnitude below $3.77$. From the explicit trigonometric bump and division by $25$ one obtains $|f|<.35$, $|f'|<.44$, $|f''|<1.12$. Hence $|\sin\phi|<.0014$, $|\phi'|<.00177$, $|\phi''|<.00449$, and $|m|/\kappa<.006$. The two initial tangent variables lie in $(.173,4.147)$. The upper comparison $\sin(\max(A,B)(v))\le\cosh(.18v)\sin(\arctan4.147)<.975$ keeps the transport strictly hyperbolic with bounded coefficients; the lower angle is nondecreasing. For $U=(p+q)A_s$, $V=(p+q)B_s$ the transport derivative obeys $D_+U=\alpha[(1+pq)U+(1+q^2)V]$ and $D_-V=\alpha[(1+p^2)U+(1+pq)V]$. Its bounded-data linear Grönwall estimate prevents gradient blowup through the full width. This gives real periodic fixed-metric immersions at these finite amplitudes. It does not certify numerical error of their stored sampled representations.

These finite hard collars already preserve the curvature and support inequalities needed by a prospective closed star-shaped completion. Since $.173<p,q<4.39$, the exact two principal curvatures $d\cot((A+B)/2)$ and $-d\tan((A+B)/2)$ have magnitudes below $1.041<1/.955$. The centered primitive changes the initial waist position by at most $(L/4)\sup|\widetilde T-T|<.0071$. The explicit normal and meridional frame give $|N_\varepsilon(0)-N_{\rm old}(0)|<.00178$ and $|V_\varepsilon(0)-e_y|<.00319$. Therefore $h_0>1.323$, $|\widetilde C\cdot V_\varepsilon(0)|<.0213$, $|\widetilde C|<4.432$, using the original minimum support $1+22/65$ and maximum position norm below $4.424$. In the propagated frame $|m|\le.18$, $|n|\le.7902$ imply $|N_v|<.811$ and $|T_v|\le.18$. The dot products of $N(v)$ with its initial frame are bounded by $N(v)\cdot N(0)>.9704$, $|N(v)\cdot T(0)|\le.054$, $|N(v)\cdot V(0)|<.244$. Finally, $|\int_0^v V(t)dt\cdot N(v)|\le.811v^2/2$, since $V(t)\cdot N(t)=0$. Thus the outward support stays above $1.323(.9704)-4.432(.054)-.0213(.244)-.811(.30)^2/2>.997$ on every such finite collar. This provides two physical inequalities on the entire moving hard piece. A closed completion must satisfy its own global regularity and curvature bounds.

Denote by $a=\dot A$, $b=\dot B$ the first variations in the two characteristic angles at fixed material $(s,v)$. Initially
$$
 a_0=-\frac{f''+f}{1+d^2R^2},\qquad b_0=-a_0 .
$$
The kernel tilts do not enter these initial data. On the enlarged angular intervals $|\theta-\theta_0|\le.86$ and their antipodes, $|\cos\theta|\le\sin(.90)<.79$. Thus $1\le R<1.000007$ and $|R_\theta|<.00051$. The local comparison of the original angle equations and the weighted derivative inequality apply there with $\max dR<.180002$. On the characteristic domain of these initial intervals one has
$$
 d\le p,q<.181,\qquad |A_s|,|B_s|<.000096 .
$$
For locality, extend the initial radius constantly past each endpoint with the same arbitrarily slightly enlarged first derivative bound, using a short smooth transition. The resulting solution has speeds at most $.181$ and agrees with the original one in the interior cone by uniqueness. The support of the linearized data expands by at most $.181(.30)$ in arclength; another such margin suffices to evaluate the underlying base field. As $R\ge1$ and $.7+2(.181)(.30)<.86$, both supports stay inside these cones. Equivalently apply the comparison to characteristic triangles restricted to these initial intervals.

The exact linearized equations are
$$
 D_+ a=(\alpha-A_s/P)(1+q^2)b,\qquad
 D_- b=(\alpha+B_s/P)(1+p^2)a .
$$
Each coupling magnitude is below $.0103$ and the spatial derivative of either characteristic speed is below $.00011$. Write $F=\|a_0\|_{L^2(ds)}>0$. The elementary Fourier norm gives $\|(a_0)_s\|_2<7.3F$. Indeed before multiplication by $(1+d^2R^2)^{-1}$ the function $f_b''+f_b$ has the form $c_0+c_1\cos(kt)+c_2\cos(2kt)$, $k=2\pi/1.4$, $c_0=3/8$, $c_1=-(1-k^2)/2$, $c_2=(1-4k^2)/8$. Its squared derivative-to-function norm ratio is $k^2(c_1^2+4c_2^2)/(2c_0^2+c_1^2+c_2^2)<7.20^2$. The preceding $R,R_\theta$ bounds give the stated $s$-coordinate bound including the weight. Normalization and antipodal duplication preserve the ratio.

Along either transport flow, the $L^2$ operator norm up to depth $.30$ is at most $\exp(.00011(.30)/2)$. Duhamel gives $\max(\|a\|_2,\|b\|_2)\le \exp((.0103+.00011/2)v) F$ and the difference from pure transport is less than $.0032F$. It follows that both norms exceed $.9967F$. The two flows have opposite directions, each shifting a point by at most $.181v$. For a one-sided foot map $\psi$ with displacement at most $\delta$, $\|f\circ\psi-f\|_2\le\delta\|f'\|_2$ by Cauchy–Schwarz on $[s-\delta,s]$ (or its right counterpart) and integration in $s$. Therefore $\|a+b\|_2<(2(.181)(.30)(7.3)+.0064)F<.8F$.

Use the actual outward support $h=X\cdot N_{\rm out}$ of the planar-initial solution and set
$$
 w=2hP\frac{4d^2(1+p^2)(1+q^2)}{(p+q)^2}.
$$
On the support of these variations $2.4<h<5$. For the lower bound the waist support is at least $A\cos(.90)$ using the retained long extreme point. The change of the unit normal from its waist value is at most $d\sqrt{1+.181^2}(.30)<.055$. The position is $\Gamma+v e_y$ within $d(.181)(.30)^2/2$, and $|e_y\cdot N|\le.055$. The upper bound follows by the triangle inequality from the waist bound and unit meridional speed. In particular $5.05<w<10.70$. At every $0\le v\le.30$ the exact tangent Herglotz density integrated over the periodic waist satisfies
$$
 \int w a b\,ds
 =\tfrac12\int w\big((a+b)^2-a^2-b^2\big)\,ds
 <\tfrac12\big(10.70(.8)^2-2(5.05)(.9967)^2\big)F^2
 <-1.59 F^2 .
$$
This is the second-order coefficient of $\int( h_0+h_\varepsilon )\det(S_0-S_\varepsilon)dA$ at zero. It is negative on the whole half-collar, with integral below $-.477 F^2$. An arbitrarily small smooth mollification of the angular control preserves strict negativity, by the same $L^2$ inequalities and convergence of the derivative-to-function ratio.

A planar stadium variation and a material phase shift are even in the upper half-period representation, while this torsion variation is odd. On their common unperturbed collar the cross term of the quadratic integral vanishes by periodicity. Thus any positive quadratic collar stress of such a planar direction can be canceled at this scalar level by a suitable multiple of the torsion direction. On an upper cap with half-turn symmetry the linearized matching problem also splits by that symmetry, and the odd variation cannot directly cancel an even first-order residual. The genuinely asymmetric upper cap removes that enforced splitting. Cancellation of this one integrated obstruction is not a solution of the cap boundary-value problem.


## Actual finite fields

Run **47695674616**, job **146227961999**, stores four genuinely distinct waists on each of the three phases, using the same fixed negative-collar metric. Archive **16006438643** has 39,224,650 bytes and SHA-256 `bbfb47dd785a0744c08e1188b01d5a69ecda53f03718a5e007aa0501453447f1`. Source commit `99c4757fabee2bbc9590548a07343d8e48289dd0` and source blob `000ec96954ebd4b58cbaf95a7648051bd96549bd` implement the exact Cauchy inputs and numerical propagation. The fine and coarse values of the full half-collar quadratic integral were as follows.

| Phase | Angular points 1024 | Angular points 512 |
| --- | ---: | ---: |
| 0 | −.9902565266 | −.9902608783 |
| .025 | −.7989732080 | −.7989730512 |
| .10 | −.5611374745 | −.5611390085 |

The accumulated material/frame residuals over the true finite trajectories stayed below $6.86\cdot10^{-7}$ on the reported fine samples. The maximum difference of the two grids for the first variation of all six position jets was $.00290$. Each phase file stores the four signed amplitudes in order $(-.004,-.002,.002,.004)$, the actual six jets ordered $(X,X_v,X_s,X_{vv},X_{vs},X_{ss})$, actual outward normals, the shape matrices with the opposite inward convention, and Richardson derivatives at amplitude zero. The material label shift $\eta=.32\tau/.95$ is already applied. The three numerical integral values are sampled computations; the all-width strict sign proved above applies to phase zero. The exact collar curvature and support estimates apply to all four finite amplitudes without relying on sampling.

[Reproducible source](../scripts/r940_develop_a_centrally_antisymmetric_space_waist_and_its_torsion_response_on_the_complete_negative_stadium_belt.py) · [Run and artifact](https://github.com/Rogerhu12/math-research-public/actions/runs/47695674616)

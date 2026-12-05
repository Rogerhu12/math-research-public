# A fixed-width negative-curvature belt on the same visible disk, with a retained flat collar

**Proved, intermediate.** Keep a fixed sufficiently small positive gluing parameter in the [exact flat shoulder](2026-12-06-e68bc6c3-amplitude-flat-shoulder.md). There is another single embedded $C^2$ polar disk on $0\le r\le .83$, identical to it for $r\le .67$, whose metric has exactly constant $K=-h^2<0$ throughout $.68\le r\le .83$ for a fixed $h>0$. Its inner flat collar still includes $.61\le r\le .67$. Its whole-image quarter-turn support gap remains $>.315$, and all ordered point pairs still satisfy the radius $.16$ surface-normal ball inequality. The width of the negative belt is prescribed before $h$: its strength can be any sufficiently small fixed $h^2$, with no numerical lower bound supplied here. The outer trace has positive angular normal curvature on the entire circle, including this hyperbolic belt. A second regular pole, a genuine fixed open patch on a completion, and the remaining closed-surface normal-ball pairs remain open.

## Entry from the actual flat collar

Write $s$ for meridian arclength and $a(s)=r$ for the orbit radius. On the flat collar $a_s=1/\sqrt{E_c}>0$. Fix $r_b=.67$ and choose a small $0<d<.005$. On $r_b\le r\le r_b+d$ choose
$$
 k(r)=a_s(r)^2=E_c^{-1}+2h^2\int_{r_b}^r t\,(t-r_b)/d\,dt .
$$
The radial metric coefficient is $E=1/k$, and $K=-k_r/(2r)=-h^2(r-r_b)/d$. It matches the old flat metric in value and first derivative. Continue with exactly $K=-h^2$ from $r_b+d$ to $.83$, so $k(r)=k(r_b+d)+h^2(r^2-(r_b+d)^2)$ there. This second join also matches metric first derivatives.

At $r_b$ the original flat shoulder is analytic, has positive $N_z$, and has positive angular normal curvature $C$. In particular the complete angular height Cauchy denominator is positive. Apply the same scaled Darboux Cauchy construction used in the preceding shoulder, now with $\xi=(r-r_b)/d$. Its right side is $d$ times a bounded analytic function of $\xi,\theta$ and the height data and first angular derivatives, uniformly for small $d,h$. Indeed $k$ is the above cubic polynomial in $\xi$ with denominator bounded away from zero, and $k_r=2h^2 r\xi$ is uniformly bounded even in a fixed complex disk in $\xi$. The majorant of the shoulder proof permits one fixed $d<.005$ and all sufficiently small $h$. Its convergent recursion gives continuous dependence on $h$ with all fixed angular derivatives on smaller complex neighborhoods. At $h=0$ it agrees by uniqueness with the actual continued flat shoulder. The two-jets match at the initial edge by the unscaled Darboux equation. At $r_*=r_b+d$ the periodic exact exit data for the orthonormal second form converge smoothly in angle to the flat ones. Their $C>0$.

## Real characteristic continuation to the fixed final radius

In the oriented orthonormal meridian/parallel frame denote the second form entries by $A,M,C$. The Gauss and Codazzi equations are
$$
 A=(M^2-h^2)/C,\quad
 C_s=M_\theta/a+(a_s/a)(A-C),\quad M_s=A_\theta/a-2(a_s/a)M.
$$
On the constant negative belt put $\lambda_\pm=(M\pm h)/C$. Substitution, including the angular derivatives of $1/C$, gives
$$
 (\partial_s-\lambda_\mp a^{-1}\partial_\theta)\lambda_\pm
 =-(a_s/a)\lambda_\mp(1+\lambda_\pm^2).
$$
In the fixed material clock $r=a$, the two transport speeds are $-\lambda_\mp/(r\sqrt{k})$ and the sources are $-\lambda_\mp(1+\lambda_\pm^2)/r$. They are real, smooth and bounded near the reference, uniformly in $h$. The coincident $h=0$ speeds cause no division in these two equations. The reference solution there is $\lambda_+=\lambda_-=M_0/C_0$ on the whole explicit flat shoulder. It is smooth on the closed cylinder $[r_*,.83]\times S^1$, since the ruling Jacobian has the strict positive bound of the shoulder proof, and $C_0>0$ throughout.

For completeness, stability up to this fixed end can be seen directly from characteristics. For a smooth diagonal real system $U_{i,r}+c_i(r,U)U_{i,\theta}=F_i(r,U)$, subtract the reference equation and transport the difference with the true speed. Its source is the difference of the two $F_i$ minus the speed difference times the reference angular derivative. Differentiating once adds a bounded multiple of the derivative difference and $\partial_\theta c_i$ times that difference, plus terms controlled by the value difference and the fixed reference second derivative. While the $C^1$ difference is at most one, Gronwall along the true scalar characteristics bounds the suprema of the value and first derivative differences by a uniform constant times the initial differences and the coefficient differences in the two problems. These tend to zero here. The smooth initial solutions exist locally by solving successive scalar transports from the previous iterate: on a short interval the differentiated transport bounds give a common first and second derivative bound, the value differences contract by the integrated Lipschitz bound, and the uniform second derivative bound gives convergence in $C^1$. Higher derivatives propagate by differentiation, since the next differentiated equations are linear in the highest derivatives with bounded lower coefficients; their bounds only require the already bounded first derivatives for continuation and the previously bounded lower derivatives. The closeness estimate improves the bootstrap all the way to $.83$, and repeating the differentiated difference estimate gives convergence in every fixed angular order. This reasoning does not use a gap between the two characteristic speeds.

To recover the full second form uniformly, put $p=(\lambda_++\lambda_-)/2$, $v=(\lambda_+-\lambda_-)/(2h)$. Algebraic subtraction of the two equations gives the exact scalar equation
$$
 (\partial_s-(p/a)\partial_\theta)v
 =[-p_\theta/a+(a_s/a)(1-\lambda_+\lambda_-)]v .
$$
Its initial value is $1/C(r_*,\theta)>0$. The characteristic exponential preserves positivity and converges uniformly (and in angular derivatives) to the corresponding $h=0$ transport. Substituting the flat $K=0$ equations verifies that the limit is exactly $1/C_0$. Thus $C=1/v$, $M=p/v$, $A=(M^2-h^2)/C$ converge to the original flat tensor throughout. Conversely, these definitions and the two transport equations give the full Gauss–Codazzi equations for $h>0$ by reversing the algebra.

Integrate the Gauss–Weingarten equations from the actual developed exit frame and rim. Gauss–Codazzi supplies compatibility; integrating radially and differentiating angularly shows that the angular equations persist from the matching rim. Periodicity and full translational closure follow from the periodic data and radial uniqueness. The spatial maps join through two derivatives, since metric first derivatives and all three entries of the second form agree at $r_*$. They converge in $C^2$ to the same true flat-shoulder disk on the appended compact region. Its upward normal, positive projected turning and convex nested parallel foliation persist by strictness. Likewise $k_*/N_z<6.25$ everywhere persists, with the enclosed original pole unchanged. The vertical-section comparison gives the requested pairwise ball inequality. By continuity of compact-set support under the uniform spatial convergence, the strict $>.315$ quarter-turn gap also persists. The construction changes the metric to a new rotational one, common to its own quarter-turn phase family.

# A finite exact translation saddle with the opposite sign in the closed common-metric identity

Let two oriented closed immersions induce the very same material metric, let $S_i$ use $B_{ab}=N_i\cdot F_{i,ab}$, and put $D=S_1-S_0$, $h_i=(F_i-o_i)\cdot N_i$. The origins $o_i$ may be chosen independently. Codazzi makes $\operatorname{cof}(D)$ divergence free. Since $\det S_1=\det S_0=K$, one has $\operatorname{cof}(D):S_i=(-1)^{1-i}\det D$. The covariant Hessian of $|F_i-o_i|^2/2$ equals $g+h_iB_i$. Integrating its difference gives
$$
 \int_M(h_1+h_0)\det(S_1-S_0)\,dA=0.
$$
For $C^2$ immersions the conserved tensor is continuous and Codazzi holds distributionally. The integral follows by testing with the $C^1$ gradient of the difference, using $C^1$ approximation on the compact surface. This argument concerns the exact common metric. A residual in the three Gram entries alone does not give a bound on the corresponding integrated curvature residual.

On a positive Gaussian curvature component with both shape operators of the same definite sign, equal determinants imply $\det D\le0$ by congruence with a positive matrix of determinant one. The same branch of rank-one semidefinite tensors has $\det D\le0$ on a flat open set. Thus whenever $h_0+h_1>0$ throughout, any strictly negative contribution must be compensated on a different portion of the complete material surface. For a family differentiable in the second fundamental form, the infinitesimal version is $\int h_0\det\dot S_0\,dA=0$. At $K=0$ the infinitesimal determinant cannot be positive: if $S_0\ne0$ the missing principal diagonal derivative is zero, and if $S_0=0$ then $\det S_t=0$ gives $\det\dot S_0=0$. With positive support a positive infinitesimal contribution therefore needs a genuinely negative-curvature part. At two separated finite times a flat component can in principle have changed its signed branch. The sign conclusion makes an explicit support assumption. Reach alone gives no such assumption.

For the eccentric positive-outlet donor, in the orthonormal polar frame the time difference has
$$
 \det D=-4c(s)^2\sin^2\tau,\qquad
 \int_0^b c^2P\,ds=P'(b)-1+C^2\int_0^bPw^4\,ds>1.00118.
$$
This includes its whole material disk, including its negative-curvature central region. At $\tau=\pi/4$ the unweighted negative integral exceeds $12.58$. It is less than $16.31$: the saved radial enclosure gives $ds/dP<1.001$, $w=(1-.17P^2)^{-1/2}$ and $P'(b)<2.001194$, so $\int Pw^4ds\le1.001[(1-.17\,2.05^2)^{-1}-1]/.34$. For the second positive CMC disk the clock $\gamma=1$ adds at most $4\pi(.462198)^2(.75)^2/2<.76$ to the absolute integral. The clock $\gamma=0$ leaves its material shape operator fixed. Relative poses, including the exterior rotation, do not change these unweighted numbers. [Exact disk geometry and physical fields](R940-two-independently-clocked-positive-exits-have-a-strict-entire-rolling-ball-and-initial-diameter-window.md)

### An exact finite component

Use the material square $|x|,|y|\le\pi/4$, $e=.0999$, $p(x)=e\sin2x$, $q(y)=-e\sin2y$ and $.1\le\lambda\le10$. With all primitives based at zero set
$$
 A=\sqrt{1-\lambda^2p^2},\quad B=\sqrt{1-q^2/\lambda^2},\quad d=\sqrt{1-p^2q^2},\qquad
 F_\lambda=\left(\int A\,dx,\int B\,dy,\lambda\int p\,dx+\lambda^{-1}\int q\,dy\right).
$$
The six full traces are $F_\lambda$, $(A,0,\lambda p)$, $(0,B,q/\lambda)$, $(-\lambda^2pp'/A,0,\lambda p')$, zero, and $(0,-qq'/(\lambda^2B),q'/\lambda)$. The complete metric has $g_{xx}=g_{yy}=1$ and $g_{xy}=pq$ at every parameter. Its upward normal is $(-\lambda pB,-qA/\lambda,AB)/d$. Writing $v_\lambda=\lambda B/A$, the covariant second form is diagonal with entries $p'v_\lambda/d$ and $q'/(v_\lambda d)$. On the open square $K=p'q'/d^4<0$. For two parameters $a,b$,
$$
 \det(S_b-S_a)={-p'q'\over d^4}
 \left({v_b\over v_a}+{v_a\over v_b}-2\right)>0
$$
where the curvature is strictly negative and $a\ne b$.

To verify thickness on the entire square, extend the same $p,q$ periodically to both real lines. The bound $|p'|/\sqrt{1-\lambda^2p^2}\le2e$ and its $q$ analogue give
$$
 |S|\le {20e\over (1-e^2)\sqrt{1-e^4}}<2.019.
$$
The initial horizontal coordinates are global increasing proper coordinates because $A,B\ge\sqrt{1-.999^2}>0$. For $|t|\le .49$, horizontal projection of $F_\lambda+tN_\lambda$ is a proper local diffeomorphism: its Jacobian has the sign of $N_z\det(I-tS)>0$, and the projected map differs by a bounded vector from the original proper map. It is a covering of $\mathbb R^2$ of one sheet. At fixed horizontal coordinate the offset height differentiates with respect to $t$ as $1/N_z>0$. Properness of the central graph ensures a finite closest point for each world point. The nested graph leaves give a unique closest point inside the open normal tube. At the extreme two leaves their signed distance to the graph is $\pm.49$; signed distance to the oriented separating graph is globally 1-Lipschitz. Thus the two opposite centers for arbitrary feet are at least $.98$ apart and each point/center pair obeys the ordinary $.49$ ball bound. All these pair inequalities restrict to the closed square. They do not require a separate smoothness claim for the four trimmed corners as intrinsic boundary points.

At $a=.1,b=10$ change variables from $x,y$ to $p,q$. Let $L=10$, $\alpha=Le=.999$. The ratio $v_b/v_a$ is at least $L^2(1-\alpha^2/L^4)/[\sqrt{1-L^2p^2}\sqrt{1-L^2q^2}]$. Since the ratio exceeds two and $d^{-3}\ge1$,
$$
 \int_{\rm square}\det(S_b-S_a)\,dA
 \ge(1-\alpha^2/L^4)\,4\arcsin^2\alpha-8e^2>9.23.
$$
For the last elementary bound one can use $\sin(1.526)<.999$ (the degree-nine alternating Taylor upper polynomial at $1.526$ suffices). Two such components have unweighted positive integral exceeding $18.46$. Spatial rescaling by $l$ leaves this integral unchanged, multiplies all ball radii and material lengths by $l$, and divides every principal curvature by $l$. In particular $l=.77$ gives two-ball radius $.3773$ and side length $.77\pi/2$. A concrete first clock is $\lambda(\tau)=.1\,100^{\tau/T}$ for $0\le\tau\le T$, where $T=.70$ or $\pi/4$. All positions and derivatives are continuous even at the ends of this interval. This calculation gives finite physical components with the correct sign and scale. Their signed **weighted** contribution depends on the chosen normals and actual positions, the global hard-ball diameter and cross-prices require the same poses, and a complete same-metric surface must satisfy the identity at *every* pair of times. The remaining seams and their shared metric are substantive conditions.


### Boundary flux and arbitrary support origins

There are two vector identities as well. On an oriented material piece $U$ with outward material conormal $\nu$,
$$
 V_i(U):=\int_U N_i\det D\,dA
  =(-1)^{1-i}\int_{\partial U}dF_i\!\left(\operatorname{cof}D\,\nu\right)\,dl,\qquad i=0,1 .
$$
Indeed the covariant Hessian of each coordinate of $F_i$ is its corresponding normal coordinate times $B_i$. The divergence proof used above applies componentwise. In particular the two vector integrals both vanish on any closed completion, whatever the origins or support signs. For the scalar load relative to two origins one can likewise use the boundary integral of $\operatorname{cof}D\,\nu$ paired with $\nabla(|F_1-o_1|^2/2-|F_0-o_0|^2/2)$. Therefore the load of one exact hard piece can be measured from its entire material boundary, using its two fundamental forms and first spatial traces in only two phases. For prescribed pieces $U$ and any common-metric completion, $\int_{M\setminus U}|\det D|\,dA\ge\max_i|V_i(U)|$. This necessary bound survives the failure of a positive-support center.

### A joint placement test

Two squares at scale $.77$, both positive disks in their fixed rational relative pose, and a common exterior rotation were evaluated in run **47762137851**. The lower material clock was zero, the upper clock ended at $.70$, and the saddle clock ranged logarithmically from $.1$ to $10$. Each candidate used two actual proper poses and full analytic saddle normals. The held evaluation used 17 phases and $19^2$ sites per square. In the closest candidate by the physical cross-prices, all new ordinary, opposite-center and bare tests were positive; its initial inward-ball diameter reached $3.99278$, above $3.71$. The other three trial placements also failed. With a common support origin selected on these finite fields, this candidate's two signed weighted saddle estimates were $+46.93$ and $+46.91$, versus $-19.74$ on the upper positive-outlet disk and zero on the lower disk. Its minimum support was negative. Those four numbers are actual finite registered-piece quadratures; a geometric placement and a closed weighted balance remain separate tests. The search did not optimize arbitrary lower poses, all permissible time-dependent proper placements, or a continuous bridge. [Joint physical source](../scripts/r940_place_two_actual_fixed_metric_translation_saddles_beside_both_positive_disks_and_compute_the_weighted_cancellation.py)

For the actual first disk each normal flux at the quarter-turn has a vertical component above $5.64642$. Its two pairs of rim feet preclude a globally positive-support origin for either orientation. [Four-foot obstruction and true rim flux](R940-four-true-rim-feet-exclude-every-positive-support-center-for-the-eccentric-positive-outlet.md)

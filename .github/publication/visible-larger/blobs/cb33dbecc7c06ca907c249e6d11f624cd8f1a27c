# R1251. The two spindle disks bound the number of material parameters giving the same closed image

**Proved scope.** Suppose a proposed family actually consists of compact embedded surfaces and contains two disjoint open copies of the R1243 spindle disk at each phase, with a common spindle parameter $a$ at that phase. For a fixed initial image of area $S_0$, at most $\lfloor S_0/[4\pi(1-\cos R)]\rfloor$ distinct values of $a$ can give images congruent to that initial image. Reflections are included. This is a test for shape change on an unlabelled image. It applies with just $C^2$ regularity away from the two smooth disks and makes no curvature prescription on the shoulder.

## 1. A local invariant identifying the physical disk

Use the actual unit-curvature disk from R1243. In longitude $\phi$ and latitude $u$ of the unit sphere its immersion is the restriction of
$$
X_a(u,\phi)=
 \left(a\cos u\cos(\phi/a),\
       a\cos u\sin(\phi/a),\
       \int_0^u\sqrt{1-a^2\sin^2 v}\,dv\right),\qquad 0<a<1.
$$
The disk has intrinsic radius $R$ about $(u,\phi)=(0,0)$, with $0<R<\min(\pi/2,\pi a)$. The real longitude is taken on this disk. Its absolute value is at most $R$, so the displayed longitude map has no extra covering on its interior. The two material disks below may be placed by different rigid motions, and their material charts can be changed. In the proposed macroscopic input $a_0=27/40$, $R=23/20$. A fixed sufficiently small interval of $a$ about $a_0$ satisfies the same inequalities.

Write $\rho=a\cos u$ and $e=\sqrt{1-a^2\sin^2u}$. The generating meridian has unit speed, since $\rho'^2+e^2=1$. Therefore the induced metric is $du^2+\cos^2u\,d\phi^2$, and each disk's area is exactly $A=2\pi(1-\cos R)$. The meridian and the parallels are principal directions. With simultaneous signs chosen positive, their principal curvatures are $a\cos u/e$ and $e/(a\cos u)$: the parallel's normal curvature has magnitude $e/\rho$, while the meridional curvature is $|\rho'e'-e\rho''|=a\cos u/e$. Their product is one. Put $k=\max_i|\kappa_i|$. Throughout this disk
$$
 k=\frac{e}{a\cos u}>1,\qquad
 k^2-1=(a^{-2}-1)\sec^2 u,\qquad
 k_u=\frac{k^2-1}{k}\tan u .
$$
Since $u$ is meridional arclength and $k_\phi=0$, the derivative length satisfies $|\nabla k|^2=k_u^2$. Hence the unlabelled open surface determines the following number at **every** interior point, including $u=0$:
$$
 \mathcal I=\frac{k^2-1}{1+k^2|\nabla k|^2/(k^2-1)^2}
            =a^{-2}-1.                                           \tag{1}
$$
Both the larger absolute principal curvature and the length of its surface gradient are unchanged by every Euclidean isometry. No choice of orientation of the ambient space, normal, pole, axis, or marked point enters (1).

## 2. Counting disks in one fixed surface

Let $S_t=F_t(M)$ with each $F_t$ a $C^2$ embedding of a compact closed surface. Suppose for each phase in question that $S_t$ contains two disjoint open subsets individually congruent to the whole interior disk above, with the same $R$ and parameter $a(t)$. Fix one representative time for each *distinct parameter value* for which the whole $S_t$ is congruent to $S_0$. Transport its two disk interiors to $S_0$ by any such congruence. The two are disjoint by embeddedness and their given material disjointness. Disk interiors from two different representative values cannot meet either. If they did, their intersection would be open in the embedded surface $S_0$. On this open set both parametrizations give the very same smooth spatial patch. In particular the gradient in (1) exists here, even though no third derivative is assumed for the rest of $S_0$. The two values of (1) must coincide, and $a\mapsto a^{-2}-1$ is injective for $a>0$. This proves disjointness.

For any finite collection of the representative values, the corresponding $2n$ open sets have area $2n A$ inside $S_0$. Its finite area gives $2n A\le S_0^{\rm area}$. Applying this to every finite subcollection proves the asserted bound, counting the initial parameter itself whenever the hypotheses cover $t=0$. The use of open disks disregards their zero-area boundary without lowering their area. With just one embedded disk the same proof gives $\lfloor S_0^{\rm area}/A\rfloor$. It does not require testing that the two disks exhaust the subset of the surface with $K=1$.

For nonempty compact images, $\inf_{T\in E(3)}d_H(TS_0,S_t)=0$ implies congruence. Indeed one takes a sequence with Hausdorff distance tending to zero. The translation vectors are bounded because the transformed images remain in a common bounded neighborhood of $S_t$, and the orthogonal factors belong to the compact group $O(3)$. A subsequence converges to a rigid motion giving equality. Consequently every parameter outside the finite exceptional set has strictly positive unlabelled shape distance from $S_0$.

## 3. Applying the result at an actual terminal phase

If $a(t)$ is continuous and nonconstant on an interval, that interval contains a phase with positive unlabelled shape distance. A strictly monotone clock gives at most the displayed number of exceptional *times*. A general continuous clock may revisit an exceptional value, including throughout a plateau.

In particular, if the required strict material-displacement margin holds at a proposed endpoint, it holds in a terminal neighborhood. For any two endpoint phases $s,t$, the rigid-motion quotient defining the material displacement changes by at most $\sup_{p\in M}|F_t(p)-F_s(p)|$, by the triangle inequality followed by an infimum. The initial diameter used in normalizing the margin stays fixed. If $a$ is nonconstant in every such terminal neighborhood, one can choose a phase $t_*$ arbitrarily close to that endpoint with both the material margin and positive image distance. The single reparametrization $F_{t_*\tau}$, $0\le\tau\le1$, then fixes the final interval before refinement. Any already proved common metric and entire-path reach bound restrict to that interval. This argument gives neither a numerical lower bound for the unlabelled distance nor noncongruence at a preassigned value lying in the finite exceptional set.

The two actual R1243 disk formulas supply the local invariant and the disk area. Construction of the closed common-metric shoulders, proof of embeddedness throughout the proposed family, the full material displacement and the normalized normal tube are separate geometric requirements for applying this criterion to a solution. They are not consequences of area counting.

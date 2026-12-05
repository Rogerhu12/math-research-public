# R21. The original marked Gaussian digit from one fixed plane curve

**Proved intermediate result.** The construction preserves the original marked residue; infinitude of its nonzero reductions remains unproved.

Sources already registered in this topic: our R15 at `55c07fb619da2bd041dae8e7ccb4436f815b7d06`, R17 at `6b90a6d1ddd5454e617b08febb212751424b93f5`, and R19 at `9784ae44c30ff8b6a3be478d9e72ce29740a1f00`; the older R20 Hasse supplement at `a4e4e66999d21d0674e979f0dbad5a11340d0708`. Their statements retain the original toric vectors and the usual Kummer conditions.

Use only the original two conductor-$800$ differentials of [R19](R19-the-original-marked-residue-as-an-oriented-gaussian-fixed-point-trace.md). Write $S$ for the full torsion-basis cover of the framed family $E_t:y^2=x^3-x+t$ in its prescribed geometric determinant component, over a common fixed number field $K$. Take the full tame level $N$ divisible by 4 and sufficiently deep for R19. Put $F=(t=0)_{\rm red}$, $G=\mathrm{SL}_2(\mathbf Z/N)$, $T=C_G(J_0)$, $H=\langle J_0\rangle$ and $k_0=u(O)$, where $u$ is the torsion function (3) of R19. The residue fields may be enlarged when taking geometric fibers. All reductions exclude one fixed finite set. Put $m=|T/H|$. The notation $D_{p,d}$ is the same original divided digit, so $D_{p,d}=\operatorname{Res}_O(\bar Q_{2,p}\bar\omega_d)$, with the full integral, angularly sheared principal part of [R17](R17-full-original-determinant-at-one-cusp-with-common-gaussian-coefficients.md).

There exist a **common fixed** $L(t,z)\in K[t,z]$ and two $A_d(t,z)\in K[t,z]$, independent over $K(t)$, for which $L(t,0)=1$, $A_d(t,0)=0$ and
$$
 L(0,z)=(1-k_0^2z^2)^{m/2},\qquad
 g_d(t)\equiv
 \frac{[z^p]\,A_d(t,z)L(t,z)^{p-1}}{m k_0^p}
                       \pmod{(p,t^{3p})}.                              \tag{1}
$$
Here $g_d=\omega_d/dt$ in its *original* formal branch at the marked point. Consequently
$$
 D_{p,d}=\frac1{m\bar k_0^p}\operatorname{Res}_{t=0}
 \left\{\bar Q_{2,p}(t)\,[z^p](\bar A_d(t,z)\bar L(t,z)^{p-1})\,dt\right\}. \tag{2}
$$
The plane polynomial and both polynomial numerators have no varying level, and the entire Laurent weight in (2) is the original one. The polynomial differentials extracted before multiplying by $Q_{2,p}$ are globally Cartier-exact. The last residual product is not a known fixed Frobenius matrix entry with nonzero trace for infinitely many study primes.

## The oriented orbit and the primitive element

Pick a Gaussian generator $v$ of the label module, so $v,J_0v$ are a basis over $\mathbf Z/N$. For a marked elliptic curve put $P=e(v),Q=e(J_0v)$ and set
$$
 a=x(Q)+x(P),\qquad b=y(Q)-i y(P).
$$
Both are anti-invariant under the R19 involution. Indeed it sends $(P,Q)$ to $(\varphi_i(-Q),\varphi_i P)$. There is the exact polynomial identity
$$
 2t=(y(Q)+i y(P))b-
       (x(Q)^2-x(Q)x(P)+x(P)^2-1)a.                                 \tag{3}
$$
On the fiber $F$, the equation $a=0$ gives $Q=\pm[i]P$. Since $P,Q$ are a basis, the plus sign means exactly $eJ_0=[i]e$, hence gives the orbit $TO$. The minus sign means that $e_O^{-1}e$ anti-commutes with $J_0$. Such a label change is Gaussian conjugation composed with multiplication by a Gaussian unit, and its determinant is minus a Gaussian norm. Modulo 4 the norm of a unit Gaussian residue is 1 since exactly one coordinate is odd. The determinant is therefore 3 modulo 4, incompatible with this component. Thus $a(x)=0$ on $F$ precisely for $x\in TO$.

There are no further fixed points of the involution on the compactified curve. Such a point would lie above $t=\infty$. On putting $z_0=t^{-1/6}$ the stable model there is $y'^2=x'^3-z_0^4x'+1$, with $x'=z_0^2 x,\ y'=z_0^3 y$. Replacing $t$ by $-t$ replaces $z_0$ by $\alpha z_0$, $\alpha^6=-1$. The map $\varphi_i$ becomes $(x',y')\mapsto(-\alpha^2x',i\alpha^3y')$ on the stable special fiber, the automorphism given by scaling parameter $-i\alpha\in\mu_6$. Changing the lift of the sixth root changes it only by another element of $\mu_6$. The full prime-to-characteristic torsion extends étale on the stable model, so a fixed point on the normalization would require $J_0$ conjugate on the level to an automorphism of order dividing 6. Its order is 4 since $J_0^2=-I$ and $N>2$. This proves the assertion, also in every sufficiently large good characteristic.

The stabilizer of the function $a$ under $G$ is exactly $H$. Here is a cusp check accounting for the entire level, including composite $N$. At a multiplicative cusp, in Tate coordinates with a chosen full basis, a primitive label has multiplicative parameter $\zeta_N^b q^{c/N}$, $0\le c<N$. Apart from a common translation and common nonzero scaling of the $x$-coordinate, its constant term is zero if $c\ne0$ and is $\zeta_N^b/(1-\zeta_N^b)^2$ if $c=0$. This follows directly from Tate's sum $\sum_{j\in\mathbf Z} q^j v_0/(1-q^j v_0)^2$ after subtracting its label-independent series. Replacing this Tate Weierstrass coordinate by the framed one does not affect the comparison of sums with two terms at each cusp: the common scale is a unit at this nodal fiber. For example see [J. H. Silverman, *The Arithmetic of Elliptic Curves*, second edition (2009), Appendix C §14, pp. 444–445](https://www.math.ens.psl.eu/~obenoist/refs/Silverman.pdf#page=455).

By the full monodromy calculation in R19, every primitive label direction can be moved to the line $c=0$ at a lift of one chosen nodal cusp. Two elements of a basis cannot simultaneously belong to that line. Therefore equality of two sums $x(P)+x(Q)$ detects exactly the same unordered pair of primitive rank-one direct summands for the two bases: a cusp detects membership in such a line by its nonzero additional constant. To distinguish multiples along a line move a proposed generator to $c=0,b=1$. In a fixed complex embedding, equality of the extra constants is equality of $-1/(4\sin^2(\pi b/N))$ with its value for $b=1$, hence $b=\pm1\bmod N$. For an ordered basis to preserve the function it must independently change signs or interchange the two lines with such signs. The determinant-one restriction leaves $\pm I,\pm J_0$, and these do preserve $a$. Galois correspondence gives
$$
                      K(S)^H=K(t,a).
$$
All assertions about function fields may first be made over an algebraic closure of $K$ and then over the chosen common level field. The original toric differentials and $u$ are invariant under $H$: the signs at 2 and 5 for $J_0$ in R19 are both $-1$, and their product is $+1$; all other restricted signs are trivial. They descend to the smooth projective curve $B=S/H$. The action is free over $t=0$, so the parameter on every branch of $B$ there is still $t$. The character on $T/H$ is nontrivial quadratic by R19, and for every $x\in TO/H$ its signs give both $u(x)=\epsilon_x k_0$ and $g_{d,x}(t)=\epsilon_x g_d(t)$.

## A common polynomial with the marked signs and no finite pole

Let $E(X)$ be any fixed polynomial over the common field satisfying $E=1\bmod X^3$ and $E=0\bmod(X-\lambda)^3$ for each distinct nonzero value $\lambda$ of $a$ on $F$. These are disjoint fixed interpolation conditions. Define
$$
 I(U)=\frac18(15U-10U^3/k_0^2+3U^5/k_0^4),\qquad
 \Phi=I(u)E(a)+c t^3 a .                                                 \tag{4}
$$
Indeed $I(\pm k_0)=\pm k_0$ and $I'(U)=(15/8)(1-U^2/k_0^2)^2$. On the selected orbit $\Phi=\epsilon_x k_0+O(t^3)$; on every other point of the fiber it is $O(t^3)$. A rational constant $c$ can be fixed such that $\Phi$ also generates $K(B)$ over $K(t)$. Every $g\in G\setminus H$ has $g(a)-a\ne0$, so $g(\Phi)=\Phi$ excludes at most one scalar $c$. All of $H$ fixes both summands of (4). Fix such a $c$ once and for all.

All the $x$-coordinates in $u,a$ are integral over $K[t]$: apply the division polynomials with constant nonzero leading coefficient in $x$ (remove the $2y$ factor for a point of exact order exceeding 2 at even level; for a two-torsion point use the monic cubic). Thus $\Phi$ is regular above every finite base value, including the nodal fibers. This deals with potential poles intrinsic to $u/E_4$: in the actual framed affine family these coordinates have none, and the following computation retains all contributions via a full function-field trace, without dropping the fiber at infinity.

Let $n=[K(B):K(t)]$, and put
$$
 L(t,z)=\operatorname{Norm}_{K(B)/K(t)}(1-z\Phi),\qquad
 \frac{A_d(t,z)}{L(t,z)}
       =\operatorname{Tr}_{K(B)/K(t)}\frac{\omega_d/dt}{1-z\Phi}.         \tag{5}
$$
Integrality implies $L\in K[t,z]$ and $L(t,0)=1$. The numerator has $z$-degree at most $n-1$ by taking the sum over conjugates with their linear denominators cleared. Write
$$
             H_{j,d}(t)dt=\operatorname{Tr}(\Phi^j\omega_d).
$$
Each $H_{j,d}$ is a polynomial. To see this locally in characteristic zero at a finite base point, pass to geometric coordinates with $t-t_0=w^e$. Each $\Phi^j\omega_d$ is a regular differential in $w$. Dividing by $dt=e w^{e-1}dw$ produces no pole worse than $w^{-(e-1)}$; summing over $w\mapsto\zeta_e w$ keeps only multiples of $e$, and hence no negative power. At infinity the case $j=0$ is also regular, so $H_{0,d}=0$ as $\mathbf P^1$ has no global regular differential. Expanding (5) and multiplying by $L$ now proves $A_d\in K[t,z]$ and $A_d(t,0)=0$. Evaluation of the norm at $t=0$ uses the distinct étale branches of $B$: $m/2$ take each of the two values $\pm k_0$, all others take zero. This proves the displayed value of $L(0,z)$.

The two $A_d$ are independent over $K(t)$. A dependency of them annihilates the moments of the corresponding $K(t)$-linear combination of $g_d=\omega_d/dt$ against $1,\Phi,\ldots,\Phi^{n-1}$ by (5). These powers form a basis and the separable trace pairing is nondegenerate. Thus it would give a $K(t)$-dependency of the original differentials. At the common cusp in [R15](R15-original-fourier-sectors-and-the-exact-219-projection.md) the nonzero Fourier support of the original 137 row has exact negative valuation at 137, and the original 219 row has integral valuation there. Every nonzero $R(t)$ has a Laurent series in integral level-one cusp powers: the unframed $j=1728/(1-27t^2/4)$ has a simple cusp pole and at either nodal cusp $t=t_0\ne0$ the chosen square root has an ordinary power series in the width-one parameter. Multiplying preserves these disjoint fractional sectors and is injective on formal Laurent series. Thus the required dependency is impossible. Clearing the finitely many fixed coefficients of a nonzero polynomial minor shows the same independence after all sufficiently large reductions.

## The full moving coefficient

In characteristic $p$, the $z^p$ coefficient in (5) equals $[z^p](\bar A_d\bar L^{p-1})$. In fact $\bar L(t,z)^p=1+O(z^p)$; the sole possible denominator contribution in degree $p$ multiplies the zero constant $\bar A_d(t,0)$. Trace commutes with sufficiently good specialization, either by the monic polynomial of the fixed primitive element and the rational identities (5), or by the finite flat normalized cover away from a fixed finite set of coefficient primes. At $t=0$ it is simply the sum of the étale branches. On a selected branch $\Phi^p=\epsilon_x\bar k_0^p+O(t^{3p})$ and $g_{d,x}=\epsilon_x g_d$; on every other branch $\Phi^p=O(t^{3p})$ and $g_{d,x}$ is regular. This gives (1) as an entire jet, and (2) follows since the true polynomial in $t^{-1}$ has order at worst $-(2p+2)$. In particular no replacement of the angular correction $d_p$ by its residue is made. For either row,
$$
 \operatorname{Car}(H_{p,d}\,dt)
  =\operatorname{Tr}\big(\bar\Phi\operatorname{Car}(\bar\omega_d)\big)=0.
$$
One may check trace commutation after passing to a separable normal closure and summing deck translates. The vanishing follows from the supersingular original target $A$, or from the explicit rational primitive in [the older Hasse reconstruction](../../Astra-ShaPair-94578025-20261204/results/R20-supplement-hasse-reconstruction-and-fixed-cusp-transfer.md). It does not remove the weighted residue in (2). Neither independence of the two polynomial numerators nor the prescribed special fiber factorization of $L$ shows that weighted residue is nonzero at an unbounded set of study primes.

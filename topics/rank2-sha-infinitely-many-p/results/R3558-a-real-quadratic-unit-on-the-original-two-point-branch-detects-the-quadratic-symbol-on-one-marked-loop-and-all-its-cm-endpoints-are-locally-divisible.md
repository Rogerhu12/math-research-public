# R3558 — A real quadratic unit on the original two-point branch detects the quadratic symbol on one marked loop, and all its CM endpoints are locally divisible

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-a-real-quadratic-unit-on-the-original-two-point-branch-detects-the-quadratic-symbol-on-one-marked-loop-and-all-its-cm-endpoints-are-locally-divisible.md)。以下保留全部证明正文。

# A real quadratic unit on the original two-point branch detects the quadratic symbol on one marked loop, and all its CM endpoints are locally divisible

Let $E:y^2=x^3-41^2x$ with normalized modular parametrization $\varphi:X_0(N)\to E$, $\varphi(\infty)=0$, $N=32\cdot41^2$. Its weight-two form is $f=k\otimes\chi$, where $k$ has level $32$ and $\chi=(\cdot/41)$. We use the original facts that $L(f,1)=0$, $f|W_N=-f$ and $E$ has two independent rational points. Periods can first be taken for $\omega=\varphi^*\omega_E$. Taking their real part in the original plus normalization gives the usual integral modular symbol, up to the fixed modular-parametrization factor. All study primes are sufficiently large, in particular $p>5$, $p\ne41$, and $M=p^a$. Put $F=\mathbf Q(\sqrt{41})$, $\epsilon=32+5\sqrt{41}$ of norm $-1$, and $J=\mathbf Q(\sqrt{-2})$.

Use the auxiliary progression
$$
 q=5\bmod8,\quad\chi(q)=1,\quad q=1\bmod M,\quad
 \operatorname{Fr}_q|E[M]=1 .
$$
For a surjection $j:\mathbf F_q^\times\to\mathbf Z/M$ write $\Psi$ for the order-$M$ group-ring character. We may impose $j(2)=j(41)=0$, $j(\epsilon\bmod\mathfrak q)$ a unit at a chosen prime of $F$ over $q$, and two prescribed Kummer columns of the original rational points with determinant one. On this progression $\chi_{-8}(q)\chi(q)=-1$. In particular the product identity on the [opposite old quadratic-character progression](../notes/2026-12-14-the-full-odd-trace-of-the-prime-level-product-is-the-single-twisted-cm-line-with-a-unit-old-projector-on-the-two-point-branch.md) is not needed.

Put $L=Nq^2$. We construct a positive hyperbolic matrix
$$
 \gamma=\begin{pmatrix}a&b\\ Lb&d\end{pmatrix}\in\Gamma_0(L),
   \qquad \operatorname{Spec}\gamma=\{\epsilon^m,\epsilon^{-m}\},
   \qquad (m,p)=1,\qquad j(d)=\pm m j(\epsilon\bmod\mathfrak q).
                                                                    \tag{1}
$$
Define the following complete group-ring modular-symbol evaluations:
$$
 \Theta=\sum_{u\in\mathbf F_q^\times}\Psi(u)\int_{u/q}^{\infty}\omega,
 \qquad A=\sum_{u\in\mathbf F_q^\times}\Psi(u)
                              \int_\infty^{\gamma\infty+u/q}\omega,\qquad
 V=\Psi(d)A .
$$
Each summand of $A$ is an absolute loop on the fixed $X_0(N)$, and $A$ is the evaluation of a single translated group-ring differential on $\{\infty,\gamma\infty\}$. If $\iota$ inverts group elements, the full identity is
$$
             \iota V - V=(\Psi(d)-\Psi(d)^{-1})\Theta.                \tag{2}
$$
In particular for the original even symbol, with $\Psi(x)=\exp(j(x)s)$ modulo $(M,s^4)$,
$$
                   [s^3]V=-j(d) H_q(E;j).                          \tag{3}
$$
This comparison retains a unit and allows the prescribed two-point wedge at the same $q$. It holds at every depth $a$.

The axis of $\gamma$ passes through the fixed point $z_0=i/\sqrt L$ of $W_L$. The centered integral along the axis, from $z_0$ to $\gamma z_0$, has zero odd part identically. The right side of (2) comes from the paths to the CM point. Their $q-1$ endpoints on the fixed elliptic curve occur among a single orbit of $q+1$ CM images over a field of degree $320(q+1)$ over $\mathbf Q$, prime to $p$. These points all have zero Kummer class at the primes above $q$ for every $p^a$. Below we give the individual period identity determining the surviving winding and the corresponding analytic $p^a$-division points.

## Simultaneous auxiliary markings

The indicated $q$ exist with positive density for each fixed set of data. Here are details of compatibility. The old Gaussian ray can have norm $5\bmod8$ (for example the primary Gaussian choice $-1+2i$ has norm $5$), norm a square at $41$, and the CM character equal to one modulo $M$. The Gaussian CM ray description, or the Chinese remainder theorem for primary Gaussian generators, imposes these old data independently of the $M$-component. One can prescribe the generator to be one at $41$ and at $M$, using the stated primary choice at the power of $2$. Exclude the finitely many primes of the fixed CM conductor or fixed open-image index. The twist by $\chi$ is trivial on this chosen Frobenius class.

Over the fixed field $\mathbf Q(i,\sqrt{41})$ the multiplicative elements $2,41,\epsilon$ give three independent Kummer directions at all sufficiently large $p$. The first two have independent valuations, and the third is a fixed nontorsion unit in a finitely generated unit group. Over the cyclotomic tower the same full degrees persist. Indeed the prime-to-$p$ part of the cyclotomic group contains an element with cyclotomic character different from one modulo $p$, acting without fixed points on the scalar Kummer kernel. Equivalently, a new $p$th root of a nontrivial combination in the abelian cyclotomic extension would put its nonabelian Kummer splitting field there. Ordinary Kummer theory then gives the claim to depth $p^a$. The maximal subextension of their simultaneous Kummer field abelian over the fixed field is cyclotomic, by the same commutator calculation. The original CM torsion ray over the fixed field is abelian, so the multiplicative coordinates can be prescribed on the identity elliptic division class while retaining the old ray.

For the two rational points the standard full Kummer image over the CM division field for sufficiently large $p$ applies: the points are independent over the Gaussian CM order, by complex conjugation and their independence over $\mathbf Z$. The central scalar $-I$ at $p$ can be chosen trivial on the fixed tame fields. It acts as minus one on their two elliptic Kummer columns, and trivially on the scalar Kummer directions over the cyclotomic field. Any shared $p$-group quotient of these Kummer kernels is therefore zero. This proves the simultaneous claim by Chebotarev, using the same open Kummer image as in the original two-point division markings. On the alternative progression $q=7\bmod8$, $\chi(q)=1$ the Gaussian CM Frobenius lies in the other Cartan coset. Its trace is zero and determinant one modulo $M$, so $\det(\operatorname{Fr}_q-1)=2$ there. The unramified elliptic point Kummer quotient vanishes; that progression cannot supply the same two original columns.

## A Fricke-reversed torus with a primitive eigenvalue marking

Fix a square root $s_0$ of $41\bmod q$ in $\mathbf F_q$. The element $\beta_0=3+4\sqrt{-2}$ of $J$ has norm $41$. As $q$ is inert in $J$, the ratio $s_0/\beta_0$ has norm one in $\mathbf F_{q^2}^\times$. Choose $z_q\in\mathbf F_{q^2}^\times$ with $z_q/\bar z_q=s_0/\beta_0$. Independently prescribe $z$ modulo $p$ so that its norm is different from $0,\pm1\bmod p$; the finite residue norm is onto in both the split and inert cases. The field $J$ has class number one. Dirichlet's theorem on primes in ray classes, applied to the two prescribed residues, gives a prime generator $z\in\mathcal O_J$ of rational prime norm $\ell$, with $\ell\nmid 2\cdot41pq$ and $\ell\ne\pm1\bmod p$. One may use a degree-one prime ideal in the specified ray class; prime ideals of higher degree have density zero. Put
$$
 \beta=\beta_0 z/\bar z=x+8\cdot41\sqrt{-2}\,y.
$$
Then $x^2+4Ny^2=41$, $x\in\ell^{-1}\mathbf Z$, $y\in(8\cdot41\ell)^{-1}\mathbf Z$, $x=s_0\bmod q$, and $y=0\bmod q$. In particular the $q$ required in the lower-left level will be paid by the rational direction and need not divide the Pell coefficient.

Choose an even $m$ with $\epsilon^m=1\bmod16\cdot41\ell\,\mathcal O_F$ and $(m,p)=1$. This is possible because the fixed $16\cdot41$ unit group has only finitely many prime divisors in its order, and the order of the full group of residue units at $\ell$ divides $\ell^2-1$ in the inert case or $(\ell-1)^2$ in the split case. Put $t=(\epsilon^m-\epsilon^{-m})/\sqrt{41}$ and $s=\epsilon^m+\epsilon^{-m}$. Then $t$ is an integer divisible by $16\cdot41\ell$, since $(v-\bar v)/\sqrt{41}\in\mathbf Z$ for $v\in\mathcal O_F$. Define
$$
          a=(s+tx)/2,\qquad d=(s-tx)/2,\qquad b=ty/q.
$$
These are integers. From $s^2-41t^2=4$ and $x^2+4Ny^2=41$ one gets $ad-Nq^2b^2=1$. Also $b\ne0$ since $41$ is not a rational square. The trace gives the two claimed real eigenvalues. Modulo $q$ the eigenvalues on the two coordinates are given by the two reductions of $\epsilon^m$ above $q$. This proves (1) and gives $W_L\gamma W_L^{-1}=\gamma^{-1}$ for $W_L=\left(\begin{smallmatrix}0&-1\\L&0\end{smallmatrix}\right)$. Here the auxiliary prime $\ell$ only constructs a matrix; it is not an added modular-symbol conductor.

## Exact group-ring identities on actual paths

Set $T_u=\left(\begin{smallmatrix}1&u/q\\0&1\end{smallmatrix}\right)$ and consider the group-ring differential $\Omega_\Psi=\sum_u\Psi(u)T_u^*\omega$. If $\gamma\in\Gamma_0(L)$ as above then
$$
                 \gamma^*\Omega_\Psi=\rho\Omega_\Psi,\qquad
       \rho=\Psi(d)^{-2},\qquad W_L^*\Omega_\Psi=-\Omega_{\Psi^{-1}} .
$$
For the first equality $T_u\gamma=\gamma_u T_{d^2u}$ up to representatives, with $\gamma_u\in\Gamma_0(N)$, as is seen by multiplying the matrices using $q^2\mid c_\gamma$. In particular $T_u\gamma\infty=\gamma_u\infty$ gives the claimed old absolute loops. For the second, $T_uW_L/q=\gamma'W_NT_v$ with
$$
 v=-1/(Nu)\bmod q,\qquad
 \gamma'=\begin{pmatrix}(uNv+1)/q&u\\Nv&q\end{pmatrix}\in\Gamma_0(N).
$$
Use $f|W_N=-f$ and $\Psi(-1/N)=1$. These are group-ring equalities, including the trivial specialization.

Let $A_0=\int_0^{\gamma0}\Omega_\Psi$. The path from $0$ to $\infty$ through $\gamma0,\gamma\infty$ gives $A_0-A=(1-\rho)\Theta$. On the other hand apply $W_L$ to the path for $A_0$; its inverse-conjugation of $\gamma$ and the inverse path cocycle give $A_0=\rho\,\iota A$. Multiplying by $\Psi(d)$ gives (2). Taking real periods preserves the identity term by term. The original even symbol has zero augmentation and linear coefficient modulo $M$, from $L(f,1)=0$ and its positive-root-number inversion law. Its second exponential coefficient therefore equals the usual second-binomial coefficient. Extracting degree three in (2) proves (3); the cubic term involving the augmentation on the right vanishes.

For the precise axis assertion, put $B=\int_{z_0}^{\gamma z_0}\Omega_\Psi$ and $I=\int_\infty^{z_0}\Omega_\Psi$. The fixed endpoints of the hyperbolic matrix have product $-1/L$, so their real geodesic passes through $z_0$. The Fricke path computation here gives $B=\rho\,\iota B$. Also
$$
              A=B+(1-\rho)I,\qquad I+\iota I=-\Theta .
$$
Thus $\Psi(d)B$ is even and its cubic coefficient is zero. The unit multiplier does not turn a nonzero Stark-unit reduction into a nonzero original winding on its own.

## The CM endpoints in one prime-to-study-degree field

Write $z_*=i/\sqrt N$. The points $z_u=T_u z_0=(z_*+u)/q$ belong to its complete $q$-neighbor set on $X_0(N)$; the two other labels are $u=0,\infty$, with the last neighbor $qz_*$. At $z_*$ the cyclic $N$-isogeny has multiplier order $\mathcal O_c=\mathbf Z+c\mathcal O_J$, $c=164$. Indeed $Nz^2+1$ is primitive of discriminant $-4N=-8c^2$, and multiplication by $\sqrt{-N}$ preserves both lattices $\mathbf Z z_*+\mathbf Z$ and $\mathbf Z z_*+N^{-1}\mathbf Z$. Both have precisely this endomorphism order. As $q$ is inert and prime to $cN$, its $q+1$ cyclic sublattices have multiplier order of conductor $cq$ locally at $q$, and the old cyclic $N$-isogeny is unaltered locally at every other place. The CM reciprocity law for the pair of lattices defines all these points over the ring class field $J_{cq}$. The stabilizer of the pair in the finite ideles is the group of units of its multiplier order, even at the primes common to $c$ and $N$. This last fact follows by requiring a local idele and its inverse to preserve both lattices, so no coprime-conductor Heegner hypothesis is being used at those primes. See [Shimura reciprocity for optimal CM points, Section 43.8](https://jvoight.github.io/quat-book.pdf).

The ring class number of $\mathcal O_c$ is $160$: $J$ has class number one and units $\{\pm1\}$, $2$ ramifies, and $41$ splits. The kernel for $cq\to c$ is $(\mathcal O_J/q)^\times/\mathbf F_q^\times$, cyclic of order $q+1$. It acts regularly on the $q+1$ lines. Its full group comes from the local units at the single prime of $J$ over $q$, hence is inertia over $J_c$ at every prime in question. In particular
$$
                [J_{cq}:\mathbf Q]=320(q+1),\qquad
                      p\nmid[J_{cq}:\mathbf Q].
$$
The class of multiplication by $\sqrt{-N}$ at $q$ is the unique element $\tau$ of order two in the relative group. On the neighbor labels it gives the same involution as $W_N$, namely $u\mapsto v=-1/(Nu)$, with $0,\infty$ exchanged. This also follows directly from the displayed Fricke matrix identity and the fact that $W_N$ fixes $z_*$. The quadratic $\sqrt{-N}$ endomorphism is represented by that matrix on the base lattice at $q$.

Put $P_u=\varphi(z_u)$. Since $\int_0^\infty\omega=0$, the elliptic image of the zero cusp is exactly zero, and $\varphi\circ W_N=-\varphi$. We get $\tau P_u=P_v=-P_u$. All $P_u$ have the same reduction at each prime above $q$, by transitivity of inertia and good reduction. Hence their common reduction is a $2$-torsion point. All $E[2]$ is rational here, so at a given prime let $T\in E[2]$ be its unique lift. As the formal group at $q$ is uniquely $M$-divisible, there is exactly one local $M$-division $R_u^{\rm loc}$ of $P_u$ reducing to $T$. It satisfies $R_v^{\rm loc}=-R_u^{\rm loc}$. In particular all the local Kummer classes of these endpoints vanish at every requested depth. This assertion is compatible with a unit Kummer determinant for the two designated old rational points at the same prime.

There is a sharper individual statement before taking angular moments. With $\Lambda_E$ the complex period lattice and $Z_u=\int_\infty^{z_u}\omega$, the matrix identity yields
$$
                  Z_u+Z_v=-\int_{u/q}^{\infty}\omega\in\Lambda_E .
$$
Choose the analytic divisions $R_u=\exp_E(Z_u/M)$ and a place over $q$ of a field of definition of them all. These divisions are algebraic since the $P_u$ are algebraic. Then $t_u=R_u-R_u^{\rm loc}\in E[M]$ and the period is read by
$$
             \exp_E\left(-M^{-1}\int_{u/q}^{\infty}\omega\right)
                              =t_u+t_v.                             \tag{4}
$$
Thus the phase choices in the actual lifted paths remain relevant even though every endpoint has trivial local Kummer class.

For context, the cover selecting an elliptic $M$-division over $X_0(N)$ is the pullback of $[M]:E\to E$ along $\varphi$. For all sufficiently large $p$ it is connected over $\mathbf C$ with deck group $E[M]$, since the integral homology image of a nonconstant map to an elliptic curve has finite index in $\Lambda_E$. Its covering subgroup at these primes is noncongruence. Indeed a congruence quotient would give a nonzero abelian $p$-quotient of the congruence completion of $\Gamma_0(N)$. At the two bad primes $2,41$ the mod-prime subgroups lie in the upper triangular group and the deeper kernel is pro-$2$ or pro-$41$ respectively; the possible prime divisors are $2,5,41$. Away from the level the local groups are $\mathrm{SL}_2(\mathbf Z_r)$. At $r\ge5$ their elementary unipotents are commutators by conjugation with a diagonal unit whose square differs from one by a unit. At $r=3$ the congruence kernels and the mod-three group have orders divisible only by $2,3$. The Chinese remainder theorem gives the claimed absence of an abelian $p$-quotient for $p>5$, $p\ne41$. The ring class reciprocity for the endpoints consequently supplies no congruence-cover identification of these particular analytic division paths.

The single-conductor relation (2) complements the [mixed two-auxiliary Euler difference](../notes/2026-12-14-two-genuine-mixed-tame-angular-readings-recover-one-derived-euler-face-of-the-whole-original-symbol-including-the-identity-frobenius-branch.md). Here the shift is the primitive reduction of a real quadratic unit on a Fricke-reversed axis, and both the field and the full local divisibility of its CM endpoint orbit are specified. The winding in (4) still requires an independent nonvanishing estimate to prove the desired finiteness at infinitely many study primes.

# R1574 — The fixed conic and marked Hecke correspondences of the original angular product

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-optimal-embeddings-of-prime-power-conductor-and-the-marked-tangent-values-of-the-original-angular-product.md)。以下保留全部证明正文。

# Optimal embeddings of prime-power conductor and the marked tangent values of the original angular product

Let $K=\mathbf Q(\delta)$, $\delta^2=-3$, $\omega=(-1+\delta)/2$, and $\mathcal O=\mathbf Z[\omega]$. Use the definite quaternion algebra with maximal order $\mathcal R=\mathcal O+j\mathcal O$, $j^2=-1$, $jx=\bar xj$. In its split matrix marking write
$$
 Q(\alpha,\beta)=
 \begin{pmatrix}\alpha&-\bar\beta\\ \beta&\bar\alpha\end{pmatrix},
 \qquad n=NQ=N\alpha+N\beta.
$$
Keep the integer weights $w_c(\alpha,\beta)$ of [the fixed split-prime divisor series](../notes/2026-12-10-a-fixed-split-prime-divisor-series-and-holomorphic-theta-coefficients-for-the-original-first-derivative.md), including their zero extension off the old support. We give a fixed algebraic curve, modulus, and evaluation formula for its complete multiplicative coefficient $u_{n,c}$. In the native even-depth coefficient the divisors run exactly over the optimal embeddings of the indicated quadratic order into this fixed maximal order.

## Marked evaluation on the fixed conic

Let $X$ be the Severi–Brauer conic of the quaternion algebra. Choose the coordinate $z$ on $X_K=\mathbf P^1_K$ in which the $Q$ above act by fractional linear transformations and the nontrivial descent acts by $z\mapsto-1/\bar z$. Indeed conjugating the matrix of $Q$ by the semilinear transformation with matrix $\left(\begin{smallmatrix}0&-1\\1&0\end{smallmatrix}\right)$ fixes $Q$. Let $\mathfrak m$ be the reduced divisor $\{0,\infty\}$, the two fixed points of the original diagonal $K$-action, and let $D_*=[1]+[-1]$. Both divisors are defined over $\mathbf Q$. The generalized Jacobian $J_{\mathfrak m}(X)$ is the norm-one torus of $K/\mathbf Q$. In fact after base change to $K$ it is the torus $\mathbf G_m$, since the ordinary Jacobian is zero. For a degree-zero divisor $\sum_j n_j[z_j]$ disjoint from the modulus take its coordinate to be $\prod_j z_j^{n_j}$. Weil reciprocity, or the numerator and denominator of a rational function whose divisor is given, identifies this coordinate with the generalized divisor class. The descent sends it to its inverse conjugate since $\sum n_j=0$.

For $\alpha\beta\ne0$ put
$$
 P_Q=Q^{-1}0=\bar\beta/\alpha,\qquad P'_Q=Q^{-1}\infty=-\bar\alpha/\beta,
 \qquad Z_Q=D_*-[P_Q]-[P'_Q].
$$
The two points are conjugate under conic descent. Thus $Z_Q$ is a rational degree-zero divisor with disjoint support from $\mathfrak m$, and
$$
 \operatorname{AJ}_{\mathfrak m}(Z_Q)=\frac{-1}{P_QP'_Q}
                   =\frac{\alpha\beta}{\bar\alpha\bar\beta}.         \tag{1}
$$
Equivalently, take the actual differential $dz/z$ on the split conic and the local parameters $z,1/z$ at $0,\infty$. The rational differential $Q^*(dz/z)$ is
$$
 \frac{n\,dz}{(\alpha z-\bar\beta)(\beta z+\bar\alpha)}.
$$
Its value in the first parameter at $0$ is $-n/(\bar\alpha\bar\beta)$ and in the second at $\infty$ it is $-n/(\alpha\beta)$. Their quotient is (1), with no choice of a logarithm. In particular the entire original product, for every $n$, equals
$$
         u_{n,c}=\operatorname{AJ}_{\mathfrak m}
               \left(\sum_{NQ=n,\;\alpha\beta\ne0} w_c(\alpha,\beta)Z_Q\right).
                                                                    \tag{2}
$$
The ordinary four-point cross-ratio of the two CM pairs gives $P_Q/P'_Q=-N\beta/N\alpha$ in this orientation, losing the two separate marked tangent values. This distinguishes (2) from the cross-ratio in [Daas, Proposition 57 and Theorem 58](https://arxiv.org/html/2309.17251v1#S4.SS2). Under right multiplication by $\operatorname{diag}(t,\bar t)$ for $Nt=1$ the quantity in (1) transforms by $t^4$, while the ordinary cross-ratio is unchanged. Under left multiplication by the same diagonal torus, (1) is invariant.

## All optimal embeddings in the original prime-power shell

Let $p>5$ be inert, $n=p^k$ with $k\ge1$, and put $\mathcal O_n=\mathbf Z+n\mathcal O$. In the norm-$n$ shell remove pairs with both entries divisible by $p$. The norm equation implies that every remaining $\alpha,\beta$ is a $p$-unit, so in particular both are nonzero. There is a bijection
$$
 \left\{Q(\alpha,\beta):NQ=n,\ p\nmid\alpha\beta\right\}/\mathcal O^\times
 \ \xrightarrow{\;\sim\;}\
 \left\{\text{optimal embeddings }\mathcal O_n\hookrightarrow\mathcal R\right\}.
                                                                    \tag{3}
$$
The action on the left is $(\alpha,\beta)\mapsto(e\alpha,e^{-1}\beta)$, $e\in\mu_6$. The embeddings on the right are actual maps, with their conjugate orientations distinguished; there is no additional quotient by quaternion units. The map sends $Q$ to $\iota_Q(x)=Q^{-1}\operatorname{diag}(x,\bar x)Q$. The pair of its projective fixed points is $P_Q,P'_Q$.

Here is the integral inverse. Put $X=N\alpha-N\beta$ and $Y=\alpha\beta$. Then
$$
 \iota_Q(n\delta)=\delta
       \begin{pmatrix}X&-2\bar Y\\-2Y&-X\end{pmatrix},\qquad
             X^2+4NY=n^2.                                         \tag{4}
$$
Since $X$ and $n$ are odd, $n\iota_Q(\omega)=(\iota_Q(n\delta)-n)/2$ is integral. Its lower-left entry is $-\delta Y$, a unit at $p$. Thus the order cut out in $K$ by $\mathcal R$ has conductor exactly $p^k$: it contains $\mathcal O_n$ and cannot contain $\mathbf Z+(n/p)\mathcal O$. Conversely, for any optimal embedding of $\mathcal O_n$ extend it to $K$ and write $\iota(n\delta)=Q(u,v)$. Trace zero gives $u=\delta X$, $X\in\mathbf Z$. Norm $3n^2$ implies $\delta\mid v$, since reduction modulo the ramified prime puts $Nv=0\bmod3$. Integrality of $(\iota(n\delta)-n)/2$ gives $2\mid v$ and $X\equiv n\bmod2$. Hence $v=-2\delta Y$ with $Y\in\mathcal O$, and (4) holds. If $p\mid Y$, then $p\mid X$ by (4); the matrix of $n\iota(\omega)$ also has all entries divisible by $p$ and the embedding would extend integrally to $\mathcal O_{n/p}$. Thus $p\nmid Y$. Equation (4) and positivity give $|X|<n$.

Set $A=(n+X)/2,\ H=(n-X)/2$. These are positive coprime integers. Indeed their only possible common prime is $p$, while $AH=NY$ is prime to $p$. The unique ideal factor of $(Y)$ supported on the primes above the prime divisors of $A$ is $\mathfrak a=(A,Y)$ and has norm $A$. To check the gcd formula prime by prime, the sum of the contributions of $(Y)$ to its rational norm at $\ell\mid A$ is exactly $v_\ell(A)$; consequently every individual prime-ideal valuation there is at most its valuation on $(A)$. At $\ell\nmid A$ the gcd ideal has trivial valuation. Choose $\alpha$ generating $\mathfrak a$, possible since $h_K=1$, and let $\beta=Y/\alpha$. Then $N\alpha=A$, $N\beta=H$, and (4) recovers the original embedding. The six generator choices are exactly the stated orbit. This proves (3) including surjectivity.

In particular an entirely explicit old marking on these embeddings is
$$
 \widetilde w_{n,c}(\iota)=w_c(\alpha,Y/\alpha),\qquad
                    (\alpha)=((n+X)/2,Y).                          \tag{5}
$$
This is well defined by the separate six-unit invariances of the physical old table. Formula (5) retains the ray of the ideal generator in the two original coordinates; replacing it by a uniform unmarked class multiplicity is not part of the identity. For $k=2h$, $h\ge1$, deleting the pairs divisible by $p$ gives exactly $u_{n,c}/u_{n/p^2,c/p}$, since both the normalized old matrix and the norm-one angular ratio are unchanged under the common division. Thus
$$
 \frac{u_{p^{2h},c}}{u_{p^{2h-2},c/p}}
   =\operatorname{AJ}_{\mathfrak m}
     \left(6\sum_{\iota:\mathcal O_{p^{2h}}\hookrightarrow\mathcal R\ {\rm opt}}
        \widetilde w_{p^{2h},c}(\iota)
           (D_*-[P_\iota]-[P'_\iota])\right).                       \tag{6}
$$
For $c=p^h\bmod180$ the logarithm of (6), with all factors as displayed, is the complete signed first-moment congruence of the split-divisor source, equation (4), at every depth. In the ternary coordinates it is the physical weighted logarithm of $Y/\bar Y$ with (4)–(5). This involves one fixed algebraic linear coordinate $Y=-v/(2\delta)$ of the optimal embedding of $n\delta$ in the fixed lattice.

There is an explicit transport formula for passing from the conic to a group quotient. For a norm-one quaternion $M$ put $h_M(z)=(M^{-1}z)/z$. Whenever the points involved avoid $0,\infty$, replacing $Q$ by $QM$ changes (1) by
$$
     \frac{1}{h_M(P_Q)h_M(P'_Q)}
            =\frac{\overline{h_M(P_Q)}}{h_M(P_Q)}.                 \tag{7}
$$
Here $P'_Q=-1/\bar P_Q$ and $M$ commutes with the descent. The functions satisfy $h_{MN}(z)=h_N(M^{-1}z)h_M(z)$. At even depth $Q/p^h$ has norm one over $\mathcal R[1/p]$. Its reduction modulo $180$ determines the coset modulo the principal level-$180$ subgroup, so the images of the two CM points in its quotient range over the finite old translates. Formula (7) keeps the multiplier lost by identifying lifts in that quotient. Equations (2) and (6) provide one fixed geometric evaluation of all the true multiplicative coefficients and all their full native shell differences. They leave open whether the signed logarithmic limit is nonzero for infinitely many study primes.


## 补证：One fixed conic function and the complete marked Hecke recurrence

完整补证原稿见 [来源笔记](../notes/2026-12-10-one-fixed-conic-function-and-the-complete-hecke-recurrence-for-the-marked-cm-shells.md)。以下保留全部证明正文。

# One fixed conic function and the complete Hecke recurrence for the marked CM shells

Use the maximal order $\mathcal R=\mathcal O_K+j\mathcal O_K$ and the conic $X$ of [the optimal embedding formula](../notes/2026-12-10-optimal-embeddings-of-prime-power-conductor-and-the-marked-tangent-values-of-the-original-angular-product.md), with the same old integer weights $w_c$. We exhibit a single rational function on a fixed finite union of curves. For every good inert $p$ its genuine Hecke correspondences produce the full primitive products of that formula. The signed limiting logarithm can be read at a single point, independent of the chosen argument in the central residue domain. The finite old state is retained by the correspondences.

## The function and its correspondences

Write $G=(\mathcal R/180\mathcal R)^\times$ and $H=\mathcal R^\times$. The norm on $\mathcal R$ is $N\alpha+N\beta$, so $H$ consists of the twelve diagonal and antidiagonal unit quaternions. Regard $w_c$ on $G$ with its stipulated zero extension. One has $w_c(su)=\epsilon(u)w_c(s)$ for $u\in H$, with $\epsilon=1$ on diagonal matrices and $-1$ on antidiagonal matrices. Indeed right diagonal multiplication rotates both quaternion coordinates by units, while right multiplication by $j$ replaces the pair by $(-\bar\beta,\bar\alpha)$. Interchanging coordinates preserves the weight, since left multiplication by the unit $j$ fixes evaluation at the origin and its old marking; simultaneous conjugation negates the weight. These statements include the support conditions, as all the transformations are by integral units. The identities are also contained in the [original divisor calculation](../notes/2026-12-10-a-fixed-split-prime-divisor-series-and-holomorphic-theta-coefficients-for-the-original-first-derivative.md).

Form the fixed variety $\mathcal X=(X\times G)/H$, where $(z,s)\cdot u=(u^{-1}z,su)$. The right action on $G$ is free, with distinct images of the twelve units. Over $K$ use the conic coordinate $z$ and put
$$
                  f_c(z,s)=z^{-6 w_c(s)}.                          \tag{1}
$$
This is a rational map to the norm-one torus defined over $\mathbf Q$. Diagonal units rotate $z$ by squares of sixth roots, and antidiagonal units invert it as well, so (1) is invariant on the orbits in $\mathcal X$. Conic descent $z\mapsto-1/\bar z$ sends its value to the inverse conjugate, as required. At fixed $c$, (1) is completely independent of the study prime.

Use additive notation for the abelian group of nonzero rational functions with multiplication as group law, so that an integer acting as an endomorphism means the corresponding power. At a good inert $p$ let $\mathcal Q_k$ be the integral quaternions of norm $p^k$ not divisible by $p$, set $\mathcal S_0=1$ (identity operator), and for $k\ge1$ use the rational correspondence
$$
       (\mathcal S_k f)(z,s)=
            \prod_{Q\in\mathcal Q_k/H}f(Q^{-1}z,sQ),\qquad
                  T_p=\mathcal S_1,\qquad ([p]f)(z,s)=f(z,ps).      \tag{2}
$$
Here and in products of correspondences the right unit quotient uses one representative of each orbit, and matrices in the state are reduced modulo $180$. Replacing $Q$ by $Qu$ changes neither term on $\mathcal X$; changing the input by $u$ reindexes the complete norm shell. All transformations are algebraic on the fixed variety. The central operator $[p]$ is invertible and commutes with each $\mathcal S_k$.

The order is right norm-Euclidean: rounding each $K$-coordinate in $\mathbf C$ to an Eisenstein integer gives norm error at most $2/3<1$. Right ideals are therefore principal. At $p$ the maximal order is $M_2(\mathbf Z_p)$. The cosets $QH$ correspond to right ideals $Q\mathcal R$; the local lattice has elementary divisors $(1,p^k)$ exactly in the primitive case. Away from $p$ these ideals give the full order locally. Containment gives paths on the $(p+1)$-regular tree of homothety classes of local lattices. Factoring a product of two integral generators amounts to specifying its intermediate lattice: at each step the $p+1$ index-$p$ sublattices are exactly the norm-$p$ correspondence. Every cyclic endpoint at distance $k+1$ has one geodesic path from the origin. To backtrack from distance $k$ to an endpoint at distance $k-1>0$ there are $p$ possibilities for the preceding edge; for return to the origin there are $p+1$. As actual lattices (and actual generators in the state), one backtrack contributes the central factor $p$. This proves the endomorphism identities
$$
   T_p\mathcal S_1=\mathcal S_2+(p+1)[p],\qquad
   T_p\mathcal S_k=\mathcal S_{k+1}+p[p]\mathcal S_{k-1}\quad(k\ge2).
                                                                    \tag{3}
$$
They can also be checked by multiplying the two generators monotonically down a chain of right ideals. The representatives differing at a vertex by a unit are identified by the action defining $\mathcal X$.

In an indeterminate $t$ the complete normalized even-depth identity is
$$
 \sum_{h\ge0}[p]^{-h}\mathcal S_{2h} t^h
       =\frac{(1-t)(1+pt)}
               {(1+pt)^2-[p]^{-1}T_p^2 t}.                          \tag{4}
$$
Indeed the full series $\sum_{k\ge0}\mathcal S_k x^k$ is $(1-[p]x^2)/(1-T_p x+p[p]x^2)$ by (3). Taking its even part and substituting $t=[p]x^2$ gives (4). All inverse power series have unit constant term. In particular only one two-step operator at $p$ acts on the same fixed function $f_1$, at every depth.

## The exact product and the full central residue domain

For a torus-valued rational function $g(z,s)$ defined at the two marked arguments, put $e(g)=g(0,1)g(\infty,1)$. At positive depth the terms of $e([p]^{-h}\mathcal S_{2h}f_1)$ are regular and nonzero since every primitive quaternion has both coordinates $p$-units. Because $w_1(p^{-h}Q)=w_{p^h}(Q)$, the fixed input in (4) yields exactly
$$
        \frac{u_{p^{2h},p^h}}{u_{p^{2h-2},p^{h-1}}}
                =e([p]^{-h}\mathcal S_{2h}f_1)^2,\qquad h\ge1.     \tag{5}
$$
For each representative $Q$ its two arguments in (2) are $P_Q=\bar\beta/\alpha$ and $P'_Q=-\bar\alpha/\beta$. Thus the right side contributes $(\alpha\beta/\overline{\alpha\beta})^{12w_{p^h}(Q)}$. On the left, the full orbit of twelve right units contributes that same quantity: the six rotations affect the ratio only by $e^4$ for $e\in\mu_6$, whose product over all six is one. The antidiagonal coset inverts the ratio, up to the same rotations, and negates its weight. The quotient deletes exactly the quaternions divisible by $p$. This verifies both the exponent and the old normalization in (5).

Here is a precise single-point reading. Use the unramified quadratic $K_p$ and the central residue domain consisting of $z\in\mathbf P^1(K_p)$ whose reduction is not on the norm-minus-one circle $N\bar z=-1$ in the residue field; in this description $\bar z$ denotes reduction only. The domain includes $0,\infty,1,-1$ for $p>2$. If $Q\in\mathcal Q_k$, then
$$
             Q^{-1}z=\frac{\bar\alpha z+\bar\beta}{\alpha-\beta z}.
$$
The zero and pole of this expression reduce to points of the norm-minus-one circle, by $N\alpha+N\beta=0\bmod p$. For any two centrally reducing arguments $z,z'$ choose primitive homogeneous coordinates. The two numerators and denominators in the homogeneous formula are units. The difference of the cross-products is $\det Q$ times the determinant of the two argument vectors. It follows that
$$
          (Q^{-1}z)/(Q^{-1}z')\equiv1\pmod {p^k}.                  \tag{6}
$$
This includes pairs with $\infty$. The same estimate holds in an unramified extension for arguments avoiding the reductions of the zeros and poles; these reductions are still in the original circle. Taking the product, multiplying by the integral exponents in (1), and applying the normalized unit logarithm gives for any such $z$
$$
 \log_p\frac{u_{p^{2h},p^h}}{u_{p^{2h-2},p^{h-1}}}
       \equiv 4\log_p\big(([p]^{-h}\mathcal S_{2h}f_1)(z,1)\big)
                                              \pmod {p^{2h}} .     \tag{7}
$$
At $z=1$ every value on the right is the value of a rational function over $K$ at a fixed algebraic argument. On inserting (7) into the original first-moment formula the error tends to zero after division by $p^{h-1}\log_p(g_p)$, of valuation $h$. The same limit results everywhere in this central domain. The statement concerns the argument $z$ on the conic. The finite state $s$, including the factor $p^{-h}$ in (4)–(7), is still present in every summand.

The conic and correspondences here are over a fixed number field (and the marked torus map descends to $\mathbf Q$). By contrast a Drinfeld quotient for the group from $\mathcal R[1/p]$ would have discriminant depending on $p$. Formula (4) makes the old state explicit before any such quotient. A nonvanishing theorem across study primes for the signed logarithmic return in (7) is still needed.


## 补证：The fixed coefficient-144 quaternionic vector and its noncritical CM boundary integral

完整补证原稿见 [来源笔记](../notes/2026-12-10-the-fixed-quaternionic-coefficient-144-vector-and-its-noncritical-cm-boundary-integral.md)。以下保留全部证明正文。

# The fixed quaternionic coefficient-144 vector and its noncritical CM boundary integral

Let $K=\mathbf Q(\delta)$, $\delta^2=-3$, $\mathcal O=\mathcal O_K$, $\mathcal R=\mathcal O+j\mathcal O$, $j^2=-1$, and fix $G=(\mathcal R/180\mathcal R)^\times$, $H=\mathcal R^\times$ of order twelve. The physical inputs are the given degree-$90$ section $C$ of $E_{225}$ and $R_*=a_{22500}/a_{22500}(O)$. Replacing the unit frame $B$ by $R_*$ preserves the original first derivative $F'(0)$ since $C(O)=0$, $B(O)=R_*(O)=1$. We identify the full old quaternionic eigensystems contributing to the logarithmic period. In particular the period is a fixed nonzero rational multiple, with the explicit local scale below, of the period of one fixed rational vector in the quaternionic transfer of $f_{144}$.

## A single-step spherical zero at every old state

Use the integer function on $G$
$$
 w(s)=\frac{D_*}{\delta}\operatorname{ev}\rho(s^{-1})
                     (C\otimes R_*-R_*\otimes C),
$$
extended by zero off the old special-unitary image $S_0$. Here $D_*$ clears the denominators of these actual test sections. Write $w_c(s)=w(s/c)$; $w$ is supported on $Ns=1\bmod180$. Left multiplication by $H$ fixes $w$: the integral quaternion units fix the evaluation at the origin. Right multiplication by a diagonal unit fixes $w$ and by an antidiagonal unit negates it, by the separate six-unit invariances and simultaneous conjugation in [the marked conic transfer](../notes/2026-12-10-one-fixed-conic-function-and-the-complete-hecke-recurrence-for-the-marked-cm-shells.md). These are different actions. For the Hecke computation we use the **left** invariance.

On $V=\mathbf C[H\backslash G]$ put the uniform Hermitian inner product and the spherical operators, for $\ell\nmid180$,
$$
 A_\ell u(s)=\frac1{12}\sum_{NR=\ell}u(Rs),\qquad [\ell]u(s)=u(\ell s).
$$
In this display and the corresponding square shell the sums use all integral norm generators. A scalar factor $1/12$ recovers the genuine cosets. The Brandt module is the usual weight-two module of the definite quaternion algebra at the principal level-$180$ subgroup: the maximal order has class number one by the norm-Euclidean argument in the marked conic transfer, so the finite double-coset set at this level is exactly $H\backslash G$. The formula for $A_\ell$ follows by factoring the local lattices through their norm-$\ell$ principal ideals. Inversion of a norm-$\ell$ matrix in the old group is $R^\dagger/\ell$, and the adjoint permutes the complete norm shell. Hence $A_\ell^*=[\ell]^{-1}A_\ell$.

For any sufficiently large inert $\ell$, put $S_{2,\ell}u(s)=12^{-1}\sum_R u(Rs)$ over the primitive norm-$\ell^2$ matrices. Then
$$
     [\ell]^{-1}S_{2,\ell} w=-(\ell+1)w,\qquad A_\ell w=0.         \tag{1}
$$
Indeed each $R/\ell$ belongs to $S_0$ on reduction. For $s\in S_0$ apply the [full evaluation-functional sphere identity (1)](../notes/2026-12-10-the-exact-cm-space-of-the-centered-first-moments-and-their-one-hundred-eight-old-coordinates.md) to the whole tensor $\rho(s^{-1})(C\otimes R_*-R_*\otimes C)$. The order of the two actions is the pullback order, so the first equality in (1) follows at that $s$. For $s\notin S_0$ all terms vanish by the same support rule, since $S_0$ is a subgroup. The tree count gives $A_\ell^2=S_{2,\ell}+(\ell+1)[\ell]$ on all of $V$. Therefore $\langle w,A_\ell^*A_\ell w\rangle=0$, which proves the asserted single-step zero in characteristic zero. In particular no limiting extraction of the first moment is needed in (1).

## The complete away-from-level systems of the physical tensor

Let $\ell=\lambda\bar\lambda$ be split with $\ell\equiv1\bmod180$ and identify $a=\lambda\bmod180$ in the norm-one group. Put $\tau=a\bmod\delta\in\{1,-1\}$ and choose $b/\bar b=\tau a$ modulo $180$. The split norm shell consists of matrices with old reductions in $S_0$ by the lift in [the oriented split transform (4)–(7)](../notes/2026-12-10-the-oriented-split-spherical-trace-and-the-exact-unary-transform-of-every-old-cm-coordinate.md). Its two covectors are $\tau(eW(b)^{-1})^{\otimes2}$ and $\tau(eW(b))^{\otimes2}$, with scalars $\lambda$ and $\bar\lambda$ respectively; $e$ denotes unary evaluation. This identity is for full covectors. The scalar simultaneous operators $W(b)^{\otimes2}$ commute with $\rho(s^{-1})$ for all $s\in S_0$, as proved there by the coprime correspondence index calculation. Both ordered tensors have the same simultaneous eigencharacter. [The physical coefficient-144 calibration](../notes/2026-12-10-the-rank-zero-coefficient-144-form-in-the-physical-moment-and-its-rational-winding-symbol.md) gives the first multiplier $\eta_{144}(a)$ and the second $\eta_{144}(\bar a)$, in the convention $\psi_{144}((\lambda))=\lambda\eta_{144}(\lambda)$. Thus, including the zeros off $S_0$,
$$
                 A_\ell w=a_\ell(f_{144})w .
                                                                    \tag{2}
$$
In particular (2) gives the eigenrelation on the whole old function rather than its value at a single matrix.

The nonzero systems appearing in $w$ are precisely
$$
 \pi_{144}\otimes\chi,\qquad
 \chi\in\widehat{(\mathbf Z/180)^\times}/\langle\chi_K\rangle .
                                                                    \tag{3}
$$
Here we use the corresponding definite quaternionic transfers on $V$. To see this, decompose the finite space into simultaneous eigensystems at the good primes. The Brandt operators there are commuting normal operators. Norm characters, which have trace a unit times $\ell+1$, are excluded by (1). On a cuspidal constituent the Jacquet–Langlands correspondence gives a weight-two cuspidal newform of fixed finite level. It has trace zero at all sufficiently large inert primes by (1), and hence agrees with its twist by $\chi_K$ outside a finite set. At the split primes this last agreement is automatic. Strong multiplicity one and the quadratic self-twist criterion give a CM constituent induced from $K$, with infinity type $(1,0)$ after choosing the embedding. See [Ribet, §4](https://doi.org/10.1007/BFb0063943).

Write its finite ideal character as $\eta$ in the same convention. Choose a conjugation-stable ray modulus containing its conductor, that of $\eta_{144}$, and $180\mathcal O$. For each unit residue $a_0$ in this ray with $Na_0=1\bmod180$, choose two generators $\lambda_i$ of prime ideals in the residue $a_0$ with distinct split rational norms. The ray-class prime ideal theorem gives these choices; degree-two prime ideals have zero density by norm. For both primes (2) gives
$$
 \lambda_i(\eta(a_0)-\eta_{144}(a_0))+
 \bar\lambda_i(\eta(\bar a_0)-\eta_{144}(\bar a_0))=0.
$$
The two rows are independent, since the divisors of $\lambda_i/\bar\lambda_i$ are supported at different prime pairs. Thus $\eta/\eta_{144}$ is trivial on the kernel of the norm reduction modulo $180$. It descends to a character of the norm image, which extends to a character of $(\mathbf Z/180)^\times$ by elementary finite abelian duality. This proves containment in (3) without presupposing a conductor bound for $\eta$ beyond the fixed ray used in this argument.

Conversely twisting by any such character is multiplication on $V$ by $U_\chi(s)=\chi(Ns)$, meaning $(U_\chi v)(s)=\chi(Ns)v(s)$. It preserves left $H$-invariance, and $A_\ell U_\chi=\chi(\ell)U_\chi A_\ell$. Because $w$ is supported on $Ns=1$, $U_\chi w=w$. The vector $w$ is nonzero. For example the [physical calibration](../notes/2026-12-10-the-rank-zero-coefficient-144-form-in-the-physical-moment-and-its-rational-winding-symbol.md) identifies its derivative with the original one; the verified finite usual-primary result at $89$ and the signed comparison give a nonzero derivative there. Equivalently one can test the finite old vector before clearing denominators, with the same physical normalization. The change from $B$ to $R_*$ at $89$ only needs the actual first derivative: over the fraction field both masses at zero equal $90$, so division around the augmentation and their derivative comparison are valid even if one has used a different integral clearing convention. Each system in the orbit of any constituent therefore actually occurs in $w$. The only Dirichlet self-twists of $f_{144}$ are $1$ and $\chi_K$: restriction of the induced representation to $G_K$ gives the two characters whose ratio has nontrivial infinity type, so a finite order twist cannot interchange them. There are $48/2=24$ distinct systems in (3). This determines their Hecke eigenvalues at every prime away from the level, while retaining their specific old vectors.

Write $w^0$ for the simultaneous isotypic projection of $w$ onto $\pi_{144}$. This is a fixed rational vector: the space and the good Brandt operators are rational and the system of $f_{144}$ is rational, so the idempotent in the finite semisimple rational Hecke algebra is rational. It retains all old multiplicities on that isotypic component. Each of the projections of $w$ onto a distinct twist is $U_\chi w^0$, including their actual normalizations, by $U_\chi w=w$. Consequently
$$
 w(s)=24w^0(s)\quad\text{at every }s\in G\text{ with }Ns=1\bmod180,
 \qquad A_\ell w^0=a_\ell(f_{144})w^0\quad(\ell\nmid180).          \tag{4}
$$
The same argument with $R_0=a_{5625}/a_{5625}(O)$ gives $f_9$ in place of $f_{144}$ by the oriented physical calibration. The reference is part of the construction; the frame $B$ alone is not asserted to be a toric eigenvector. This identification concerns the definite algebra of discriminant $3$ and the stated Type-CM test, with the cubic component for $K(\sqrt[3]{10})$ retained for $R_*$. The earlier ordinary Hamilton pair with $\pi_{300}$ uses different local inputs.

## The boundary distributions of slope one half

Take a good inert study prime $p$ and the tree of the split algebra $\mathcal R\otimes\mathbf Z_p=M_2(\mathbf Z_p)$. Use the norm-minus-one circle $\mathscr T_p=\{x\in K_p:Nx=-1\}$ as its boundary in the conic coordinate. Indeed it is the fixed set of $x\mapsto-1/\bar x$ at $p$, hence a copy of $\mathbf P^1(\mathbf Q_p)$. With base vertex $o$ given by the maximal order, cylindrical sets at depth $k\ge1$ are the residue classes in $\mathscr T_p\bmod p^k$. They are indexed by the primitive norm-$p^k$ matrices modulo **left** $H$, by their kernels $(x,1)$ modulo $p^k$. Explicitly the residue is $\bar\beta/\alpha$. The norm equation implies $N(\bar\beta/\alpha)=-1\bmod p^k$. Matrices with the same kernel differ by a left unit by the local elementary divisors, and the number of cyclic index-$p^k$ local lattices is $(p+1)p^{k-1}$. This equals the cardinality of the norm fiber modulo $p^k$ by unramifiedness. The lifting of the local lattices to global principal ideals follows from norm-Euclideanity. The kernel description also shows that inclusion of cylinders is reduction of the indicated residues.

For any old state $s\in G$ define a vertex function $b_s$ by zero on odd vertices and on an even vertex $v$ of depth $2h$, represented by $M$, by
$$
                        b_s(v)=w(p^{-h}Ms), \qquad b_s(o)=w(s).
$$
One may instead use $w^0$ throughout. The definition is independent of the left unit. At all vertices the sum over their $p+1$ neighbors is zero. At an even vertex this follows from the odd rule. At an odd vertex of depth $2h+1$ the sum is $(A_p w)(p^{-(h+1)}Ms)$: its outgoing edges have primitive matrices $RM$, and its unique return gives $RM=pM_0$, hence the exact normalized weight $w(p^{-h}M_0s)$ of the parent. Thus (1) proves the assertion at every vertex. The function carries its global old state. A norm-one quaternion $\xi\in\mathcal R[1/p]$ acting on the tree changes $b_s(\xi^{-1}v)$ to $b_{\xi s}(v)$, since $p^{-h}M$ represents the even vertex up to the left stabilizer $H$. In particular it is invariant under the principal level-$180$ subgroup. No local assumption at the ramified prime $3$ has been changed.

For either root $\rho$ of $\rho^2=-p$ and a directed edge $e=(v_-,v_+)$ put
$$
               a_\rho(e)=b_s(v_+)-\rho^{-1}b_s(v_-).
$$
The sum of $a_\rho$ over the $p$ forward continuations of $e$ is precisely $\rho a_\rho(e)$, by the neighbor identity and $\rho^2=-p$. This is the weight-two edge refinement for the unnormalized $U_p$ given by the sum on forward edges. On a forward cylinder inside $e$ assign masses $\rho^{-j}a_\rho(e')$ to the subcylinders ending $j$ steps later. The sum relation is exactly distribution compatibility. These masses are bounded by a fixed constant times $p^{j/2}$ in absolute value. Riemann sums for every locally analytic test converge: changing the tags after $j$ refinements changes a Lipschitz test by $O(p^{-j})$ in absolute value, and the nonarchimedean sum is bounded by the largest product. The same proof works for tests Hölder of order greater than $1/2$. Thus these formulas supply the noncritical distribution-valued lift directly. They are equivariant under the stabilizer action by transport of the edges and of the tags. Any lift satisfying this growth bound and the refinement rule has the given integral on a locally analytic test, by the same approximation. This construction uses neither a change of discriminant nor an extension of an external control theorem to our old ramified place.

On the whole boundary from $o$, the masses are $\rho^{-k}a_\rho(e)$ at depth $k\ge1$. Their sum at the first level is $(p+1)b_s(o)/p$. At depth $2h$ they are $(-p)^{-h}b_s(v)$; at depth $2h+1$ they are $(-p)^{-h}b_s(v_-)/p$. The two refinements therefore give the same whole-boundary distribution in this normalization with zero odd vertex function. Denote it by $\mu_{p,s}^w$ or $\mu_{p,s}^{w^0}$ as appropriate. Its dependence on the fixed finite old state has not been removed.

## The exact logarithmic test

For an even sphere matrix $M=Q(\alpha,\beta)$ take $P_M=\bar\beta/\alpha$ and define
$$
             x_M=P_M/\sqrt{-NP_M},\qquad
               \sqrt{-NP_M}\in1+p^{2h}\mathbf Z_p .
$$
This is well defined, lies in $\mathscr T_p$, and has the prescribed reduction modulo $p^{2h}$. The alternative point $P'_M=-1/\bar P_M$ gives precisely the same $x_M$. Indeed $P'_M=P_M/(-NP_M)$ and the corresponding square roots are reciprocal. Left units either preserve the marked point or interchange these two. The logarithm of the midpoint is exactly
$$
          \log_p x_M=-\tfrac12\log_p(\alpha\beta/\overline{\alpha\beta}).
$$
At old state $s=1$ the logarithmic Riemann sum on the even level, with the cleared weight of the physical pair $(C,R_*)$, is consequently $-1/(24(-p)^h)$ times the logarithm of the complete quotient $u_{p^{2h},p^h}/u_{p^{2h-2},p^{h-1}}$ for that pair. The factor twelve counts the left unit lifts. The signed full-shell identity [at the marked derivative, equation (4)](../notes/2026-12-10-a-fixed-split-prime-divisor-series-and-holomorphic-theta-coefficients-for-the-original-first-derivative.md) applies to the physical reference by the identical bilinear comparison with its mass $p+1$ and zero mass of $C$. Set $g_p=(1+p\delta)/(1-p\delta)$. Taking the limit gives
$$
 \boxed{\displaystyle
  24\int_{\mathscr T_p}\log_p x\,d\mu_{p,1}^{w^0}(x)
   =\int_{\mathscr T_p}\log_p x\,d\mu_{p,1}^{w}(x)
   =\frac{2D_*(p+1)\log_p g_p}{p\delta}\,F'(0).}                   \tag{5}
$$
The first equality already holds for the whole distributions: $N(p^{-h}M)=1$ at every even vertex, so (4) applies at each one before summation, and odd cylinder masses follow from their parents. For $s=1$ the total mass vanishes because $w(1)=0$. Thus the marked logarithmic integral is insensitive to a constant added to the logarithm. Equation (5) makes the coefficient-144 quaternionic eigensystem and its specific old vector independent of $p$. The study prime enters the boundary, the refinements and the local logarithm. A comparison with a logarithm of a fixed algebraic Heegner divisor would have to retain its nontrivial cubic old component and the supersingular, unramified local refinement. Nonvanishing of this period at infinitely many $p$ remains open.


## 补证：The two fully marked toric old lines and their complete Mellin transforms

完整补证原稿见 [来源笔记](../notes/2026-12-10-the-two-oriented-toric-old-lines-and-the-complete-mellin-transform-of-the-fixed-coefficient-144-vector.md)。以下保留全部证明正文。

# The two oriented toric old lines and the complete Mellin transform of the fixed coefficient-144 vector

Use the definite quaternion algebra of discriminant $3$, its maximal order $\mathcal R=\mathcal O_K+j\mathcal O_K$ for $K=\mathbf Q(\sqrt{-3})$, $H=\mathcal R^\times$, and $G=(\mathcal R/180)^\times$. Let $C=s_{225}$ and $R=a_{22500}/a_{22500}(O)$ be the rigidified degree-$90$ sections of the [physical comparison](../notes/2026-12-10-the-rank-zero-coefficient-144-form-in-the-physical-moment-and-its-rational-winding-symbol.md). Put $V_+=C\otimes R$, $V_-=R\otimes C$ and
$$
 w_\pm(s)=(e\otimes e)\rho(s^{-1})V_\pm\quad(s\in S_0),\qquad
 w_\pm(s)=0\quad(s\notin S_0).
$$
Here $e$ is evaluation at the origin and $S_0$ is the group of old reductions of rational special unitary quaternions. Let $\phi_\pm$ denote the fixed projection of $w_\pm$ onto the complete $\pi_{144}^B$-isotypic component of the level-$180$ Brandt space. We use the actual two vectors, including the normalization of both sections. Their difference times $D_*/\delta$ projects to the rational vector of [the noncritical boundary formula](../notes/2026-12-10-the-fixed-quaternionic-coefficient-144-vector-and-its-noncritical-cm-boundary-integral.md). We calculate the right action at all old torus units, including the two possible quadratic directions invisible on the norm-one group, and the complete wild Mellin transform on each of the two resulting lines. We also identify the normalized compact global torus integral at every finite character.

### Detecting the projected vector on the norm-one fiber

The proof of (1)–(4) of the boundary formula applies to each tensor separately. The inert two-step sphere identity holds on the full evaluation covector, and the split sphere gives the eigencharacter of $W(b)\otimes W(b)$ on either ordered tensor. The left single-step sphere at an inert prime thus kills $w_\pm$, and the good systems in each $w_\pm$ lie in the twists $\pi_{144}^B\otimes\chi$ by characters of $(\mathbf Z/180)^\times$. Multiplication by $\chi(Ns)$ fixes $w_\pm$ and permutes all these distinct systems, with stabilizer $\{1,\chi_K\}$ where $\chi_K=\chi_{-3}$. In particular
$$
 w_\pm(s)=24\phi_\pm(s)\qquad(Ns=1\bmod180).                         \tag{1}
$$
For a vector $z$ in that same $\pi_{144}^B$ component with $\chi_K(Ns)z(s)=z(s)$, its values on the entire norm-one fiber determine it. Indeed the indicator of this fiber is the average of the $48$ multipliers $\chi(Ns)$. Projection of their sum applied to $z$ back to $\pi_{144}^B$ retains exactly $z$ and its equal self-twist. Hence the projection of the restriction extended by zero is $z/24$. All right torus-unit translates of $\phi_\pm$ still satisfy the self-twist condition, since $\chi_K(Nt)=1$ for an old quadratic unit $t$.

### A split sphere at any old norm

For an old unit $t\in(\mathcal O_K/180)^\times$, write $D_t=\operatorname{diag}(t,\bar t)$. Use the finite ideal convention $\psi_d((\lambda))=\lambda\eta_d(\lambda)$ for degree-one prime generators, and write $\vartheta=\eta_{22500}/\eta_{225}$, the cubic character of $K(\sqrt[3]{10})/K$ in this convention. We prove the complete right relations
$$
          \phi_+(sD_t)=\vartheta(t)\phi_+(s),\qquad
          \phi_-(sD_t)=\vartheta(t)^{-1}\phi_-(s) .                 \tag{2}
$$
On the norm-one subgroup, (2) follows from the [oriented unary transform (3)–(4)](../notes/2026-12-10-the-oriented-split-spherical-trace-and-the-exact-unary-transform-of-every-old-cm-coordinate.md). In fact if $a$ has norm one, $b/\bar b=\tau a$ with $\tau=a\bmod\delta=\pm1$, then $\rho(D_a)=U_\tau W(b)\otimes U_\tau W(b)^{-1}$. The two physical sections are even. On passing to right translation in $w_+$, the pullback action on its input is $\rho(D_a^{-1})$, of eigenvalue $w_R(b)/w_C(b)=\vartheta(b)^{-1}=\vartheta(a)$. Here $w_C,w_R$ are the two actual unary eigencharacters. The ratio is the relative orientation in the physical comparison. The entire right action commutes with the left Hecke projections.

To include arbitrary norm, choose a split prime generator $\lambda\equiv1/\bar t\bmod180$, put $\ell=N\lambda$ and $q=\lambda/\bar\lambda$. For each quaternion $M$ of norm $\ell$, the rational matrix $G_M=M\operatorname{diag}(1/\bar\lambda,1/\lambda)$ is special unitary and has reduction $M D_t$. Its denominator is one or $\ell$, and its old sign is positive since $\ell$ splits. The geometric computation of the two axes in (5) of the oriented unary transform applies before multiplication by its old diagonal factor. It gives
$$
 \frac1{12}\sum_{NM=\ell}(e\otimes e)\rho(G_M^{-1})
  =(e\otimes e)\{\lambda (W(\lambda)^{-1}\otimes1)
                         +\bar\lambda(1\otimes W(\lambda))\}.        \tag{3}
$$
To check its applicability without a condition on $\ell\bmod180$, the intermediate lattices at $\ell$ are the same $\ell+1$ pairs of perpendicular split lines. One gives the integral correspondence. On the other $\ell$ lines the additive sum over $k\bmod\ell$ kills exactly the pairs $ij\ne0$; the two remaining axis sums have normalization $\sqrt\ell$ and slopes $q^{-1},q$. This calculation requires only $\ell\nmid 180$ and that $\ell$ split. Replacing $\sqrt\ell T_{q^{-1}},\sqrt\ell T_q$ by the two terms of (3) uses (1) of that source. The congruence $\ell\equiv1\bmod180$ in its subsequent application made $M$ itself an old special unitary element. Here it is $MD_t$ which belongs to $S_0$.

Put $s'=D_t^{-1}sD_t$. On $S_0$ the actual conjugation, with its scalar, is
$$
 \rho(s'^{-1})=(W(\lambda)\otimes1)\rho(s^{-1})(W(\lambda)^{-1}\otimes1).
                                                                    \tag{4}
$$
Indeed $U=\operatorname{diag}(q,1)$ differs from $D_t\bmod180$ by a scalar. Choose a rational special unitary lift $k$ of $s^{-1}$ integral and congruent to $1$ modulo $\ell^2$ at the two primes above $\ell$. Weak approximation in the rational Cayley coordinates gives this additional open condition. The conjugate $U^{-1}kU$ is then integral at $\ell$, and has the same least denominator as $k$ away from $\ell$, since $U$ is integral unimodular there. Both denominators are prime to $180\ell$. Apply the coprime-index correspondence product to the two expressions for $kU=U(U^{-1}kU)$. The two special unitary signs coincide and the common scalar normalizing $W(\lambda)$ cancels, proving (4) with the displayed pullback order. It also proves that conjugation by $D_t$ preserves $S_0$ in both directions.

For $Ns=1$, the left Brandt operator at $\ell$ evaluated on $sD_t$ is $24a_\ell(f_{144})\phi_+(sD_t)$: every twist contributes the factor $\chi(\ell Nt)=1$. To evaluate the same left sum use $MsD_t=G_Ms'$ on reduction. Compose (3) with (4) and apply it to $V_+$. The simultaneous $W(\lambda)\otimes W(\lambda)$ commutes with $\rho(s^{-1})$ by the coprime simultaneous correspondence identity in the oriented unary transform. This gives
$$
 24a_\ell(f_{144})\phi_+(sD_t)
     =\big(\lambda w_C(\lambda)^{-1}+\bar\lambda w_R(\lambda)\big)w_+(s).
                                                                    \tag{5}
$$
Outside $S_0$ in the norm-one fiber both sides vanish, since $MsD_t=G_Ms'$ stays outside $S_0$. For two split primes in the prescribed old ray class the coefficient rows $(\lambda,\bar\lambda)$ are independent by their distinct prime divisors. Substitute the ideal-character formula for $a_\ell(f_{144})$, then separate these rows. Since $t=\bar\lambda^{-1}$ on the old units and both unary and finite ideal characters take value one at the split rational norm $\ell$, we obtain
$$
       \phi_+(sD_t)=\xi(t)\phi_+(s),\qquad
       \xi(t)=(w_C(t)\eta_{144}(t))^{-1}=w_R(t)\eta_{144}(t).
                                                                    \tag{6}
$$
The detection following (1) extends the equality to all old states. For the reversed tensor the eigenvalue is $\xi^{-1}$. These vectors are nonzero since their difference gives the established original nonzero example, and the two orientations are conjugate under the rigid old involution.

Both $\xi$ and $\vartheta$ are trivial on rational units. On the norm-one subgroup they already agree. Moreover $t^2/(Nt)=t/\bar t$ has norm one, so $\xi/\vartheta$ is quadratic. The local unit quotients by rational units at $4,9,5$ have orders $6,9,6$ respectively. At $4$ and $5$ the norm induces the surjection to rational units modulo squares, with quotient of order two in each case. This follows from surjectivity of the norm on units of an unramified quadratic extension; at $5$ it also follows on the residue field. Thus the only remaining quadratic characters are products of the norm characters from $-4$ and $5$. For $\lambda=3+\omega,4+\omega$ of norms $7,13$ the [complete trace-fiber certificate, (5) and table](../notes/2026-12-10-the-single-coefficient-nine-cm-form-in-the-physical-first-moment-and-its-cubic-galois-projector.md) gives $w_C(\lambda)=\omega^2,-1$. The actual traces $5,2$ of $E_{144}$ give $\eta_{144}(\lambda)=1,-\omega^2$ respectively in the same two orientations. Thus (6) takes a cubic value at both generators. Their rational norms have respective quadratic signs $(-,-),(+,-)$ at $4,5$ and separate the two characters. This proves (2).

At the ramified old prime $3$ the torus also has a uniformizer modulo rational scalars. Its action is fixed by the same calculation and the global principal element $\delta$. Indeed $D_\delta$ normalizes $\mathcal R$ and its principal levels: on a quaternion matrix conjugation by $D_\delta$ just negates its off-diagonal entries. It fixes $w_\pm$ under conjugation, since this is the integral unitary change $\operatorname{diag}(1,-1)$ on the two sections and their evaluation. One can use a rational special unitary lift and its conjugate to see directly that the old correspondence signs agree. This conjugation preserves every good sphere and hence fixes $\phi_\pm$. In the adelic right action by the idele $\delta_3$, left multiply by $D_\delta^{-1}\in B^\times(\mathbf Q)$. At $3$ one now has precisely this conjugation. At $2,5$ one has the same conjugation followed by the right old unit $D_u$, with $u_2=u_5=\delta^{-1}$ and $u_3=1$. Away from the level the remaining matrices are integral units. Consequently the right multipliers are $\vartheta(u)^{\pm1}$, exactly as dictated by triviality on the global principal idele $\delta$. At the two unramified old primes rational powers already account for the other valuations. Thus (2) also determines the entire local old torus type. In the ideal convention for the global Hecke character $\xi_{10}((\lambda))=\vartheta(\lambda)$ away from the conductor, the value of its adelic old component on a unit $t$ is $\vartheta(t)^{-1}$ by the principal idele relation. The positive oriented vector therefore pairs with the character $\xi_{10}$ in an integral containing the product of the vector and the character.

### The complete analytic transform and its finite toric integrals

Let $p$ be a sufficiently large good inert prime under the signed comparison, put $r=p+1$, $g=(1+p\delta)/(1-p\delta)$ and $\mathscr T=\{x\in K_p:Nx=-1\}$. Mark the principal quotient of this torsor by $j(x)=-\log_p(x)/\log_p(g)$. This lies in $\mathbf Z_p$ and is insensitive to the Teichmüller factor. For the distributions of the noncritical boundary formula write
$$
       \mathcal M_{\pm}(Y)=
             \int_{\mathscr T}(1+Y)^{j(x)}\,d\mu_{p,1}^{\phi_\pm}(x),
             \qquad |Y|_p<1 .
$$
No denominator-clearing factors from the rational difference of the tensors occur in this definition. Define the convergent analytic product
$$
 \mathcal L_{\rm even}(Y)=\prod_{i\ge1}\frac{\Phi_{p^{2i}}(1+Y)}p .
$$
For every fixed closed disk strictly inside the open unit disk, the factors tend to one since $(1+Y)^{p^k}\to1$ uniformly there. Put $U_R=D_R/D_B$, where $D_R$ is the actual signed angular coordinate of $R$ and $B$ is the original unit frame with $B(O)=1$. Then $U_R(0)=1$, and at the good primes in question $U_R$ is a bounded unit. Write $a^{BB}$ for the bounded unit in (5) of [the all-depth graph calculation](../notes/2026-12-10-the-bounded-old-matrix-alphabet-at-all-depths-and-the-first-integral-moment-of-the-single-original-theta-coordinate.md), with $a^{BB}(0)=r$. In the variable $\tau=1+Y$ put $\iota Y=\tau^{-1}-1$. The exact analytic identities are
$$
 \begin{aligned}
  24\mathcal M_+(Y)&=p^{-1}\mathcal L_{\rm even}(Y)\,
                          a^{BB}(Y) F(\iota Y)U_R(Y),\\
  24\mathcal M_-(Y)&=p^{-1}\mathcal L_{\rm even}(Y)\,
                          a^{BB}(Y) U_R(\iota Y)F(Y).
 \end{aligned}                                                       \tag{7}
$$

Indeed at depth $2h$ the boundary kernel $(x,1)$ is the same primitive line as $(1,\theta_0\epsilon g^j)$ in the all-depth graph. Thus $x=(\theta_0\epsilon g^j)^{-1}\bmod p^{2h}$ and $j(x)=j\bmod p^{2h-1}$. The primitive embeddings form all the cylinders, with one left unit orbit per cylinder. The rigid graph evaluation has old sign $(-1)^h$; its product with the cylinder mass scale $(-p)^{-h}$ is $p^{-h}$. By (1) the finite sums for $24\mathcal M_\pm$ are therefore $p^{-h}b_h^{C,R}$ and $p^{-h}b_h^{R,C}$ evaluated at $\tau$, with any representatives of the cyclic exponents. Changing each tag by a multiple of $p^{2h-1}$ changes the transform by a quantity tending to zero on every such closed disk. In fact $\tau^{p^{2h-1}}-1$ has norm $O(p^{-(2h-1)})$ there with a disk-dependent constant; this follows by raising a uniformly principal unit to further $p$-powers. The cylinder mass costs at most $O(p^h)$ in this estimate.

The original finite signed division writes $b_h=P_h a_h$, $P_h=\prod_{i<h}\Phi_{p^{2i}}(\tau)$ with $i\ge1$, and the classes $a_h$ agree with their bounded limits modulo $\Psi_h=Y\prod_{i=1}^h\Phi_{p^{2i-1}}(\tau)$. This remains true with the marked reference $R$ by the same finite perfect pairing of the two inverse angular components. In particular the limits in the two orientations are $a^{BB}F^\iota U_R$ and $a^{BB}U_R^\iota F$. All integral congruences allow the fixed old exclusions. On the closed disk the difference after multiplying by $p^{-h}P_h$ tends to zero since $P_h\Psi_h=\tau^{p^{2h-1}}-1$. Finally $p^{-h}P_h\to p^{-1}\mathcal L_{\rm even}$. This proves (7) analytically throughout the open disk, including the normalization at the trivial character.

For precision about its global interpretation, view $\phi_\pm$ as the weight-two definite forms with spherical vector at $p$, and Haar probability on $K^\times\mathbf A_\mathbf Q^\times\backslash\mathbf A_K^\times$ (the archimedean compact quotient is included with probability one). Fix a Teichmüller $x_0\in\mathscr T$ and let $g_{2h}$ have trivial components off $p$ and send the local root vertex to the depth-$2h$ vertex on the path to $x_0$. Its projective scalar can be chosen to give determinant one at $p$. For a finite principal character $\chi$ of order dividing $p^{2h-1}$ let $\widetilde\chi$ be the anticyclotomic idele-class character with trivial old unit components and value $\chi^{\,j(t/\bar t)}$ on a local $p$-unit $t$, where the notation means evaluation of the chosen cyclic root $\chi=\tau_\chi$ at the integer $j(t/\bar t)$. The same logarithm quotient defines $j$ on norm-one units. The character exists by class number one, since the local formula kills rational units and the six global units. The cubic character is unramified and trivial at the inert $p$: an unramified local uniformizer is rational and the character is anticyclotomic of odd order. Put
$$
 {\cal I}_{h,\pm}(\chi)=
 \int_{K^\times\mathbf A_\mathbf Q^\times\backslash\mathbf A_K^\times}
       \phi_\pm(tg_{2h})\,\xi_{10}^{\pm1}(t)\widetilde\chi(t)\,dt .
$$
Then
$$
     \mathcal M_\pm(\tau_\chi-1)
                 =(-1)^h(p+1)p^{h-1}{\cal I}_{h,\pm}(\chi).          \tag{8}
$$
Indeed every torus class has unit representatives at all finite places by class number one. At the old places (2) cancels the character, and away from $p$ the other unramified factors are trivial on units. The quotient by the global units does not change a normalized integral of this invariant integrand. Locally $t\mapsto t/\bar t$ on unramified quadratic units is onto the norm-one group and carries Haar probability to Haar probability. Its translate by $x_0$ ranges once with uniform mass over the $(p+1)p^{2h-1}$ boundary cylinders. The orientation of $D_t$ acts as $x\mapsto (t/\bar t)x$ in the conic coordinate, so the cyclic character is exactly the tag in (7), with $j(x_0)=0$. At an even vertex represented by $M$ the spherical value adelically is $\phi_\pm(p^{-h}M\bmod180)$: taking the local vertex $(p^{-h}M)^{-1}o$ and left multiplying by the global quaternion $p^{-h}M$ leaves these old components and integral units at the other primes. This proves (8) with the even-level cylinder scale and no ambiguity from old volumes.

Thus every principal character of exact order $p^{2h-1}$ reads the single original angular coordinate, with its marked involution as appropriate, from a compact global torus integral of a fixed vector with a specified cubic old character. The factor $\mathcal L_{\rm even}$ in (7) vanishes instead on nontrivial characters of positive even conductor exponent in the principal variable. At the origin it is one; a first derivative in (7) recovers the earlier logarithmic normalization. In particular all low-order comparisons retain the marked reference unit and the original tame line. Infinitude of primes with nonzero derivative is still a separate arithmetic assertion.


## 补证：The full Cauchy differential and its marked away-prime Hecke equations

完整补证原稿见 [来源笔记](../notes/2026-12-10-the-away-prime-hecke-equations-for-the-full-boundary-cauchy-kernel-and-its-fixed-cm-pole-divisors.md)。以下保留全部证明正文。

# The away-prime Hecke equations for the full boundary Cauchy kernel and its fixed CM pole divisors

Use either oriented physical vector $\phi=\phi_+$ or $\phi_-$ in the fixed quaternionic representation of $f_{144}$ constructed in [the full toric calculation](../notes/2026-12-10-the-two-oriented-toric-old-lines-and-the-complete-mellin-transform-of-the-fixed-coefficient-144-vector.md). It is a function on $H\backslash G$ for $H=\mathcal R^\times$ of order twelve and $G=(\mathcal R/180)^\times$, with $\mathcal R=\mathcal O_K+j\mathcal O_K$. We take $\delta^2=-3$ and $K=\mathbf Q(\delta)$. At any sufficiently large good inert $p$ its genuine boundary distributions $\mu_s=\mu_{p,s}^{\phi}$ are defined at all old states $s\in G$, using the fixed root of the tree and the circle $\mathscr T_p=\{x\in K_p:Nx=-1\}$. In particular
$$
     \int_{\mathscr T_p}\log_p x\,d\mu_1(x)
          = \begin{cases}
             (p+1)\log_p(g_p)F'(0)/(24p)&(\phi_+),\\
             -(p+1)\log_p(g_p)F'(0)/(24p)&(\phi_-),
            \end{cases}\qquad
 g_p=(1+p\delta)/(1-p\delta).
                                                                    \tag{1}
$$
This follows by taking the single linear coefficient in (7) of the toric calculation with its explicit inverse marking. Here we prove a Hecke equation for the *entire* Cauchy kernel on the complement of that circle. Its specialization supplies fixed rational functions with disjoint new CM divisor supports at all good split auxiliary primes. Their logarithmic periods are computed with exactly the same family of distributions as (1).

## An away-prime equation on every physical cylinder

Let $\ell\nmid180p$ be prime and let $\mathcal Q_\ell$ denote all integral norm-$\ell$ quaternions, viewed as the matrices $\left(\begin{smallmatrix}\alpha&-\bar\beta\\ \beta&\bar\alpha\end{smallmatrix}\right)$. The projective action on the circle is $x\mapsto(\alpha x-\bar\beta)/(\beta x+\bar\alpha)$. All these transformations preserve both the circle and its root, since their determinant is an $\ell$-unit at $p$ in the sense $v_p(\ell)=0$. For any circle cylinder $B$ one has
$$
 \frac1{12}\sum_{R\in\mathcal Q_\ell}\mu_{Rs}(RB)
                                      =a_\ell(f_{144})\mu_s(B).      \tag{2}
$$
In old-state subscripts the rational integer matrices of old-invertible determinant are reduced modulo $180$. For a proof take $B$ of even depth $2h$, represented by the primitive norm-$p^{2h}$ quaternion $M$ with local kernel equal to this cylinder. Its mass is $(-p)^{-h}\phi(p^{-h}Ms)$ by [the single-step boundary formula](../notes/2026-12-10-the-fixed-quaternionic-coefficient-144-vector-and-its-noncritical-cm-boundary-integral.md). Apply the genuine left Brandt eigenrelation at $\ell$ to the old state $p^{-h}Ms$. We reindex the matrices $R_1M$ up to left $H$ by the kernel of $R_1M$ at $\ell$. Since $M$ is invertible at $\ell$, this gives all $\ell+1$ kernels, exactly once. For such a kernel fix the left-unit class of $R\in\mathcal Q_\ell$ whose kernel it is. Then $M'=R_1MR^\dagger/\ell$ is integral: locally at $\ell$ the columns of $R^\dagger$ lie in the common kernel, and everywhere else $\ell$ is a unit. It has norm $p^{2h}$, is primitive at $p$ and its kernel there is $R$ applied to the kernel of $M$. From $R_1 M=M'R$ we obtain precisely the summand on the left of (2). Changing $R$ by a left unit $u$ changes $M'$ by right multiplication by $u^{-1}$ and leaves this mass unchanged. Restoring all twelve representatives gives the factor in (2). At the root the assertion is the ordinary Hecke equation times $(p+1)/p$, and at odd depth it follows by subdivision into the next even cylinders.

For locally analytic functions the corresponding integral identity follows by Riemann sums. The order bound $O(p^{k/2})$ on depth-$k$ cylinder masses pays for the $O(p^{-k})$ error in each tag, also after applying one of the finitely many root-preserving fractional transformations. In particular an equivalent form of (2), valid for each such test $H$, is
$$
 12a_\ell(f_{144})\int H(x)\,d\mu_s(x)
        =\sum_{R\in\mathcal Q_\ell}\int H(R^{-1}x)\,d\mu_{Rs}(x).
                                                                    \tag{3}
$$

## A Cauchy differential at the two CM endpoints

Let $\Omega_p=\mathbf P^1(\mathbf C_p)\setminus\mathscr T_p$ in the chosen geometrically split conic coordinate. On its affine chart put
$$
   \omega_s(z)=\int_{\mathscr T_p}\frac{dz}{z-x}\,d\mu_s(x),
   \qquad m_s=\mu_s(\mathscr T_p)=\frac{p+1}{p}\phi(s).
$$
On any affinoid positively separated from the circle the finite tagged Cauchy sums converge uniformly, by the same mass and first-difference estimates with a constant depending on the separation. They define a rigid differential there. At infinity it has residue $-m_s$ as follows by expanding $(z-x)^{-1}$ in $1/z$. For a boundary disk separated by an edge, its residue facing the disk is $\mu_s$ of the corresponding cylinder, by uniform convergence on an adjacent annulus and the simple poles of the finite tagged Cauchy sums. In particular $m_1=0$ and $\omega_1$ is regular at both $0$ and $\infty$.

For $R=\left(\begin{smallmatrix}a&b\\c&d\end{smallmatrix}\right)$ the complete Hecke equation is
$$
    12a_\ell(f_{144})\omega_s(z)=
       \sum_{R\in\mathcal Q_\ell}
        \left(R^*\omega_{Rs}(z)+m_{Rs}\frac{c\,dz}{cz+d}\right).
                                                                    \tag{4}
$$
Indeed $Rz-x=(a-cx)(z-R^{-1}x)/(cz+d)$. Apply $d_z\log$ to this rational identity and integrate (3). At the possible zero of $cz+d$ the meromorphic terms on the right cancel as prescribed by the identity. Formula (4) retains the mass at every old state. Dropping the correction on states other than the physical root could change the differential.

There is a direct interpretation of (1) as the integral of this actual Cauchy differential between the two CM points. For $a,b$ in the affine part away from the circle use the chosen branch of $\log_p$ and take
$$
 I_s(a,b)=\int_{\mathscr T_p}\log_p((b-x)/(a-x))\,d\mu_s(x).
$$
The integrand is locally analytic on the compact circle. Its endpoint differential in $b$ is $\omega_s(b)$, it is additive under adjoining an intermediate endpoint, and its definition is the limit of integrals of the finite rational logarithmic differentials. When $m_s=0$, letting $b$ tend to infinity replaces $\log_p(b-x)$ in the integral by zero: its constant $\log_p b$ multiplies zero and the remaining analytic test tends to zero in a Lipschitz norm. Thus $I_1(\infty,0)=\int\log_p x\,d\mu_1(x)$, since $\log_p(-1)=0$. This is a marked analytic open-curve integral; no identification with an algebraic point on a Jacobian is needed for (1) or (4).

## Split CM divisors in a fixed finite set of old copies of the conic

For every good auxiliary prime $\ell$ define, independently of $p$, a tuple in $\prod_{t\in G}K(z)^\times$ by
$$
           H_{\ell,t}(z)=
                  \prod_{\substack{R\in\mathcal Q_\ell\\R=t\bmod180}}
                        R^{-1}z,\qquad
           R^{-1}z=\frac{\bar\alpha z+\bar\beta}{-\beta z+\alpha}.
                                                                    \tag{5}
$$
An empty component is one. Each factor takes the norm-minus-one circle into itself at a different good study prime, and so neither vanishes nor has a pole there. Equations (1) and (3) give the exact value
$$
       \sum_{t\in G}\int\log_p H_{\ell,t}(x)\,d\mu_t(x)
                       =12\,a_\ell(f_{144})\int\log_p x\,d\mu_1(x).
                                                                    \tag{6}
$$
All factors in the products, including the scalar in each fractional transformation, occur in this equality. The coefficients are fixed rational functions on the split conic over $K$.

For distinct good split $\ell$ the tuples in (5) are multiplicatively independent even modulo tuples of constants. Here is the divisor check. The axial matrices with $\alpha\beta=0$ account for $24$ of the $12(\ell+1)$ norm generators: there are two split prime factors and six units on either nonzero coordinate. All other matrices give zeros and poles at the two distinct CM points $R0,R\infty$, neither of which is an axis point. For these matrices $(\alpha,\beta)=\mathcal O_K$, since a common prime factor must have norm $\ell$, and after division the sum of the two remaining integral norms would be one, forcing an axis. The same holds with either coordinate conjugated. If two zeros coincide, their right quotient in the projective group fixes zero. In the positive unitary quaternion model this forces the quotient to be diagonal $D_u$, $u\in K^\times$. Right multiplication by $D_u$ multiplies both first-column entries by $u$. Primitivity of both columns' first-coordinate pairs shows $u$ is a global unit; the two quaternion norms are consequently equal. If a zero equals a pole the right quotient instead exchanges the two axis points and has the form $jD_u$, again with $u$ a unit by the same primitivity for the interchanged column. Within one old component $t$ this would give $jD_u=1\bmod180$, which is impossible. This argument works with the actual quaternion quotient $R^{-1}R'$; no projective rescaling of either integral representative is necessary. Thus at least one new divisor point survives for each split prime, and none of its non-axis points reappears at another such prime. This proves independence. The CM property of $f_{144}$ also gives $a_\ell(f_{144})\ne0$ at each good split $\ell$: a vanishing trace of a generator times a unit would make the generator and its conjugate associates despite their distinct prime ideals.

Consequently infinitude of the usual primary group at one of the retained inert study primes forces (6) to vanish on this entire family with distinct algebraic divisor supports. For every split auxiliary $\ell\ne p$ the converse follows as well. The period values on the family obey the exact single-eigensystem relation (6), so the independence of its divisors supplies no extra independent scalar values. The remaining question is nonvanishing of the marked integral (1) as the study prime varies.


## 补证：Exact primitive Fourier energy and uniform old-state frequencies on the physical shells

完整补证原稿见 [来源笔记](../notes/2026-12-10-the-exact-primitive-fourier-energy-and-the-old-state-frequencies-of-the-physical-coefficient-144-periods.md)。以下保留全部证明正文。

# The exact primitive Fourier energy and the old-state frequencies of the physical coefficient-144 periods

Let $\phi$ be either of the two fixed oriented vectors of [the toric calculation for $E_{144}$](../notes/2026-12-10-the-two-oriented-toric-old-lines-and-the-complete-mellin-transform-of-the-fixed-coefficient-144-vector.md). Work on $V=\mathbf C[H\backslash G]$, $G=(\mathcal R/180)^\times$ and $H=\mathcal R^\times$, with its uniform probability inner product. Both vectors have $\phi(1)=0$, take values in the fixed coefficient field $K=\mathbf Q(\sqrt{-3})$, are nonzero on the norm-one fiber, and generate components of the same weight-two Brandt system. For an inert good study prime $p$ put $r=p+1$ and let $\mathscr T_p=\{x\in K_p:Nx=-1\}$ with its norm-one group acting by multiplication. At depth $2h$ the $(p+1)p^{2h-1}$ residue classes of this torsor are represented by the primitive norm-$p^{2h}$ quaternions $M$ modulo left $H$, using their kernels in the conic chart. Define the algebraic function on this finite torsor by
$$
   X_h(x)=\phi(p^{-h}M\bmod180),\qquad X_0=\phi(1)=0,
   \qquad D_h=(p+1)p^{2h-1}\quad(h\ge1).
$$
The actual depth-$2h$ boundary mass is $(-p)^{-h}X_h(x)$. In what follows the Fourier transform of $X_h$ itself uses probability normalization and a fixed complex embedding. All estimates have constants independent of the study prime and of the depth.

## Frequencies of individual old residues

For an arbitrary fixed function $B$ on $H\backslash G$ and any old state $s$, write $B_{\rm av}(s)$ for the average of $B$ on its full norm fiber $N^{-1}(Ns)$ modulo left $H$. Then
$$
 \left|\frac1{D_h}\sum_{M\bmod H} B(p^{-h}Ms)-B_{\rm av}(s)\right|
 \ \le\ C_G\|B-B_{\rm av}\|_2\,
           \frac{(2h+1)p^h+(2h-1)p^{h-1}}{D_h}.                    \tag{1}
$$
All matrices in this display are primitive of norm $p^{2h}$. The constant can be taken as $\sqrt{|H\backslash G|}$ for the stated probability norm.

Indeed let $[p]B(s)=B(ps)$ and let $A_p$ be the unnormalized single-step Brandt operator, with each direction counted once. Write $T_0=1,T_1=A_p$ and $T_j=A_pT_{j-1}-p[p]T_{j-2}$ for $j\ge2$. The primitive sphere is $T_j-[p]T_{j-2}$ for $j\ge2$, by the nonbacktracking recurrence (the first return has $p+1$ choices). Multiplication by $[p]^{-h}$ gives the operator in (1) before division by $D_h$. The norm characters are constant on each fiber and their span is exactly the space of fiber functions. On this space the normalized operator is the identity, term by term. These are all one-dimensional automorphic representations on the Brandt space: they factor through reduced norm, and at this class-number-one principal level their finite character factors through the old norm reduction. Equivalently they are the adelic norm characters trivial on the principal old units; the norm of those local units is $1$ modulo the level, with surjectivity on principal units at the ramified old place obtained from the unramified quadratic maximal subfield. The global rational norm ideles give the resulting Dirichlet characters. The orthogonal complement consists of cuspidal systems by Jacquet–Langlands. At $p$ their two unnormalized Satake eigenvalues both have complex absolute value $\sqrt p$, by the weight-two Ramanujan bound (Eichler–Shimura and the Weil bound). This holds with their finite central characters and old-vector multiplicities. On each such system $T_j$ is the sum of the $j+1$ monomials of degree $j$ in the two roots; $[p]$ acts by a unitary scalar. The commuting normal Brandt operators thus give the asserted operator-norm bound before evaluation at a state. Bounding evaluation by $C_G$ times the probability $L^2$ norm proves (1).

In particular each individual old state on the norm-one fiber occurs on the physical sphere with frequency its fixed positive uniform proportion plus $O_G(h/p^h)$. This holds simultaneously at every $h\ge1$ for all sufficiently large inert $p$. Put
$$
                  A=\operatorname{avg}_{Ns=1}|\phi(s)|^2>0 .
$$
The positivity follows from the nonzero original vector and the norm-one detection in the toric calculation. In the $p$-adic application the nonzero values of $\phi$ form a finite set of fixed algebraic numbers. Outside its finitely many denominator and numerator primes they are all $p$-units. Consequently a fixed positive proportion, up to $O_G(h/p^h)$, of the true depth-$2h$ cylinder masses has *exact* valuation $-h$. In particular the order-$1/2$ growth on individual cylinders is attained at every such depth and prime. These are also the annular residues of the [physical Cauchy differential](../notes/2026-12-10-the-away-prime-hecke-equations-for-the-full-boundary-cauchy-kernel-and-its-fixed-cm-pole-divisors.md). It could not be the pullback of an invariant scalar differential for any cocompact finite-quotient tree action, since the edge residues of such a pullback would have only finitely many possibilities up to orientation. This conclusion concerns the whole differential, not the value of its one marked endpoint integral.

## Removing all imprimitive wild Fourier components

Fix a Teichmüller base $x_0\in\mathscr T_p$. The torsor modulo $p^{2h}$ is a product of $\mu_{p+1}$ with $\mathbf Z/p^{2h-1}$, via its tame coordinate relative to $x_0$ and $j(x)=-\log_p(x)/\log_p((1+p\delta)/(1-p\delta))$. For characters $\eta,\chi$ of these groups let $I_h(\eta,\chi)$ be the probability sum of $X_h$ multiplied by these characters; using the conjugate Fourier convention would replace both by their inverses. For every $h\ge1$,
$$
 \sum_{\substack{\eta,\chi\\ \operatorname{ord}\chi=p^{2h-1}}}
              |I_h(\eta,\chi)|^2
       =\operatorname{avg}|X_h|^2-\frac1{p^2}\operatorname{avg}|X_{h-1}|^2.
                                                                    \tag{2}
$$
Here the final average means the single root value at $h=1$. In fact the conditional expectation on classes modulo $p^{2h-1}$ is precisely $-X_{h-1}/p$ pulled back to those classes. Each fiber has $p$ children of the same odd vertex. The left single-step identity $A_p\phi=0$ says their sum plus the grandparent value vanishes, exactly as in the boundary construction. Parseval applied to the orthogonal complement of this conditional expectation proves (2). For $h\ge2$ it also shows directly that there are no contributions from wild characters of exact order $p^{2h-2}$, even if a nontrivial tame character is retained. At $h=1$ every imprimitive wild term vanishes.

For $h=1$ the left side of (2) is $A+O_\phi(p^{-1})$. For $h\ge2$ it is
$$
                  (1-p^{-2})A+O_\phi(hp^{-h}).                     \tag{3}
$$
This follows by using (1) at $h$ and $h-1$. Thus the whole primitive energy stays uniformly positive as $p$ and $h$ vary on the indicated range.

The tame characters can be confined to the quotient by the six rational rotations. Indeed for a global unit $u\in\mu_6$ the transformation $x\mapsto(u/\bar u)x$ preserves $X_h$: it corresponds to the integral quaternion $D_u$ fixing the old evaluation and section in the rotation formula, or directly to the identification of the corresponding even vertex and the right toric unit character, which is trivial on global roots of unity. These transformations give $\mu_3$. Negation of $x$ is the action of $D_\delta$ on the conic. Conjugating $M$ by $D_\delta$ gives a matrix of the same norm whose kernel has been negated. The fixed physical vector is invariant under this conjugation, as proved in the full local analysis of the prime $3$ in the toric calculation. This gives the remaining order-two invariance. Hence in (2) and (3) one can impose $\eta|_{\mu_6}=1$ with no change in their values.

For such an $\eta$ the local character at $p$ of $t\in\mathcal O_{K,p}^\times$ specified by $\eta$ on the Teichmüller part of $t/\bar t$ and by $\chi$ on its marked principal part extends to the finite-order anticyclotomic idele-class character trivial on the units outside $p$. This follows by class number one and triviality on the global six units; $\eta(-1)=1$ is also consistent with the uniformizer test at $3$. Combining it with the correct old character $\xi_{10}$ or $\xi_{10}^{-1}$ gives exactly the physical compact torus integral in (8) of the toric calculation before multiplication by its displayed factor. Haar probability on the old units cancels their actual toric character, and on the study units gives precisely the finite probability sum above.

It follows that for every sufficiently large inert $p$ and every $h\ge1$ there exists a tame character $\eta$, trivial on $\mu_6$, for which **every** wild character of exact order $p^{2h-1}$ gives a nonzero global torus integral at that same $\eta$. To pass from one wild character in (3) to all of them, note that the coefficients before the wild sum are in $K(\mu_{p+1})$, unramified at $p$. The $p$-power cyclotomic field is totally ramified there, so its full Galois group acts on the primitive wild characters fixing this coefficient field. The character $\eta$ may depend on $p$ and on $h$. The native projection in the original derivative problem is specifically $\eta=1$, and (2) leaves its share of this energy undetermined.


## 补证：The full native tame projection on each wild cylinder

完整补证原稿见 [来源笔记](../notes/2026-12-10-the-native-tame-projection-on-every-wild-cylinder-and-its-exact-limiting-gram-mass.md)。以下保留全部证明正文。

# The native tame projection on every wild cylinder and its exact limiting Gram mass

Let $\phi=\phi_+$ or $\phi_-$ be the fixed physical old vector in $\pi_{144}^B$ on the definite quaternion algebra $B$ of discriminant $3$. We use its full principal old level $180$, with right toric character at the old places specified in [the two oriented toric lines](../notes/2026-12-10-the-two-oriented-toric-old-lines-and-the-complete-mellin-transform-of-the-fixed-coefficient-144-vector.md). Its marked value is $\phi(1)=0$. On the old norm-one fiber $\mathcal X_1$ of $H\backslash G$, put
$$
               A=\operatorname{avg}_{s\in\mathcal X_1}|\phi(s)|^2>0 .
$$
Here and below $H$ is the group of twelve integral quaternion units, and $G=(\mathcal R/180)^\times$. The fiber average of $\phi$ itself is zero: the indicator of a norm fiber is a linear combination of norm characters, orthogonal to this cuspidal component. Average on $\mathcal X_1$ is uniform, since the finite principal-level model is $H\backslash G$ with its invariant measure.

Fix a sufficiently large good inert $p$. Set $e=2h-1$, $m=(p+1)/6$, $g=(1+p\delta)/(1-p\delta)$ for $\delta^2=-3$. For a Teichmüller norm-minus-one $x_0$, write $x=x_0\epsilon g^{-j}\bmod p^{2h}$ with $\epsilon\in\mu_{p+1}$ and $j\in\mathbf Z/p^e$. The actual value $X_h(\epsilon,j)$ is $\phi(p^{-h}M\bmod180)$ at the primitive quaternion of norm $p^{2h}$ whose kernel is $x$. Put
$$
       B_h(j)=\frac1{p+1}\sum_{\epsilon\in\mu_{p+1}}X_h(\epsilon,j).
$$
This average uses the trivial tame character throughout. By the actual six rotations proved in [the full-shell energy, last section](../notes/2026-12-10-the-exact-primitive-fourier-energy-and-the-old-state-frequencies-of-the-physical-coefficient-144-periods.md), it equals $m^{-1}\sum_{\epsilon\bmod\mu_6}X_h(\epsilon,j)$. Its relation to the original oriented graph is $b_h^{C,R_*}(j)=24(-1)^h(p+1)B_h(j)$ for the positive orientation, with $b_h^{R_*,C}$ for the negative one. The corresponding probability-normalized Fourier coefficient is
$$
                I_h(1,\chi)=p^{-e}\sum_j B_h(j)\chi(j).
$$

### Joint law retaining every physical old state

Fix $k\ge0$ and an index $j_*\bmod p^k$. As $h\to\infty$ with $p$ fixed and $j$ drawn uniformly from $j\equiv j_*\bmod p^k$, the old states of the $m$ selected lifts, one lift for each $\epsilon\bmod\mu_6$, converge jointly in distribution to $m$ independent uniform elements of $\mathcal X_1$. In particular the vector of their evaluations converges to $m$ independent copies of $\phi$ on that fiber. The assertion is about the selected representatives; the evaluations at the other five lifts of each are exactly equal to those of the representative. Individual old states of the six lifts need not be equal.

We use [Cornut–Vatsal, *CM points and quaternion algebras*, Documenta Math. 10 (2005), §§2.1–2.2, Definition 2.8 and Theorem 2.9](https://webusers.imj-prg.fr/~christophe.cornut/papers/documenta05.pdf). In their notation start with the actual definite rational $B$ ramified at $3,\infty$, split by $K$, and $P=p$ split in $B$. Choose the collection of reduction sets to be the singleton consisting of the empty set. The parity condition S2 is $0+1+1$ even, S1 and S3 are empty, and one can take $B_S=B$ with the identity local maps. Thus the finite-level reduction is projection from $K^\times\backslash B^\times(\mathbf A_f)$ to the actual definite Shimura set. Theorem 2.9 applies to arbitrary continuous functions at the full adelic level and hence to functions factoring through our principal compact open subgroup. Its fiber measure is the product of the invariant probabilities on the connected norm fibers (§2.2.1). No maximalization or Eichler-level assumption at $3$ is needed.

For each chosen $\epsilon$ take the reciprocity element of the idele supported at $p$ with unit component $a_\epsilon$ satisfying $a_\epsilon/\bar a_\epsilon=\epsilon$. Such a unit exists by unramified Hilbert 90; use the inverse reciprocity class if necessary to obtain the chosen geometric action. The classes used are pairwise distinct modulo the $P$-rational elements of Definition 2.8. Indeed a quotient component belongs to $K^\times\mathbf Q_p^\times$ only if its ratio to its conjugate lies in $K^\times$. Here that ratio is a root of unity, and the roots of unity of $K$ are exactly $\mu_6$. Conversely Hilbert 90 over $K/\mathbf Q$ realizes all these six rational ratios. Consequently the product-fiber conclusion of Theorem 2.9 applies simultaneously to the entire chosen set of $m$ classes.

Represent the base CM point at depth $2h$ by an adelic element trivial off $p$ whose local component carries the root to the vertex on the path to $x_0 g^{-j_*}$. One can take its determinant to be one: the primitive quaternion representative divided by $p^h$, inverted at $p$, is such a choice. These points belong to the same $p$-isogeny class and escape its compact subsets. For instance the local intersection with the CM algebra has order $\mathbf Z_p+p^{2h}\mathcal O_{K,p}$, since the torus stabilizer modulo scalars of a cyclic vertex at distance $2h$ consists of the units rational modulo $p^{2h}$. These local conductors are bounded on any compact subset at the fixed level.

For the averaging compact open subgroup of the abelian Galois group take the reciprocity image of finite idelic units, restricted at $2,3,5$ to units congruent to $1\bmod180\mathcal O_K$ and at $p$ to $1+p^{k+1}\mathcal O_{K,p}$. This is compact open: $K$ has class number one and these are finite-index restrictions on the product of local units. Off $p$ these components lie in the stabilizing level; at $p$ the ratios to conjugates range with Haar probability over $g^{p^k\mathbf Z_p}$ by the unramified logarithm. Thus the integration in Theorem 2.9 is exactly the uniform variation of the marked index in the stipulated congruence class. The finite projection of each connected-component coordinate stays equal to norm one: all changes at $p$ are units and may be removed from the norm class by the maximal level there, while the twists $a_\epsilon$ have no old components. This also keeps the old base state and its original cubic character. The probability on each finite norm fiber is the uniform one above. Applying Theorem 2.9 to the indicators of tuples of states proves the joint law.

### The native primitive Gram and a unit in every coarse cylinder

The preceding joint law gives, on each of the fixed coarse cylinders,
$$
 \lim_{h\to\infty}\operatorname{avg}_{j\equiv j_*\bmod p^k}|B_h(j)|^2
                    =\frac{A}{m}.
                                                                    \tag{1}
$$
There are $m$ diagonal contributions of size $A$ to the square of the unnormalized sum; owing to independence each distinct pair contributes $|\operatorname{avg}\phi|^2=0$. Take $k=0$ and project off the imprimitive characters. The local nonbacktracking identity for the two consecutive shells says that the expectation on residues $j\bmod p^{e-1}$ is $-B_{h-1}(j)/p$ for $h\ge2$, where the latter depends only on the index modulo $p^{e-2}$. This follows by summing the $p$ children of the odd vertex for each $\epsilon$ before taking the tame average. Parseval gives the exact difference of their two squared norms. Thus
$$
       \lim_{h\to\infty}\sum_{\operatorname{ord}\chi=p^{2h-1}}
                    |I_h(1,\chi)|^2
                =\frac{6(1-p^{-2})}{p+1} A .                         \tag{2}
$$
In particular for all sufficiently large $h$ at the fixed $p$, all primitive wild characters of that depth in the native sector give nonzero toric periods. Indeed one is nonzero by (2), and the fields of values of the untransformed rows are in $K$, disjoint from the totally ramified $p$-power cyclotomic fields. These are the periods with the given $\xi_{10}$ or its inverse and trivial additional tame character.

One also obtains an integral conclusion without estimating a complex norm by a $p$-adic one. Choose once an old state $s_*$ of norm one on which $\phi$ is nonzero. Outside a fixed finite set of primes $\phi(s_*)$ is a unit. In the joint law the event that one specified representative has state $s_*$ and *all the others* have state $1$ has limiting probability $|\mathcal X_1|^{-m}>0$. On that event $B_h(j)=\phi(s_*)/m$ exactly, since $\phi(1)=0$. Hence for every fixed coarse cylinder $j\equiv j_*\bmod p^k$, all sufficiently large $h$ have an index in it with raw oriented row
$$
                         b_h(j)=24(-1)^h\,6\,\phi(s_*).
                                                                    \tag{3}
$$
At the retained primes this is a unit. The pushforward of the $\phi$-boundary distribution onto the wild variable therefore has a depth-$e$ cylinder of exact valuation $-h$ inside every such coarse cylinder: its mass is $(-p)^{-h}(p+1)B_h(j)$. The root of unity orientation and the sixfold stabilizer have both been kept before the normalized quotient.

The convergence in (1)–(3) fixes $p$ first. No bound on the starting depth uniform in $p$ is supplied by this use of Theorem 2.9. The deep primitive mass and the unit cylinders do not determine the sum of the integer labels weighted by all the raw values, whose signed limit reads the original central derivative.


## 补证：Every native shift correlation and its split-prime spherical density

完整补证原稿见 [来源笔记](../notes/2026-12-10-the-complete-native-shift-correlations-and-their-split-prime-spherical-density.md)。以下保留全部证明正文。

# The complete native shift correlations and their split-prime spherical density

Let $p>5$ be a sufficiently large inert prime in $K=\mathbf Q(\delta)$, $\delta^2=-3$. Use the two individual old vectors $\phi=\phi_\pm$ in $\pi_{144}^B$, at the true principal level $180$ of the definite quaternion algebra of discriminant $3$. The right old toric character of $\phi_\pm$ is $\vartheta^{\pm1}$, with $\vartheta=\eta_{22500}/\eta_{225}$ on units. This is the actual order-three character in [the complete oriented Mellin transform, (2) and (7)](../notes/2026-12-10-the-two-oriented-toric-old-lines-and-the-complete-mellin-transform-of-the-fixed-coefficient-144-vector.md). Write $A$ for the mean squared norm of $\phi$ on the norm-one old fiber, $m=(p+1)/6$, $e=2h-1$. The native tame sum is
$$
 B_h(j)=\frac1{p+1}\sum_{\epsilon\in\mu_{p+1}}
       \phi(s_h(x_0\epsilon g^{-j})),\qquad
 g=\frac{1+p\delta}{1-p\delta},\quad j\in\mathbf Z/p^e .
$$
Here $s_h(x)$ is the original old state of the even vertex at distance $2h$ on the path to $x$; in the integral model it is represented by the primitive norm-$p^{2h}$ quaternion divided by $p^h$. We keep the same Teichmüller initial point $x_0$ of norm $-1$ and the original kernel $(x,1)$. The preceding [native Gram theorem](../notes/2026-12-10-the-native-tame-projection-on-every-wild-cylinder-and-its-exact-limiting-gram-mass.md) proves the product law for the $m$ representatives of $\mu_{p+1}/\mu_6$ and gives the limit $A/m$ at zero shift.

### Integral rational translates

Set
$$
 b=(1+p\delta)/2,\qquad d=N b=(1+3p^2)/4,\qquad e_\ell=v_\ell(d).
$$
The trace $b+\bar b=1$ gives coprime ideals $(b),(\bar b)$. The integer $d$ is odd, and $3,5,p$ do not divide it. At $5$, use that $3p^2+1$ is nonzero for either nonzero quadratic residue. Every prime dividing $d$ is split: an inert or ramified factor would divide both ideals. Thus all primes of this correspondence are away from the original old level and the study prime.

Use $D_b$ for the embedding of the torus element $b$ and write $D_b^{(p)}$ for its finite idelic components away from $p$, with identity at $p$. On the boundary $D_{b,p}^{-k}$ induces multiplication by $g^{-k}$. At a CM point $t_j u_h$, where $t_j$ is in the torus and $u_h$ is supported at $p$, the two points
$$
 D_{b,p}^{-k}t_j u_h,\qquad t_j u_h(D_b^{(p)})^k
$$
agree in the definite adelic quotient. Indeed multiply the first on the left by the principal element $D_b^k$; the away components commute with $u_h$. This is an exact transfer of the shift $j\mapsto j+k$, including its action on every old unit.

Define $\Phi_\ell(0)=1,\ \Phi_\ell(1)=a_\ell(f_{144})/(\ell+1)$ and
$$
       \ell\Phi_\ell(n+1)=a_\ell(f_{144})\Phi_\ell(n)-\Phi_\ell(n-1)
       \quad(n\ge1).
$$
For every fixed integer $k$, in every fixed coarse wild cylinder, one has
$$
 \lim_{h\to\infty}\operatorname{avg}_{j\equiv j_*\ (p^s)}
           B_h(j)\overline{B_h(j+k)}
   = C_p(k)
   =\frac{A}{m}\overline{\vartheta(b)^{\pm k}}\,
            \prod_{\ell\mid d}\Phi_\ell(|k|e_\ell).                    \tag{1}
$$

To verify the limiting measure, take the simultaneous reciprocity translates by the $m$ tame representatives as in the native Gram theorem. Use the original vector for the first entry and its right translate by $(D_b^{(p)})^k$ for the second. For fixed $k$ both are functions at a finite compact level, so one can apply [Cornut–Vatsal, *CM points and quaternion algebras*, Definition 2.8 and Theorem 2.9](https://webusers.imj-prg.fr/~christophe.cornut/papers/documenta05.pdf) to the same $p$-isogeny class. The intersection of the two levels at $\ell\mid d$ is, in split torus coordinates, conjugate to the intersection of stabilizers of two vertices at distance $|k|e_\ell$. It contains the whole diagonal unit torus and its determinant contains every $\ell$-adic unit. At the old primes $D_b$ normalizes the principal level. Thus neither the norm-component group nor the averaging orbit changes. In particular the toric units used in the Galois averaging away from $p$ stabilize the refined-level tests. The off-diagonal tame pairs still have limit zero: on each norm fiber the means of both cuspidal vectors are zero.

For each diagonal pair, the fiber average is twice the global inner product (using invariant probability and conjugating the second argument). Indeed the fiber indicator is the average over the 48 characters of the old norm group and the fiber probability multiplies the global integral by 48. Only the two self-twists $1,\chi_K$ contribute, because both vectors belong to $\pi_{144}^B$. The multiplier $\chi_K\circ N$ fixes $\phi$ and its translate, since the translating idele has norm from $K$. The same argument at $k=0$ gives $A=2\|\phi\|^2$. At the three old primes the translation has the exact toric scalar $\vartheta(b)^{\pm k}$. Elsewhere, at every $\ell\mid d$, the original compact-fixed line is spherical and has dimension one. Its normalized matrix coefficient at distance $n$ is $\Phi_\ell(n)$: average the adjacency equation at the root, then at distance $n$ where there are $\ell$ outward edges and one inward edge. All remaining local factors are one. This factorization requires no tensor factorization among the three old primes. Division by $m^2$ and summation of the $m$ diagonal terms prove (1).

### Frequency distribution and partial sums

Write $I_h(1,\chi)=p^{-e}\sum_jB_h(j)\chi(j)$. Put mass $|I_h(1,\chi)|^2$ at $\chi(1)$ on the complex unit circle. For the test $z^k$, expanding the squared transform and summing the characters enforces $j'=j+k$. Hence the moment is the unconditioned finite correlation in (1). The limiting measure divided by $C_p(0)$ has the density
$$
 w_p(\theta)=\sum_{k\in\mathbf Z}\frac{C_p(k)}{C_p(0)}e^{-ik\theta}
 \quad\text{relative to }d\theta/(2\pi).                              \tag{2}
$$
The characters of order at most $p^{e-1}$ have energy measure equal to $p^{-2}$ times the measure two levels lower, at the same points of the unit circle. This is the exact conditional mean $-B_{h-1}/p$, lifted without changing the frequency. Thus the measure restricted to characters of order precisely $p^e$ has the same limiting density when normalized by $(1-p^{-2})C_p(0)$.

There is a bound uniform in the frequency for this limiting density. At a split prime the roots $\alpha_\ell,\beta_\ell$ of $x^2-a_\ell x+\ell$ have absolute value $\sqrt{\ell}$ by the CM ideal formula. The complete spherical sum at distance $n\ge1$ is
$h_n(\alpha_\ell,\beta_\ell)-h_{n-2}(\alpha_\ell,\beta_\ell)$ with $h_{-1}=0$ and $h_n=\sum_{i=0}^n\alpha_\ell^i\beta_\ell^{n-i}$. This follows from the adjacency recurrence, with the subtraction of $\ell+1$ backtracks at $n=2$. Dividing by $(\ell+1)\ell^{n-1}$ gives
$|\Phi_\ell(n)|\le(n+1)\ell^{-n/2}$. Hence, writing $\tau(d)$ for the divisor function,
$$
 \frac{|C_p(k)|}{C_p(0)}\le d^{-|k|/2}\prod_{\ell\mid d}(|k|e_\ell+1)
        \le \left(\frac{\tau(d)}{\sqrt d}\right)^{|k|}
        \quad (k\ne0).                                                \tag{3}
$$
For all large $p$, $u_p=\tau(d)/\sqrt d<1$ and
$$
        \sup_\theta|w_p(\theta)-1|\le \frac{2u_p}{1-u_p}
                                \ll_\varepsilon p^{-1+\varepsilon}.
$$
Here we used the elementary divisor bound. Absolute convergence proves (2) from convergence against all trigonometric polynomials. In fact the density is rational in $e^{i\theta}$. The two distinct roots at each split prime give a linear combination of $(\alpha_\ell/\ell)^n,(\beta_\ell/\ell)^n$, including $n=0$. Multiplication over the finitely many primes in $d$ and geometric summation for $k\ge0$, together with conjugation for negative $k$, gives the assertion.

As an application using only the physical native coefficients, for every fixed $L\ge1$,
$$
 \lim_{h\to\infty}\operatorname{avg}_{j\equiv j_*\ (p^s)}
       \left|\sum_{a=0}^{L-1} B_h(j+a)\right|^2
  =\sum_{|k|<L}(L-|k|)C_p(k)
  =L C_p(0)w_p(0)+O\left(C_p(0)\frac{u_p}{(1-u_p)^2}\right).         \tag{4}
$$
The mean tends to zero. Translation of the fixed cylinder in the cross terms preserves (1). For the error, sum $\min(|k|,L)|C_p(k)|$ using (3). Thus the variance of consecutive partial sums has a positive linear leading coefficient for each sufficiently large $p$, even when sampled in a prescribed coarse wild cylinder.

The convergence fixes $p$, and in (4) also fixes $L$, before taking the depth limit. These estimates concern a complex spectral density of finite order characters. The ordinary integer labels entering the central signed derivative involve the entire growing interval of length $p^{2h-1}$; (4) supplies neither a uniform convergence rate at that interval nor a valuation of its first moment.

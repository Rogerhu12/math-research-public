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

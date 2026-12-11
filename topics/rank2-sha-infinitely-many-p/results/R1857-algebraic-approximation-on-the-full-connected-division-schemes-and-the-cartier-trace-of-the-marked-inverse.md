# R1857 — Algebraic contact and every Cartier component of the original normalized division inverse

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-algebraic-approximation-on-the-full-connected-division-schemes-and-the-cartier-trace-of-the-marked-inverse.md)。以下保留全部证明正文。

# Algebraic contact and every Cartier component of the original normalized division inverse

Keep the [fixed rational function](../notes/2026-12-11-one-fixed-rational-function-and-four-fixed-differences-on-the-entire-division-algebra.md) $G=B(w)$ on $E:y^2=x^3+225$, $w=x^{-3}$, $\omega_E=dx/(2y)$. Its degree downstairs is $g=648$. Upstairs its simple poles at $-T_b$ carry the original residues $\bar\epsilon(b)/90$, for $b\in U=(\mathcal O_K/90)^\times$. We use the [old residue functional](../notes/2026-12-11-a-joint-residue-obstruction-for-all-four-maps-and-linear-degree-on-every-division-orbit.md) and the [single trace-normalized third inverse](../notes/2026-12-11-one-trace-normalized-third-inverse-in-the-full-integral-tower-of-every-sifted-conductor.md).

Choose a sufficiently large sifted split prime $q=N\lambda$ and its connected place $\mathfrak q$. Take the single integral generator $a$ selected for the tower, $A=Na>1$, with $a$ a unit at $\mathfrak q$. Let $L=L_a$ act on the rotation quotient, $\Delta F=F\circ L-F$. Assume the normalized third inverse is integral at the connected place, as holds under the usual-primary infinitude hypothesis there. Write $H\in\mathbf F_q[[w]]$ for its reduction and $H_n$ for its restriction to the full connected kernel. Its coefficients descend by the characteristic-zero kernel interpolation in the tower theorem. Put $J=\Delta^2H$, so $\Delta J=B$. The actual ring of the $n$-th special kernel modulo rotations is $\mathbf F_q[w]/w^{M_n}$, $M_n=1+(q^n-1)/6$.

Every one of the $q^n$ infinitesimal character components of $H$ on the elliptic curve is transcendental over $\overline{\mathbf F}_q(E)$ for every $n\ge1$. The same holds for $J$. In particular each character class modulo $q^n$ in the ordinary formal multiplicative coordinate contains a finer cylinder on which the mass associated to $H$ is a unit. In addition there is a quantitative restriction on the same nonreduced division schemes. For a nonzero polynomial $P(w,Y)$ of degrees at most $(k,d)$, $d\ge1$, set
$$
 \mathcal B(k,d)=k(1+(1+A)d)+g d^2,\qquad
 k'=kd^2(1+A+A^2),\quad d'=d^3.
$$
Then
$$
 \operatorname{ord}_wP(w,J)\le\mathcal B(k,d),\qquad
 \operatorname{ord}_wP(w,H)\le\mathcal B(k',d').                  \tag{1}
$$
A polynomial equation for $H_n$ in its full connected coordinate ring therefore satisfies $\mathcal B(k',d')\ge M_n$. At fixed $q,a,d$, its degree in $w$ must grow at least proportionally to $q^n$. Degrees in $Y$ divisible by $q$ are included.

## Old poles and separable algebraic covers

Set $k_0=\overline{\mathbf F}_q$. On finitely supported functions on $E(k_0)$, use the injective operator $S v(P)=a^{-1}v([a]P)$, the action on the residues of a function times $\omega_E$. Here and below $a$ in a scalar denotes its reduction at $\mathfrak q$. For the residue vector $r_G(P)=\operatorname{Res}_P(G\omega_E)$ one has
$$
                   r_G\notin(S-1)V,                               \tag{2}
$$
where $V$ is the whole space of finitely supported functions. To include the alternative generator $a_0+\lambda$ in this assertion, we detail the construction of weights $W$ with $\sum_{[a]Y=X}W(Y)=aW(X)$ and $W(T_b)=\epsilon(b)$. If $a$ has a prime factor outside $90$, prescribe $W$ on $E[90]$ by these requirements on the primitive marks, and set it to zero at the other points of that core. Every fibre above the core has a point outside it: the separable kernel contains torsion at a prime outside the core. Above each core point choose one new preimage and assign it the difference between the required sum and the sum already assigned. Set the other new weights to zero. Repeat on the new points at each step. Different fibres are disjoint and the core is forward invariant. Extension by zero outside $\bigcup_j[a]^{-j}E[90]$ completes the construction. When $q\nmid A$ it uses only prime-to-$q$ torsion.

If the prime factors are all old, factor $a$ into generators $\beta_\ell$ of the old prime ideals and a unit. At each old place with $r_\ell=v_\ell(90)>0$ and primitive character $\chi_\ell$, take weights zero below level $r_\ell$, and $W_\ell(u/\beta_\ell^j)=h_j\chi_\ell(u)$ from level $r_\ell$ onwards in the original marking. Use $h_{r_\ell}=1$ and
$$
 N\ell\,h_{j+1}=\beta_\ell\Big(\prod_{\ell'\ne\ell}\chi_{\ell'}(\beta_\ell)\Big)h_j .
$$
At the bottom nonzero level the fibre sum is zero by primitivity on the last unit kernel, including the nonzero first-level fibre over zero when $r_\ell=1$. On the other components $\beta_\ell$ acts by a unit. Multiplication of the local weights gives the required transfer for every generator, and for units by $\epsilon(u)=u^{-1}$. Thus the weight sum of $r_G$ equals $-|U|/90\ne0$ while it vanishes on $(S-1)V$. If $q\nmid A$, (2) also holds in the subspace supported on prime-to-$q$ torsion. Finally every nonzero polynomial in $S$ is injective on $V$: a nonzero vector satisfying a recurrence would have its iterates in a finite-dimensional span with fixed finite support, while its support size is multiplied by $A^j$ under $S^j$.

We record the descent argument for a first difference. Let $\gamma$ be a positive power of $a$ and $V_0\in k_0((t))$, $t=-x/y$, an algebraic formal solution of $V_0\circ[\gamma]-V_0=R$ with $R\in k_0(E)$. Normalize $E$ in $K_1=k_0(E,V_0)$. The resulting finite map $\pi:X\to E$ is separable because $t$ has valuation one in the formal branch and cannot be a $q$-th power in $K_1$. The difference equation gives $f:X\to X$ over $[\gamma]$, of degree $N\gamma>1$, separable since $\pi$ and $[\gamma]$ are. Riemann–Hurwitz for $\pi$ and $f$ gives genus one. The specified formal place above zero is fixed by $f$ since substitution preserves its valuation. With that origin both maps are isogenies and $\pi$ is étale. The identity $k_0(E) f^*K_1=K_1$ follows directly from the equation. Hence $\ker\pi\cap\ker f=0$ since such translations would fix every function, and $f$ permutes $\ker\pi$. Averaging the potential over the prime-to-$q$ part and passing to the quotient leaves the equation intact. The remaining $\pi$ has étale $q$-power kernel and still has trivial kernel intersection with the descended $f$. If $\deg\pi>1$, then $q\nmid A$: otherwise both étale kernels would contain the unique geometric order-$q$ subgroup of this ordinary elliptic curve.

In the latter case $\pi$ identifies all prime-to-$q$ torsion bijectively, and $f$ has prime-to-$q$ degree. Consequently a relation between finitely supported leading pole coefficients on $X$ descends to one on the prime-to-$q$ torsion of $E$ simply by restriction to these unique lifts. Use $\omega_X=\pi^*\omega_E$ to normalize every coefficient. No division by a $q$-power occurs. If $\deg\pi=1$ one uses all geometric points directly.

## The leading pole in each infinitesimal character

Let $Q=q^n$, $C_n=\ker F_E^n$ for the $q$-power Frobenius. Over $k_0$ it is $\mu_Q$. Choose $D_n$ of exact order $Q$ on the ordinary curve and a function $s$ with divisor $Q([D_n]-[O])$. Its divisor is pulled back under Frobenius; the kernel of this isogeny acts on its trivializing function via a character. Indeed translation by $C_n$ preserves the pulled-back Cartier divisor, and the quotient of the two trivializations is an invertible function on $E\times C_n$, hence pulled back from $C_n$. This character has order $Q$. Otherwise it is trivial on $C_1$, which would put $s$ in $k_0(E)^q$ and make $q^{n-1}([D_n]-[O])$ principal. Consequently $ds/s=c\omega_E$ for a constant $c\ne0$, since all orders of $s$ are divisible by $q$. With this choice of generator, projection $\mathrm{pr}_j$ means projection to the $s^j$ coordinate in
$$
 k_0((t))=\bigoplus_{0\le j<Q}s^j k_0((t))^{Q}.
$$
The same decomposition holds over $k_0(E)$ and over every finite subextension of the algebraic elements of $k_0((t))$: $ds\ne0$ gives a separating variable in each. All projectors therefore preserve rationality and algebraicity. Their independence of the chosen trivialization is the character decomposition of this diagonalizable group scheme; it uses no division by $Q$.

For a rational function $R$ with at most simple poles, $\mathrm{pr}_j R$ has poles only there and of order at most $Q$. At each such point $P$ its leading coefficient in order $Q$, measured in a parameter with differential $\omega_E(P)$, is
$$
             c^{1-Q}\operatorname{Res}_P(R\omega_E)                \tag{3}
$$
for **every** $j$. To see this, multiply $s$ by a local rational $Q$-th power to make it a unit there; its order was divisible by $Q$. Divide it by its value at $P$ and subtract one to get a parameter $u$ with $du(P)=c\omega_E(P)$. The polar part of $R$ is $c\operatorname{Res}_P(R\omega_E)/u$. In characteristic $q$,
$$
                    \frac1u=\sum_{j=0}^{Q-1}\frac{(1+u)^j}{u^Q}.
$$
These terms are the individual components, and projectors preserve local regularity. The latter also follows from the basis $(1+u)^j$ over $k_0[[u^Q]]$, triangular with unit diagonal against $1,u,\ldots,u^{Q-1}$. Changing back to the normalized parameter proves (3). Thus no new poles are introduced even at the support of the auxiliary divisor of $s$.

Apply this to the genuine equation. For $r=3$ take $Z=H$; for $r=1$ take $Z=J$. Write $\sigma=[a]^*$ and $m=Q(q-1)$. Then
$$
   (\sigma^m-1)Z=R,\quad R=D_m(\sigma)G,\quad
   D_m(X)=(X^m-1)/(X-1)^r\in\mathbf F_q[X].
$$
Here $q>3$, and every pullback defining $R$ has at most simple poles because $[a]$ is separable. Its residue vector is $D_m(S)r_G$, nonzero by injectivity. On $C_n$ the action of $a$ lies in $(\mathbf Z/Q)^\times$, and $a^m$ acts identically. Thus
$$
  (\sigma^m-1)\mathrm{pr}_j Z=\mathrm{pr}_j R.
$$
Suppose this potential were algebraic. Use the preceding descent for $\gamma=a^m$. The rational potential on the resulting cover has poles of order at most $Q$: if its maximum order were greater, the support of poles of that order would equal its own inverse image by a separable map of degree greater than one, impossible for a finite nonempty set. Take its coefficients in order $Q$, inserting zeros elsewhere. The corresponding scalar under $f$ is $\gamma^{-Q}=\gamma^{-1}$ since $\gamma$ has nonzero value in $\mathbf F_q$. Formula (3) and descent give a finitely supported vector $v$ satisfying
$$
                (S^m-1)v=D_m(S)r_G .
$$
The factor $c^{1-Q}$ is absorbed into $v$. If the remaining cover has $q$-power degree greater than one, the support of the right side is prime to $q$ because $q\nmid A$, so the restricted equality extends by zero to all points. Injectivity of $D_m(S)$ now gives $r_G=(S-1)^r v$, contradicting (2). This proves transcendence for every component of both primitives. Their distinct components are linearly independent modulo algebraic series over $k_0(E)^Q$: projecting a putative algebraic combination isolates each term, and a nonzero rational coefficient cannot turn a transcendental series into an algebraic one.

In fact each individual label sees three linearly independent classes $\mathrm{pr}_jH,\mathrm{pr}_j\Delta H,\mathrm{pr}_j\Delta^2 H$ modulo algebraic series over $k_0$. For any nonzero linear combination take its polynomial $P(X)$ in $X-1$, of degree at most two. Factor $P=(X-1)^v C$ with $C(1)\ne0$. The resulting $Z=P(\sigma)H$ satisfies $\Delta^{3-v}Z=C(\sigma)G$. This new rational input has at most simple poles and its residue vector $C(S)r_G$ pairs nontrivially with the very same weights by (2), with scalar $C(1)$. The argument with $D_m$ therefore applies to this input, at this same label. The conclusion is uniform over the coefficients of the proposed dependence.

In an ordinary formal multiplicative coordinate, these are the character components under $1+T\mapsto\zeta(1+T)$ with $\zeta\in\mu_Q$ scheme-theoretically. The integral Amice transform decomposes the same way on the residue classes in $\mathbf Z_q/Q\mathbf Z_q$, over the completed unramified field if needed for the coordinate. Nonzero reduction of a component implies that some finer cylinder mass of this measure is a unit: otherwise all its reductions on finite cyclic quotients would be zero. This applies to the normalized inverse $H$ with this integral coordinate. It specifies neither a uniform bound for the first such depth as $n$ varies nor a statement for an independently chosen quotient of two measures.

## Contact on the connected kernels

Both $J$ and $H$ are transcendental, since all their component projections preserve algebraicity. For irreducible $P(w,Y)$ of positive $Y$-degree, let $P^\circ$ be monic over $k_0(w)$. Then $P^\circ(w,Y)$ and $P^\circ(L(w),Y+B(w))$ are relatively prime. Otherwise by their equal degrees and leading terms they coincide. Evaluation at $J$ would make $P^\circ(w,J)$ invariant under $L$. The only invariant Laurent series are constants: after inversion or subtraction of its constant term, any nonconstant series generates a complete Laurent subfield of finite index. Its group of automorphisms inside $k_0((w))$ is finite. Substitution by $L$ is an automorphism since the linear coefficient is a unit, and has infinite order since its rational iterates have degrees $A^i$. Thus $P^\circ(w,J)$ would be constant, contradicting transcendence.

Take the resultant of $P$ with $P(L(w),Y+B(w))$ after clearing denominators, all units at $w=0$. The second polynomial has $w$-degree at most $Ak+gd$, so the nonzero resultant has degree at most $(1+A)dk+gd^2$. Since it belongs to the ideal of the two polynomials, and both values at $J$ have order at least $\operatorname{ord}_wP(w,J)$, this bounds the order. Summing over factors with their multiplicities, including any factor in $k_0[w]$, gives the first part of (1).

For the second, write $P_i(X)$ for the polynomial $P(L^i(w),X)$ cleared by the denominator, $0\le i\le2$. Use
$$
 Q_0(w,Y)=\operatorname{Res}_{X_0}\!\left(P_0(X_0),
       \operatorname{Res}_{X_1}(P_1(X_1),P_2(Y+2X_1-X_0))\right).
$$
It is nonzero: over $k_0(w)$ its roots form the finite multiset of sums $\alpha_2-2\alpha_1+\alpha_0$ from the three inputs. The multidegrees of the two resultants give degrees at most $(k',d')$. Since $J=H\circ L^2-2H\circ L+H$, the elimination identities put $Q_0(w,J)$ in the ideal generated in the formal ring by all three $P_i(H\circ L^i)$, each of order at least $\operatorname{ord}_wP(w,H)$. The first bound applied to $Q_0$ proves the second.

## The normalized Tate trace

Before reduction the actual tower distribution gives $\operatorname{Tr}_{[\lambda]} H_{\rm int}=\lambda H_{\rm int}$ on the connected disk. Indeed both sides agree on every full kernel and the kernel equations lie in arbitrarily high powers of the maximal ideal. The differential scalar in the trace on differentials is $\lambda$, hence $[\lambda]_*(H_{\rm int}\omega_E)=H_{\rm int}\omega_E$. The arithmetic CM generator reduces to the $q$-power Frobenius of this marked special fibre. Finite flat duality reduces the differential trace to the relative Cartier trace. In a parameter $t$ over $\mathbf F_q$ the trace from $t$ to $t^q$ kills $t^jdt$ unless $q\mid j+1$, when it returns $t^{(j+1)/q-1}dt$ in the target variable, also read by pairing with Laurent monomials under residue. Thus, writing $H\omega_E=\sum u_jt^jdt$, 
$$
                    u_{q(j+1)-1}=u_j\quad(j\ge0).
$$
The same identity holds for $J\omega_E$ by commutation of the two isogenies and their scalar factors over $\mathbf F_q$. Consequently both forms are logarithmic differentials of formal units. In the product $\prod_{q\nmid i}(1-c_i t^i)$ the logarithmic derivative coefficient in degree $i-1$ recursively determines $c_i$ for $q\nmid i$, and the Cartier identity supplies the remaining coefficients. The unit is unique modulo $q$-th powers, and is transcendental by the separating-variable criterion for derivatives of algebraic series. In particular these differential coefficient sequences have infinite $q$-kernel by [Christol, Kamae, Mendès France and Rauzy, Théorème 1](https://www.numdam.org/articles/10.24033/bsmf.1926/).

The contact and component results specify what integral third inverses on these genuine division schemes must satisfy. A proof that integrality fails for unboundedly many conductors would still require an incompatible upper bound or a further arithmetic condition on the marked inverse.

## Uniform unit detection across the true cylinders

This argument also bounds the delay to detection on most cylinders, with explicit dependence on the CM degree. Write $u=|U|=3888$. Fix $L_0\ge3$, and choose a positive integer $e$ with
$$
                 q^e>u\sum_{i=0}^{L_0-3} A^i.                    \tag{5}
$$
At **every** level $n$ at most $3/(L_0+1)$ of the $q^n$ residue classes fail to contain a unit mass at level $n+e$ for the measure of $H$. The same bound holds separately in every orbit of the multiplication action of $a$ on those classes. If one wants it within any specified prefix modulo $q^k$, it suffices to replace the upper summation endpoint in (5) by $L_0 h-3$, where $h$ is an order of $a$ modulo $q^k$. For the generator choices in the cited tower construction $a=a_0$ or $a_0+\lambda$ with bounded $a_0$, one has $A\ll q$. Thus the global relative depth in (5) is $O(L_0)$ uniformly in $q$ and $n$. When the bounded choice itself generates the tower, one can take $e=1$ and obtain an exceptional fraction $O(1/\log q)$ at every level as $q$ grows.

To prove this, call a class slow if all masses above it at level $n+e$ reduce to zero. In an integral ordinary multiplicative coordinate its projected formal transform vanishes modulo $T^{q^{n+e}}$, since the finite cyclic group ring there is determined by $(1+T)^{q^{n+e}}-1=T^{q^{n+e}}$ in characteristic $q$. Conversely these coefficients in the group basis are the individual masses. Orders of series are preserved under a change of smooth integral parameter with invertible leading coefficient.

For a fixed label $j$, suppose four distinct indices $i$ in $0,\ldots,L_0$ give slow classes $a^{-i}j$. The corresponding four monomials have a nontrivial linear dependence in $\mathbf F_q[X]/(X-1)^3$. Their linear combination $P(X)$ is nonzero before passing to the quotient, so $D(X)=P(X)/(X-1)^3$ is nonzero of degree at most $L_0-3$. By the original difference identity $P(\sigma)H=D(\sigma)G$. The latter rational function has simple poles, its residue vector $D(S)r_G$ is nonzero, and it has at most $u\sum_{i\le L_0-3}A^i$ poles, with the sum starting at zero. By (3) its $j$-component is a nonzero rational function of pole degree at most $q^n$ times that bound. By covariance of characters under $[a]$, the $j$-component of each selected $\sigma^i H$ vanishes to order at least $q^{n+e}$. This contradicts the pole bound and (5). Thus each translated window of length $L_0+1$ visits slow classes at most three times, counting indices even when the orbit is shorter than the window. Averaging the windows over any full orbit proves the assertion. To stay in a fixed prefix use the monomials $X^{ih}$ instead; the same dependence and pole count apply. Taking $L_0$ a sufficiently small fixed multiple of $\log q$ gives the bounded-$A$ assertion.

Here the arithmetic input is precisely the single integral normalized third inverse on the marked division tower. The bounds concern unit masses somewhere above a given class, not the sum of those masses in the original class. They do not identify this inverse with the quotient of two independent measures.

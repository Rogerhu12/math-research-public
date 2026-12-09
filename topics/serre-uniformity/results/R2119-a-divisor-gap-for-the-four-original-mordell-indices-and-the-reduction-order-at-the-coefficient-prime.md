# A divisor gap for the four original Mordell indices and the reduction order at the coefficient prime

Fix $d=19,43,67,163$, $k=\mathbf Q(\sqrt{-d})$, its rational CM reference $A=A_d$, and the original sequence on

$$
 M:y^2=x^3+27d^3,\qquad G=G_d,\qquad B_r^2=\operatorname{den}x([r]G).

$$
Use the sign of the integral generator for which the marked CM point is $G$. Fix a positive constant $D$. Suppose that the primes $r,p$ satisfy

$$
 B_r=Z^p>1,\qquad r\le Dp.

$$
All statements below are for sufficiently large $r,p$, uniformly for these four $d$. Small fixed indices only allow bounded exponents. Write $\epsilon r\equiv1\bmod6$, $\epsilon=\pm1$, and $n=|\epsilon r-1|/6$. Let $t$ be the order of $G$ on $M(\mathbf F_p)$ and $h=t/\gcd(t,2)$.

1. There is a fixed finite set of integers $\mathcal I=\mathcal I_{d,D}$ such that **every** positive divisor $u$ of $n$ satisfies

$$
                         u\equiv b_u\bmod h,\qquad b_u\in\mathcal I.
\tag{1}

$$
There are effective constants $B,c>0$ such that $n$ has no divisor in $B<u<c\sqrt{\log p}$. In particular, for each fixed $u>B$, all sufficiently large genuine pairs in this range have $u\nmid n$. The same conclusion holds for smooth $n$ with $n>B$ and $P^+(n)<c\sqrt{\log p}/(B+1)$.
2. If $r=p$ and $p\equiv5\bmod6$, then $n=(p+1)/6$, $h\mid n$, and **$h$ is a prime** for all sufficiently large $p$. Thus the reduction order $t$ is either a prime $\ell$ or twice a prime $\ell$, with $\ell\to\infty$. Every divisor of $(p+1)/6$ has one of the fixed residues (1) modulo that same $\ell$. This eliminates a same-index candidate as soon as $t/\gcd(t,2)$ is composite. The assertion gives no exclusion when this quotient is prime and the remaining tests are met.
3. At every divisor $u\mid n$ the proof gives a test on **all prime divisors** of two explicit elements of $k$, displayed in (6). Outside one fixed finite set, each such prime splits in $k$ and the ordinary Frobenius of $A$ must be scalar modulo the actual $p$. This compares the same marked family at every divisor. No lower bound for the size of a single contact, upper bound on the number of contacts, or prescribed reduction order at another prime is assumed.

The bounded shifts are obtained from finitely many points on the original fixed curve. They are independent of $u,n,r,p$. The constants can be found from the fixed curves and the fixed upper ratio $D$. The proof uses [R1336](R1336-original-marked-level-six-and-prime-index-perfect-power-equivalence.md), [R1337](R1337-original-CM-generators-of-four-Mordell-sequences.md), and the [directional jet theorem](R2119-directional-jets-and-many-primes-in-the-original-quadratic-contact-factor.md).

## 1. One global graph with a bounded cost per place

We record a version of the directional estimate for the fixed $A$. Write $E/\mathbf Q$ for the non-CM curve reconstructed from this same input, $H=h(j(E))$, and $j_0=j(A)$. There is a true $G_{\mathbf Q}$-linear isomorphism $f:E[p]\longrightarrow A[p]$, $p$ is inert in $k$, and $H=6r^2\widehat h(G)+O_d(1)$. The jet argument below also applies to any non-CM $E$ admitting such an $f$. We detail the change to its complex estimate since the dependence on the jet order matters.

Use the product, sections, integral exterior flag, and length-$j$ Taylor restriction on the vertical $A$-direction at the $p^2$ points of one graph as in §§1–4 of the directional theorem. The section rank is $l^2$. Take $j=\lfloor\delta p^2\rfloor$ and $l=2\lfloor p\sqrt j/8\rfloor$ for one small fixed $0<\delta<1/4096$. These satisfy the proved characteristic-zero injectivity estimate and $l\ge8j$. In the complex Gaussian frame of that theorem use its original radius $r_E$ in the varying curve. For row $0\le i<j$ use

$$
                    r_i=c_A\sqrt{(i+1)/l}

$$
in the fixed curve. All discs embed, and their Gaussian metric weight is bounded below by $\exp[-C_A(i+1)]$. Integrating the Taylor series with normalized Haar measure over the product of these discs gives the row bound

$$
 C_A e^{C_A(i+1)}
 \frac{\sqrt{i+1}\sqrt{y_Ey_A}}{r_E r_i^{\,i+1}}\,(C_Ay_A)^{i/2},

$$
where $y=\Im\tau$ in the fundamental domain. The last factor is the Hodge norm on the graded line. We use a separate disc only to estimate a row in the same Gaussian frame. The varying $y_E$ costs $O(\log(2+H)+\log(2l))$ after summing the local archimedean weights (the curve is rational here). Since $x\log(el/x)$ is increasing for $x<l$, the determinant estimate per source rank becomes

$$
 C_A\{1+H+j\log(el/j)+\log(2l)\}.
\tag{2}

$$
Indeed the source slope, the target Hodge-line degrees at most $j h_F^+(A)$, the integral flag and the Hadamard bound are the same as in the directional proof. For $H\le C_Dp^2$ this is $O_{d,D}(p^2)$; no factor $\log p$ multiplies $j$.

Suppose that for one rational split prime $q$ a $G_{\mathbf Q_q}$-equivariant local graph $\psi:E[p]\to A[p]$ matches the good schemes modulo $q^s$, $s>0$. Here $q\ne p$. If the ordinary Frobenius $\pi_q$ of $A$ is nonscalar on $A[p]$, its centralizer is the multiplicative group of $\mathcal O_k/p$. Indeed $A$ is good ordinary at every split prime, has the full maximal order, and its $p$-Tate module has rank one over the unramified quadratic ring. A nonscalar in the residue field of degree two generates it as an algebra. The element $\psi f^{-1}$ centralizes $\pi_q$, hence belongs to this Cartan, so its graph is fixed by all of $G_k$. Over a global Galois field of definition the conjugate graphs therefore number at most two, with the same local thickness at conjugate places. The local Smith lower bound (13) of the directional theorem is at least $c l s\log q$ per source rank after paying these at most two graphs. Comparing with (2) gives

$$
                            s\log q\le C_{d,D}.
\tag{3}

$$
It is essential here that $\psi$ commute with local Frobenius on the actual two curves. An arbitrary quadratic twist matching the two $j$-invariants could give only commutation with its square. The next section supplies the actual family at the places used below.

## 2. Six markings of the reference and the two rational tests

Let $C=X_A(6):S^2=T^3-d^3$, with origin $(A,\mathrm{id})$, and let $\phi:C\to M$ and $\eta:M\to C$ be the isogenies of degrees 12 and 3 in R1336 §1. Their composites are $[6]$. The actual marked point giving $E$ is

$$
 Q=\eta\big([(\epsilon r-1)/6]G\big),\quad
 J(Q)=\big(-4x(G+\phi(Q))/d\big)^3.
\tag{4}

$$
Its fibre has the actual symplectic six-mark. The kernel of $\phi$ is the deck translation group $C_3\times V_4$ in $S_3\times A_4$. All of $C[2]$ belongs to the kernel. Its subgroup of order three is the unique rationally stable three-line on $C$, since the three-division polynomial has factors $T$ and $T^3-4d^3$. Put

$$
 B=(0,d\sqrt{-d}),\quad B^-=-B,\qquad T_0=(d,0),\quad T_M=(-3d,0).

$$
The six points in $\langle B,T_0\rangle$ are $k$-rational, all over $j_0$. Their **actual universal elliptic fibres over $k$** are $k$-isomorphic to $A$. Here is the descent check. The deck transformations at $\pm B$ have order three in the $S_3$ factor and trivial $A_4$ factor because this subgroup belongs to the commutator $C_3\times V_4$. Their mod-two matrices commute with $G_k$, which acts in the cyclic CM Cartan at two. Their mod-three matrices can be taken to be the identity. Translation by $T_0$ acts trivially at two and by a projective involution at three. Its projective matrix is $G_{\mathbf Q}$-invariant: the origin and $T_0$ are rational, so the unique deck translation taking one to the other is rational. The image of $G_k$ at three contains a generator $g$ of $\mathbf F_9^\times$: the good supersingular CM curve at the inert 3 has niveau-two characters and full cyclic inertia of order eight, as in R1336 §4. Any $\mathrm{SL}_2(\mathbf F_3)$ lift $b$ of the involution satisfies $bgb^{-1}=\pm g$. Since $g$ has projective order four, its trace is nonzero, so the sign is positive and $b$ belongs to the same Cartan. In particular it commutes with all $G_k$. The two- and three-components together are true symplectic automorphisms of $A[6]$ over $k$. The marked pairs $(A,b)$ give the stated fibres by the fine level-six moduli property. This check includes every product of the indicated translations.

The rational isogeny $\eta$ has the kernel $x=0$ on $M[3]$: the other factor of its three-division polynomial is $x^3+108d^3$, with no rational root. The quotient, up to sign, is explicitly

$$
            (x,y)\longmapsto
       \left(\frac{x^3+108d^3}{9x^2},\frac{y(x^3-216d^3)}{27x^3}\right);

$$
this follows by substitution and its poles on the kernel, or the three-isogeny formula. The two choices differ by the only rational origin-preserving automorphisms of $C$, namely $\pm1$. Also $\eta(T_M)=T_0$. For $U=(S-d\sqrt{-d})/(S+d\sqrt{-d})$ on $C$ write

$$
 V(P)=\frac{y(P)-9d\sqrt{-d}}{y(P)+9d\sqrt{-d}}\quad (P\in M).
\tag{5}

$$
For the displayed isogeny $U(\eta P)=V(P)^3$; expand the two cubes $(y\pm9d\sqrt{-d})^3$ and use $x^3=y^2-27d^3$. Reversing the sign of $\eta$ inverts the identity. The zeros and poles of $V$ are the six non-kernel points in $M[3]$, lying above $B,B^-$. Each zero and pole is simple. For all $u\mid n$, the two tests are

$$
                    V([u]G),\qquad V([u]G+T_M).
\tag{6}

$$
They are defined and nonzero for these nontorsion points, have norm one in $k$, and are sent to their inverses by conjugation. Both are needed to recover a point from its coordinates.

At every inert or ramified rational prime the valuation of a norm-one element is zero. At a split $q$ of $k$ we have $q\nmid6d$, since 2 and 3 are inert. The two fixed curves have good reduction. Fix a prime over $q$ with $a=|v(V(P))|>0$ for one of the two points in (6). Its coordinates are integral at $q$ (at infinity $V=1$); both the numerator and denominator in (5) cannot vanish in the residue field. The residue has $y=\pm9d\sqrt{-d}$, and $x^3=-108d^3$ is a unit. Hensel in $x$, with $3x^2$ a unit, gives the corresponding three-torsion section $P_*$ over $\mathbf Q_q$, congruent to $P$ at depth $a$ in the smooth good scheme. The group operations, $\eta$ and multiplication by $\pm n/u$ preserve this congruence on good elliptic schemes. This holds even at $q\mid n/u$. Subtracting the known $T_M$ if it was added in (6) shows that the **same original $Q$** agrees to depth at least $a$ on $C$ with a member of the six fixed sections $\langle B,T_0\rangle$. Under $\eta$ the added point is $T_0$, which explains the use of the three translated sections as well.

Around each of these six points take a Weierstrass equation for the actual universal elliptic curve over a $k$-open neighborhood. Such an equation exists by local trivialization of the Hodge bundle and the smooth Weierstrass model in characteristic zero. Its value at the section is $k$-isomorphic to $A$. Shrink the neighborhood so that its discriminant is a unit. Outside a finite set all data, these equations and identifications, and the complements of the charts at their centres extend over the ring of integers with these primes inverted. Thus at every split $q$ outside that set the fibre giving $E$ and the fibre $A$ agree over the local truncated ring at the full depth $a$, in models defined over $\mathbf Q_q=k_{\mathfrak q}$. Finite étaleness of $[p]$ supplies the $G_{\mathbf Q_q}$-equivariant $\psi$ needed in (3). For each fixed remaining split $q$, the same gives depth at least $a-c_q$ if this is positive, with effective $c_q$ independent of $u,n,r,p$. In fact use a local parameter at the fixed good section on $C$; the coefficient functions are regular rational functions there. Their evaluations agree at valuation at least $a-O_q(1)$, by writing them as quotients with fixed nonzero denominator at the centre. A fixed $\mathbf Q_q$-coordinate change takes their value at that centre to the good model of $A$; its denominators cost another fixed amount. For $a$ above the fixed loss the resulting evaluation has unit discriminant. This gives actual equivariance also at each exceptional split prime, without a local quadratic twist.

Combining this argument with (3), every valuation $a$ in (6) at a split prime whose CM Frobenius is nonscalar at $p$ satisfies

$$
                         a\log q\le C_{d,D}'
\tag{7}

$$
with a common constant. This bound uses all positive and negative valuations and is uniform even in the divisor $u$. For all split primes outside its resulting finite list with a nonzero valuation, $\pi_q$ must be scalar. In the notation $4q=a_q(A)^2+d s_q^2,\ s_q>0$, this means $p\mid s_q$, so $q\ge dp^2/4$.

## 3. The finite residues and the two-coordinate inversion

The order $\mathcal O_k$ has class number one and units $\{\pm1\}$. Let $w$ denote either quantity in (6). It is a unit at $p$, the latter inert in $k$. Factoring its principal fractional ideal and pairing conjugate valuations gives the equality of elements

$$
                     w=\pm\prod_{q\ {\rm split}}
                          (\pi_q/\bar\pi_q)^{b_q},
              \qquad |b_q|=|v_{\mathfrak q}(w)|.
\tag{8}

$$
We use either choice of orientation consistently for each $q$. Ordinary Frobenius gives a generator of one of the prime ideals over $q$: its norm is $q$ and its endomorphism is integral in the fixed maximal order. For each scalar $\pi_q\bmod p$ the indicated quotient reduces to one. By (7) all other nonzero exponents belong to a finite list of integer vectors, independent of $p,r,u$. Consequently both elements in (6), for every divisor, reduce modulo the inert $p$ to elements of one fixed finite set $\mathcal W\subset k^\times$ of norm one. This conclusion is an equality in $\mathbf F_{p^2}^\times$, not just one modulo rational scalars.

The inverse of (5) sends $w\ne1$ to $9d\sqrt{-d}(1+w)/(1-w)$, a rational number for norm-one $w$. Set its value at $1$ to infinity. Omitting finitely many coefficient primes to allow reduction of this finite list gives one finite set $\mathcal Y\subset\mathbf P^1(\mathbf Q)$ such that the two residual ordinates $y([u]G)$ and $y([u]G+T_M)$ both lie in its reduction.

We give the point recovery explicitly. Put $e=-3d$, so $M:y^2=x^3-e^3$. If $P=[u]\bar G$ or $P+T_M$ is the origin, or if an ordinate is zero, then $[2]P=O$. This covers all three geometric two-torsion points, including a pair which can become rational only in the residue field. Otherwise use the chord to $T_M$:

$$
          y(P+T_M)=-\frac{3e^2 y(P)}{(x(P)-e)^2}.

$$
For a pair of finite nonzero rational candidates $Y,Y'\in\mathcal Y$, put $z=-3e^2Y/Y'$. The relations in the residue field are

$$
           (x-e)^2=z,\qquad
           x^3=(3e^2+z)x+2e(z-e^2),\qquad x^3=Y^2+e^3 .
\tag{9}

$$
If $z=-3e^2$ as a rational number these equalities would give $Y^2=-9e^3=(9d)^2(3d)$, impossible over $\mathbf Q$. A fixed nonzero rational difference cannot vanish at arbitrarily large $p$. For the remaining finitely many pairs, $3e^2+z\ne0$ is a fixed rational number and (9) gives a unique rational candidate for $x$. Discard the finitely many reductions in which a false elliptic equation or a denominator could vanish. Thus, uniformly for all the divisors, either $[2]P=O$ or $P$ is the reduction of a point from a fixed finite subset of $M(\mathbf Q)$.

The rational Mordell group has free generator $G$ by R1335–1337. Its torsion is killed by two. For instance, at every good prime $l\equiv2\bmod3$ its order after reduction is $l+1$ by the bijective cube map; suitable classes of $l$ exclude all rational torsion primes above three and the class $5\bmod12$ excludes order four. The three-division polynomial forces $y^2=27d^3$ or $-81d^3$ for a nonzero three-torsion point, both nonsquares over $\mathbf Q$. Write each of the finite rational candidates as $bG+$torsion, and include $b=0$ for the two-torsion cases. This gives (1). The finite construction is effective: after bounding the rational ordinates, the fixed canonical-height estimate bounds $|b|$, so only a finite interval of multiples needs to be examined. All fixed exceptional residue primes can be included in the threshold by the same finite calculations.

For $u\le c\sqrt{\log p}$, compare $y([u]G)$ directly with $\mathcal Y$. The fixed height comparison for the ordinate is

$$
          h(y([u]G))=3u^2\widehat h(G)+O_d(1),

$$
by $y^2=x^3-e^3$ and the $x$-height formula. Distinct rational points of $\mathbf P^1$ with the same reduction at $p$ have sum of heights at least $\log p-\log2$, by the nonzero integral determinant of primitive coordinates. Choose $c>0$ sufficiently small. Then $y([u]G)$ must equal one of the finitely many rational candidates in characteristic zero. This bounds $u$ by a fixed $B$. Finally, if $n>B$ is composed of primes smaller than $c\sqrt{\log p}/(B+1)$, multiply its prime factors one at a time until first exceeding $B$; this produces a divisor in the excluded interval.

## 4. The reduction-order restriction for $r=p$

Assume $p\equiv5\bmod6$. The fixed curve $M$ has good reduction at $p$, with $\#M(\mathbf F_p)=p+1$ by the same cube-map count. The point $[n]\bar G$ has order dividing six. In the finite rational list from §3, any point of infinite order has nonzero sixth multiple over $\mathbf Q$, and can reduce to a point killed by six only at a fixed finite set of primes. The remaining rational points are killed by two. Including the exceptional two-torsion reductions treated separately in §3, we obtain $[2n]\bar G=O$ for all sufficiently large candidates. Thus $h\mid n$.

The order $t$, hence $h$, tends to infinity with $p$: each of finitely many fixed nonzero multiples of $G$ can specialize to the origin at only finitely many primes. Put $B_1=\max_{b\in\mathcal I}|b|$ and take $h>2B_1+2$. Each proper divisor $v$ of $h$ satisfies $v\le h/2$ and, since $h\mid n$, also $v\equiv b_v\bmod h$. It follows that $v=b_v\le B_1$. A composite $h$ has a proper divisor at least $\sqrt h$, which gives a contradiction for $h>B_1^2$. This proves the claimed prime order after removing the rational two-torsion ambiguity. More precisely, for $p\equiv5\bmod6$ the group at $p$ has just one rational point of order two, since there is exactly one cube root of $e^3$ in $\mathbf F_p$.

There is also an effective test on progressions without computing $t$. For every fixed integer $v>B$, sufficiently large $p\equiv-1\bmod 6v$ cannot be a same-index exponent. More uniformly the full interval of forbidden divisors applies to each original candidate, including candidates having arbitrarily many deep or shallow numerator contacts. Together with (1) it is a pointwise restriction, while the general uniform bound for all remaining $\ell$- and $2\ell$-order cases is still open.

# A two-isogeny auxiliary with exactly divisible multiplicative contacts on the two odd-level CM branches

Take a non-CM elliptic curve $E/\mathbf Q$, $J=j(E)$, and an actual nonsplit Cartan prime $p_0>37$ with $p_0\equiv1\bmod12$. Suppose its quadratic quotient is $k=\mathbf Q(\sqrt{-7})$ or $\mathbf Q(\sqrt{-2})$. We use the [exact unmarked torsion comparison](./R2119-exact-cm-torsion-from-one-unmarked-class-number-one-cartan-prime.md), including its discriminant $-8$ extension (formal f4d8a675929b6fbaf007a82b99ad38ef2002d050). It gives at least one pole $r$ of $J$, $n_r=-v_r(J)$, and the odd integer $N=\gcd_r n_r$. After one rational quadratic twist to $E_0$, there is a fixed maximal-order CM model $A_0/\mathbf Q$ with $E_0[N]\simeq A_0[N]$. Every prime dividing $N$ is inert in $k$. Every prime $>37$ dividing $N$ is an actual exceptional prime, with greatest normalizer level its full primary part in $N$. The twist $E_0$ has good reduction away from the poles and the field discriminant. At the poles it is multiplicative, $r\ge2p_0-1$, $r\nmid N$. At an inert pole $r\equiv-1\bmod N$, and at a split pole there is a single sign $\epsilon$ with the CM Frobenius $\pi_r\equiv\epsilon\bmod N\mathcal O_k$. All input is about the original unmarked $J$. An auxiliary introduced below has a rational point of order two even though $E_0[2]$ and $A_0[2]$ are different.

Choose any nonempty collection of distinct original primes $p>37$ dividing $N$ and any depth $1\le h_p\le v_p(N)$. Write $P=p^{h_p}$ when a component is specified and $M=\prod_p p^{h_p}$. The following construction uses the entire $M$ in one curve. If a single component is desired, take $M=P$ from the beginning.

In the two rows take the integers $a,b$, the set $\mathcal J$, and the fixed odd integer $d_*$ below. Put $m=\#\mathcal J$.

$$

\begin{array}{c|r|r|c|c}
 k&a&b&\mathcal J&d_*\\ \hline
 \mathbf Q(\sqrt{-7})&-42&-7&\{-3375,16581375\}&7\\
 \mathbf Q(\sqrt{-2})&4&2&\{8000\}&1.
\end{array}

$$

Write $J=A/B$ with $B>0,\ (A,B)=1$, and form

$$

 H=\prod_{j_0\in\mathcal J}(A-j_0 B),\qquad L=B^m .

$$

In the first row use $C=L,\ H'=H$. In the second use

$$

 H'= H/\prod_{p\mid M}p^{v_p(H)},\qquad C=ML .

$$

Here the positive removed product preserves the sign of $H$. In both rows $(C,H')=1$, and $HH'\ne0$ since $J$ is not a rational CM value. Define

$$

 V=(H')^M,\quad U=aV+C^M,\quad W=U^2-4bV^2,\qquad
 \mathcal B:\ y^2=x^3+Ux^2+bV^2x.                                     \tag{1}

$$

The rational integer $W$ is nonzero (otherwise $b$ would be a rational square). For $e\mid M,\ e>1$ define a squarefree positive integer

$$

       D_e=\prod_{\substack{\ell\ {\rm prime},\ \ell\nmid2d_*\\
                               e\nmid v_\ell(W)}}\ell ,
       \qquad D=D_M.                                                     \tag{2}

$$

Only $W$ occurs in the moving support. Also $D=\operatorname{lcm}_{P\parallel M}D_P$ where $P\parallel M$ here denotes a selected maximal primary factor of $M$. The two given formulas use the same $\mathcal B$ for every component. The construction depends on $M$; one recomputes (1) when choosing a different $M$.

For each actual original pole $r$, with Frobenius acting on prime-to-$r$ torsion, the curve $\mathcal B$ has good reduction and

$$

 v_r\{j(\mathcal B)-j_*\}=mM n_r,\qquad
 j_*=\begin{cases}16581375&k=\mathbf Q(\sqrt{-7}),\\
                         8000&k=\mathbf Q(\sqrt{-2}).\end{cases}          \tag{3}

$$

In the split case the actual Frobenius of $\mathcal B$ on $\mathcal B[N]$ is a single scalar sign. In the inert case its actual trace is zero and its square acts trivially on $\mathcal B[N]$. The modulus $N$ in these two statements is the entire odd original level, including the small prime factors.

There is also an explicit set $\mathcal Q$ of primes of multiplicative reduction of (1). Use $q\nmid 2d_*N,\ 4\sqrt q<N$. In the first row include primes $4q=t^2+7v^2$ with $t,v\in\mathbf Z,\ t\equiv v\bmod2,\ 0<v\mid 2N$; in the second include $q=x^2+2v^2$ with $x\in\mathbf Z,\ 0<v\mid N$. Both representations are primitive at $q$ (the conditions imply $q\nmid v$). For all $q\in\mathcal Q$, one has

$$

     q\mid H',\quad q\nmid W,\quad
     v_q(\Delta_{\mathcal B,\min})=4M v_q(H)>0,\qquad
     \epsilon_q=\left(\frac{C}{q}\right).                               \tag{4}

$$

The sign is $+1$ for split multiplicative reduction. In particular the first row includes $11,23,43,71$ (take $q=x^2+7,\ x=2,4,6,8$); the second includes $3,11,83$ (take $q=x^2+2,\ x=1,3,9$). These primes split in $k$ and hence are not in $N$. The displayed thresholds hold even for $N\ge41$. Every mandatory prime in (4) disappears from (2) whatever its exact positive contact order. In the first row every prime of $D$ splits in the actual $k$. In the second every prime of $D$ splits in the real quadratic field $\mathbf Q(\sqrt2)$. In both rows every selected coefficient prime $p$ is absent from $D$.

Put $S=\{\ell:\ell\mid d_*D\}$ and $L_0=2^{10}(d_*D)^2$. For $q\in\mathcal Q$ write

$$

 H_{q,L_0}(X)=\det(X-T_q\mid S_2(\Gamma_0(L_0)))\in\mathbf Z[X].

$$

Then the full $M$ divides one nonzero integer for each $q$:

$$

 M\mid H_{q,L_0}\big(\epsilon_q(q+1)\big),\qquad
 M\mid\gcd_{q\in\mathcal Q}\big|H_{q,L_0}\big(\epsilon_q(q+1)\big)\big|. \tag{5}

$$

For the gcd any nonempty chosen subset also works. In particular

$$

             \log M\ll_\delta D^{2+\delta},\qquad
             \log p\ll_\delta D_p^{1+\delta}\quad(p\mid M).             \tag{6}

$$

All constants are absolute effective for fixed $\delta>0$; the same two rows and the fixed probe 11 work throughout. In the second bound $D_p$ is computed from (1) also when $p^2\mid M$. There is no requirement that $\mathcal Q$ omit an unspecified bad fixed place, or that $\mathcal B$ be good at all its coefficient primes. In fact in the second row it is good at each of them; in the first row any remaining multiplicative coefficient prime has a $P$-divisible Tate valuation and has a crystalline lift of its Artinian torsion.

## 1. The true ordinary contacts and the rational two-isogeny pencil

Use $\omega=(1+\sqrt{-7})/2$ or $\omega=\sqrt{-2}$ in $\mathcal O_k=\mathbf Z[\omega]$. At a split $q$ as above the Frobenius of the fixed $A_0$ is one of the two conjugate principal generators of norm $q$, up to its two units; thus its coefficient of $\omega$ has absolute value $v$. The prime is split by its primitive norm representation, since it does not divide the field discriminant. Such a $q$ cannot be a pole. At a split pole the actual congruence $\pi\equiv\epsilon\bmod N\mathcal O_k$ makes the nonzero coefficient of $\omega$ a multiple of $N$, so that $q\ge |\operatorname{disc}(k)|N^2/4$. This excludes $4\sqrt q<N$. Both $A_0,E_0$ are therefore good at $q$, and their integral traces are equal by the true $N$-comparison and Hasse. In particular $E_{0,\mathbf F_q}$ is ordinary and has the same Frobenius quadratic field $k$.

For completeness let $\operatorname{End}(\bar E_{0,q})=\mathbf Z+f\mathcal O_k$; either identification of its field with $k$ is allowed. Frobenius implies $f\mid v$. For each $\ell^j\parallel\gcd(v,N)$, the CM Frobenius on $A_0[\ell^j]$ is the integer scalar from its constant coefficient modulo $\ell^j$. The actual isomorphism shows that the same scalar acts on $E_0[\ell^j]$. Thus Frobenius minus that integer kills the whole étale $\ell^j$-torsion and factors through multiplication by $\ell^j$ as an algebraic endomorphism. This divides the nonconstant coefficient $v$ by $\ell^j$ while leaving the quotient inside the true order. Consequently

$$

                 f\mid v/\gcd(v,N).

$$

In the first row the right side divides two since $N$ is odd and $v\mid2N$; in the second it is one. For both possible conjugate identifications the coefficient has the same absolute value. This is the finite-field order lemma also used in the maximal ordinary reduction theorem, [the full-modulus ordinary reduction theorem](./R2119-maximal-ordinary-reduction-from-all-prime-power-factors-of-the-original-level.md). Ordinary CM reduction, or the ring class polynomial with this precise endomorphism order, gives $J\bmod q\in\mathcal J\bmod q$. The singular moduli of discriminants $-7,-28,-8$ are respectively $-15^3,255^3,20^3$ and each of those orders has class number one. For the three values see e.g. Elkies's CM table in [Elliptic curves of unit discriminant over real quadratic fields](https://people.math.harvard.edu/~elkies/rqfu/); for the ordinary ring class polynomial characterization use Sutherland, [Computing Hilbert class polynomials with the Chinese remainder theorem, §2](https://arxiv.org/pdf/0903.2785). Since $q\nmid B$ this proves $q\mid H$, equally $q\mid H'$ as $q\nmid M$. No choice of a uniform CM order across different ordinary primes is needed.

The fixed model $y^2=x^3+ax^2+b x$ has invariant $j_*$. In the second row it has maximal CM by $-8$, and differs by a rational quadratic twist from the fixed $A_0$ at that $j$. In the first, make the short translation at the rational two-torsion point of $y^2+xy=x^3-x^2-2x-1$: completing the square, translating $x$ by 2, and scaling $(x,y)$ by $(4,8)$ gives $y^2=x^3+21x^2+112x$. The rational 2-isogeny with kernel $(0,0)$ has target $y^2=x^3-42x^2-7x$, exactly our row. It thus identifies all odd torsion Galois modules. These fixed models and the normalized references have good reduction at every true pole. A quadratic twist connecting good curves at an odd prime of good reduction is unramified, as follows also on any auxiliary Tate module of odd characteristic different from the residue prime by the good-reduction criterion. This provides the relative sign when the $-8$ comparison model is specified only up to rational quadratic twist.

## 2. Minimal valuations, signs, and both genuine Frobenius actions

For $t=U/V$ one has

$$

 j(\mathcal B)=F(t)=\frac{256(t^2-3b)^3}{b^2(t^2-4b)},\quad
 c_4=16(U^2-3bV^2),\quad \Delta=16b^2V^4 W.

$$

At a prime $\ell\nmid2b$, a divisor of $V$ is prime to $U$, so the model is minimal multiplicative and $v_\ell(\Delta_{\min})=4M v_\ell(H')$. A divisor of $W$ is prime to $V$ and then $U^2-3bV^2\equiv bV^2\not\equiv0$ there; it too is minimal multiplicative, with exact valuation $v_\ell(W)$. Every other such $\ell$ is a prime of good reduction. In particular the only varying prime support visible to $P=p^h$ away from $2d_*$ is $D_P$. At $q\mid H'$, the nodal reduction has tangent lines with slopes $\pm\sqrt U$ and $U\equiv C^M\bmod q$. Since $M$ is odd this gives (4). One compulsory odd prime already makes $j(\mathcal B)$ nonintegral, so $\mathcal B$ has no CM. The point $(0,0)$ supplies a rational cyclic 2-isogeny. Lemos's [rational-isogeny theorem, restated as Theorem 1.3](https://link.springer.com/article/10.1007/s00209-018-2189-8) now gives the full residual ${\rm GL}_2(\mathbf F_p)$ at every $p>37$ for this actual auxiliary curve.

At any $\ell\mid W,\ \ell\nmid2b$, reduction of $U^2=4bV^2$ shows that $b$ is a nonzero square modulo $\ell$. This proves both splitting claims. In the first row $b=-7$, so no selected coefficient prime can divide $W$. If such a $p$ divides $V$, it is multiplicative but with its valuation in $4M\mathbf Z$. In the second $p\mid M$ forces $p\nmid H'$, $t\equiv a\bmod p$ with $a^2-4b=8$, so $p$ is a prime of good reduction. At 7 in the first row the Swan conductor is zero: a potentially multiplicative elliptic curve acquires split multiplicative reduction over degree at most two, and potentially good inertia at residue characteristic seven has order prime to seven. This also follows from (1): $7\nmid U$ makes the equation multiplicative, while $7\mid U$ gives $7\nmid V$ and $v_7(\Delta)=3,\ v_7(c_4)\ge1$, hence potentially good. The elliptic conductor exponent there is at most two. The universal dyadic elliptic conductor exponent bound is eight.

At a pole $r$ of $J$, $A$ (the numerator), $H'$ and each coefficient prime are units in $\mathbf Z_r$. Thus $V$ is a unit and $t-a=(C/H')^M$ has exact valuation $mM n_r$. The numbers $b,a^2-4b$ are $r$-units. Reduction of $\mathcal B$ is the quadratic twist by $V\bmod r$ of the fixed reduction at $a$. The derivative can be checked without choosing any local root:

$$

      F'(a)=F(a)\frac{2a(2a^2-9b)}{(a^2-3b)(a^2-4b)}.

$$

For $(-42,-7)$, $a^2-3b=1785=3\cdot5\cdot7\cdot17$, $a^2-4b=1792=2^8\cdot7$, $2a^2-9b=3591=3^3\cdot7\cdot19$, and $F(a)=255^3$. For $(4,2)$ the three entries are $10,8,14$ and $F(a)=20^3$. Every numerator or denominator factor in the derivative is an $r$-unit. Factoring the difference quotient at $a$ now proves (3); in particular the two rational invariants are different. At a split pole the original normalized Tate representation at level $N$ is unramified (all its orders divide $n_r$), with a primitive unramified-sign Tate eigenvector. The unmarked theorem gives $\pi_r\equiv\epsilon\bmod N\mathcal O_k$ on the single CM module; the 2-isogeny in the first row has odd-level invertible degree, and the unramified quadratic twists in either row only multiply by one sign. Good reduction identifies prime-to-$r$ torsion over the unramified local base with that of the special fibre. It follows that the original split pole gives scalar Frobenius on $\mathcal B[N]$. At an inert pole both fixed and auxiliary reductions have trace zero by the CM trace formula, while their Frobenius determinant is $r\equiv-1\bmod N$. Cayley–Hamilton gives the assertion about its square. This records the actual Frobenius for each pole of the original curve, not a Frobenius at a selected auxiliary divisor of $W$.

## 3. Full moduli and an integer built only from the exceptional valuations of $W$

Use the [coefficient-flat Hecke theorem](./R2119-one-full-lowered-hecke-integer-and-the-ring-class-obstruction-at-every-split-pole.md), whose representation argument depends on the local hypotheses on the rational auxiliary, not on the form of its original parametrization. We check each input here. For a residual prime $p\mid M$, modularity and the weight-two level-lowering theorem give a characteristic-zero newform $f$ of trivial character and level dividing $2^8d_*^2D_p$ giving its residual torsion. Indeed the residual representation is full, and at odd semistable places the ramified inertia has conductor exponent one precisely where $p$ does not divide its positive Tate valuation; at every other odd semistable place the inertial action disappears. In the second row coefficient $p$ is good; in the first, if it is multiplicative, its valuation is divisible by $M$. The $p$-torsion is then the unramified quadratic twist of the Kummer extension of a unit and is finite flat. This yields weight two with prime-to-$p$ level. The bounds at 2 and fixed 7 have just been checked. These are the hypotheses of Ribet's level-lowering for elliptic curves as stated by Bennett–Mihăilescu–Siksek, [The generalized Fermat equation, §3.5, Th. 8 and (25)](https://personal.math.ubc.ca/~bennett/BeMuSi-Springer-2016.pdf#page=20). At $q=11$ the same prime $\lambda\mid p$ of $f$ gives

$$

             a_{11}(f)\equiv\epsilon_{11}\,12\bmod\lambda .

$$

Every conjugate of $a_{11}(f)$ has absolute value at most $2\sqrt{11}$. The integer norm of its nonzero difference from $\epsilon_{11}12$ is thus nonzero, divisible by $p$, and at most $(12+2\sqrt{11})^{[K_f:\mathbf Q]}$ in absolute value. The degree is bounded by the dimension of the indicated $\Gamma_0$ cusp space, $\ll_\delta D_p^{1+\delta}$ by the index formula and $\prod_{\ell\mid D_p}(1+1/\ell)\ll_\delta D_p^\delta$. This proves the second part of (6). It also excludes all rational newforms outright, since $12+2\sqrt{11}<37$. This step alone would not control arbitrarily deep powers of any one fixed $p$.

For $P=p^{h_p}$ the dual $G_{\mathbf Q}$-action on $\mathcal B[P]$ has fixed determinant $\chi_p^{-1}$, residual modularity at weight two as above, and absolutely irreducible residual image of order divisible by $p$. Its local deformation outside $p$ and $\Sigma=\{2\}\cup S$ is unramified, including the primes dividing $V$: their minimal multiplicative valuations are multiples of the actual $P$. The residual places requiring extra ramification conditions lie in $\Sigma$. At $p$ a good curve gives the required reduction of a crystalline lattice of weights zero and one in the dual convention. When multiplicative, write the Tate parameter $p^v u$ with $u$ a unit. The factor $p^v$ is a $P$-th power as $P\mid v$, so the actual $P$-torsion is that of $u$, up to unramified twist. The compatible finite flat Kummer groups for $u$ at all depths (components $x^{p^j}=u^i$ indexed by $i\bmod p^j$, with the usual carry by $u$) form a $p$-divisible group and furnish the required integral crystalline lift. Thus Dimitrov [On Ihara's lemma for Hilbert modular varieties, §1.2, Def. 4.2–4.5 and Th. 6.6](https://arxiv.org/pdf/math/0503134) applies over $\mathbf Q$ to this actual Artinian deformation. The tensor-induction condition is absolute residual irreducibility and $p$ dividing the residual image order in this base field. The theorem identifies the deformation ring with a reduced Hecke order inside the prime-to-$p$, weight-two eigenform factors with fixed trivial finite determinant.

Here $\Sigma$ is disjoint from each selected $p$. At auxiliary $\ell\in\Sigma$ the wild inertia image is prime to $p$; reduction preserves its invariants for each wild ramification subgroup by averaging. Hence all Hecke lifts have the same Swan conductor as the elliptic lift. The tame conductor is at most two, so all odd exponents are at most two, and the dyadic exponent is at most ten. All factors consequently occur at levels dividing $L_0$. For $q\in\mathcal Q$, which is prime to these levels and $M$, the characteristic polynomial at level $L_0$ annihilates the element $T_q$ in that reduced order componentwise. The Artinian evaluation on the actual torsion sends $T_q$ to the covariant Frobenius trace modulo $P$ (equivalently $q$ times the trace on the linear dual). At the genuine multiplicative $q$ this trace is $\epsilon_q(q+1)$ by (4) and the Tate representation. Divisibility in a coefficient integer ring modulo $P$ for this rational integer gives divisibility by $P$ in $\mathbf Z$. Taking the product over the distinct rational coefficient primes proves (5). The Hecke action on the rational cusp space is integral, and the absolute values of all eigenvalues are at most $2\sqrt q<q+1$; all evaluations in (5) are nonzero. At $q=11$, $\log M\le\dim S_2(\Gamma_0(L_0))\log(12+2\sqrt{11})\ll_\delta D^{2+\delta}$. This completes (6).

At a true pole $r$ one moreover has $r\nmid 2d_*D$, so the same Hecke order gives the integral certificate $M^2\mid \#J_0(L_0)(\mathbf F_{r^2})$. At a split pole one may use over $\mathbf F_r$ the Jacobian itself if the scalar on $\mathcal B[M]$ is $+1$, and its quadratic twist if it is $-1$. Here is the lattice argument for the square. Over a sufficiently large coefficient DVR $\mathcal O$, the universal rank-two module over the reduced local order $T$ is $\mathcal O$-free of rank $2\operatorname{rank}_{\mathcal O}T$; its Frobenius minus identity at $r^2$ has cokernel surjecting onto $(\mathcal O/P\mathcal O)^2$ by the actual evaluation. All its characteristic-zero factors are genuine two-dimensional form representations, so its determinant is nonzero and has $\mathcal O$-valuation at least $2h_pe(\mathcal O/\mathbf Z_p)$. Each localized form embedding occurs in the split coefficient product at most once for this Hecke algebra. The full Eichler–Shimura factorization of the Jacobian order includes all those factors with at least these multiplicities; the remaining factors are integral. Intersecting with $\mathbf Z$ and multiplying over $p\mid M$ gives the square divisibility. This is the [full-lattice Jacobian argument](./R2119-weight-two-selmer-deformations-and-squared-jacobian-orders-at-all-original-poles.md), here in its coefficient-flat case; it uses $\operatorname{Frob}_r^2=I$ on the actual auxiliary torsion rather than a bound on its trace alone. The signed split case applies it to $\pm\operatorname{Frob}_r$.

## 4. Two different, largely disjoint required odd supports on the same input

The construction also works with $U_s=aV+sC^M$ for $s=1,2$, $W_s=U_s^2-4bV^2$, and all other data fixed. At every odd prime the coprimality calculations remain valid. Any common dyadic divisor in the second equation is harmless since its conductor is bounded for every elliptic curve over $\mathbf Q$. The compulsory signs become $(sC/q)$; the original contact orders in (3) are unchanged, and each selected $p$ still has a good or crystalline-liftable full $P$-level by the same argument. Both curves have multiplicative reduction at the same true probes, and both have non-CM surjective residuals. Thus the two bounds (6) apply separately to $D_{e,s}=\prod_{\ell\nmid2d_*,\,e\nmid v_\ell(W_s)}\ell$.

Suppose an odd $\ell\nmid2d_*$ divides both $W_1,W_2$. The case $\ell\mid V$ is impossible; the case $\ell\mid C$ would force $\ell\mid a^2-4b$, whose primes are all in $2d_*$. Hence $z=C^M/V$ is a unit in $\mathbf F_\ell$ and $(a+z)^2=(a+2z)^2=4b$. Subtracting gives $3z=-2a$, including the case $\ell=3$. Multiplying the first relation by 9 now shows $\ell\mid a^2-36b$. The first row gives $2016=2^5\cdot3^2\cdot7$, but 3 is inert in the actual field and cannot divide either norm. The second gives $-56=-2^3\cdot7$. Thus the first two odd radicals are coprime, while in the second deleting 7 makes them coprime. If $D_{e,s}'$ denotes deletion of 7 in the latter row and no deletion in the former, one obtains, with effective constants,

$$

 (D'_{e,1},D'_{e,2})=1,\quad
 D'_{M,s}\gg_\delta(\log M)^{1/(2+\delta)},\quad
 D'_{p,s}\gg_\delta(\log p)^{1/(1+\delta)}
 \qquad(s=1,2;\ p\mid M).

$$

These are two explicit integers built from the *same* original numerator and denominator and full marked modulus. Their required supports concern the residual multiplicative primes of the two displayed auxiliary equations. No bound on the number of prime divisors of the original denominator, or absolute bound on its odd modulus $N$, follows here.


## 5. Coefficient-prime and characteristic-three audit

Every selected primary part $P=p^{h_p}$ belongs to the same explicitly constructed curve (1). In the second row the deletion in $H'$ and the factor $M$ in $C$ are made once for the whole selected product. At each selected $p$, $V$ is a unit and $W\equiv8V^2\not\equiv0\pmod p$. In the first row the norm $W=U^2+28V^2$ and coprimality exclude every inert selected $p$ from $W$; if such a prime divides $V$, its true minimal Tate valuation is divisible by the full $P$. These verifications put every component into the coefficient-flat deformation theorem. A residual newform alone is used only for the second estimate in (6); the first estimate and the Jacobian square use the entire integral Hecke order.

The ordinary ring-class argument in §1 at $q>3$ is the CM reduction description in Sutherland's §2. The only possible probe of residue characteristic three is in the discriminant $-8$ row, and it can also be verified without a restriction on the characteristic of that reference. Over $\mathbf F_3$, completing the square puts any elliptic curve into
$$
 y^2=x^3+a_2x^2+a_4x+a_6 .
$$
For an ordinary curve $a_2\ne0$; a translation of $x$ removes $a_4$. Nonsingularity then means $a_6\ne0$. Directly counting the three fibres gives the complete four possibilities:
$$
 \begin{array}{c|c|r|c}
 a_2&a_6&a_3&j\\ \hline
 1&1&-2&2\\
 1&2&1&1\\
 2&1&-1&1\\
 2&2&2&2 .
 \end{array}
$$
Here $\Delta=-a_2^3a_6$, $c_4=a_2^2$ in $\mathbf F_3$, so the stated invariants also follow directly. Trace $\pm2$ therefore forces $j=2=8000\bmod3$. The original full-level comparison at the good prime three makes its trace that of the fixed reference, proving the required factor of $H'$ at this probe as well. The calculation is over this one fixed residue field; no range of original exceptional primes is enumerated.

The fixed probe $11$ suffices for all numerical bounds and for non-CMness in both rows. It is split in the genuine $k$, hence never divides the original $N$ or the selected $M$ and is never removed in forming $H'$. Its actual positive contact valuation makes the auxiliary genuinely multiplicative there. At level $L_0$ its Hecke eigenvalues have every complex absolute value at most $2\sqrt{11}$, so the evaluation at the same actual Tate sign times $12$ is nonzero before any finite-ring evaluation. This supplies an integer divisibility constraint on all selected depths at once.

The two support bounds in §4 refer to two explicit integers made from the same original $J$ and $M$. Their near-disjointness is deterministic, and their remaining support parameters may still grow. The theorem does not assert an absolute bound on $N$ or turn the auxiliary curves into counterexamples to uniformity.

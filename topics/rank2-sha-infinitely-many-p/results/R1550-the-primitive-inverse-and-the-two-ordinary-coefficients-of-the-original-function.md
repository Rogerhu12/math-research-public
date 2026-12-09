# R1550 — 原首槽的本原逆与外部分母素数的有效逃逸

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-09-the-primitive-inverse-of-the-first-elliptic-multiplier-and-the-residue-primes-in-its-denominator.md)。以下保留全部证明正文。

# The primitive inverse of the first physical elliptic multiplier and the residue primes in its denominator

Let $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, $\mathcal O=\mathcal O_K$, and $M=90$. Give $E$ its original marked CM action, differential and level-$M$ character $\chi$. In the additive uniformization the first function is
$$
 f=DG=-\frac16\sum_{C=b\Omega/M}\chi(b)\wp(z+C).
$$
The residue classes $b$ run over the units of $\mathcal O/M$. This is the same function as in [the primitive first-slot bound](../notes/2026-12-09-a-positive-primitive-correlation-of-the-original-five-factors-and-a-lower-bound-for-every-compatible-first-slot-eigenvalue.md). Its double poles at the original primitive marks have unit leading coefficients at every prime outside $2,3,5$, and the marks have disjoint good reduction there. It is regular at the identity. For $\epsilon\in\mu_6$ it satisfies $f([\epsilon]Q)=\epsilon^{-1}f(Q)$.

Fix a sufficiently large good split prime $p=\pi\bar\pi$, $N=p^m$, $m\ge2$, a generator $P_m$ of $E[\pi^m]$, and a primitive character $\nu$ of $(\mathbf Z/N)^\times$. In an embedding at $\pi$, let $\epsilon_\pi\in\mathbf Z_p^\times$ be the action of $\epsilon$ on the connected $\pi$-division tower. Keep the complete compatible angle $\nu(\epsilon_\pi)^{-1}=\epsilon$. With the original sign of the finite additive Fourier transform let
$$
 S_f(\nu^{-1})=\sum_{a\in(\mathbf Z/N)^\times}\nu(a)^{-1}f([a]P_m),
 \qquad \Theta_f(\nu)=N^{-1}\tau(\nu)S_f(\nu^{-1}).
 \tag{1}
$$
In particular we have included the actual primitive Gauss sum in the multiplier.

There are positive constants $C_p,D_p$ such that, for every $m$, every compatible primitive $\nu$ and every prime over a rational $\ell\nmid 30p$,
$$
 v_\ell(\Theta_f(\nu))>0\quad\Longrightarrow\quad
                 m\le C_p\bigl(1+v_p(\ell^{D_p}-1)\bigr).            \tag{2}
$$
The integrality $v_\ell(\Theta_f(\nu))\ge0$ holds throughout this range. Thus the inverse has no denominator at any fixed such $\ell$ once $m$ is sufficiently large. New denominator primes are at least $p^{c_p m-O_p(1)}$ and satisfy the congruence in (2). At the connected study place, on each compatible tame branch $\eta$ there is an integer $d_{\eta,p}\ge0$ such that for all sufficiently large $m$
$$
          v_\pi(\Theta_f(\nu))=
                \frac{d_{\eta,p}}{\varphi(p^{m-1})},
        \qquad \nu|_{\mu_{p-1}}=\eta,\quad v_\pi(p)=1.                \tag{3}
$$
In particular a single factor $p$ clears the inverse on the primitive cyclotomic quotient over the unramified integers, simultaneously on all these branches. These assertions do not require a nonzero native derivative. The archimedean size of the same multiplier was bounded in the cited primitive first-slot result.

## The connected unit measure

Over the completed unramified integers at $\pi$ use an integral ordinary isomorphism with the formal multiplicative group. The additive Amice transform of the original measure is the germ of $f$. Its values on compatible additive characters at the finite layers give the division points, and the inverse finite Fourier transform gives the original additive table. One may choose $P_m$ compatibly here: changing any primitive generator permutes the table and multiplies a multiplicative eigenvalue by a unit. Removing the additive coordinates divisible by $p$ gives the transform
$$
 f(z)-p^{-1}\sum_{T\in E[\pi]}f(z+T)
       =f(z)-\chi(\pi)^{-1}\frac{\pi}{\bar\pi}f([\pi]z).
 \tag{4}
$$
Indeed the full division sum of the translated $\wp$ is $\pi^2\wp([\pi](z+C))$ plus a constant independent of $C$. The constant disappears in the old character, and replacing $[\pi]C$ by the original mark gives exactly $\chi(\pi)^{-1}$. Consequently the reduction of (4) is the rational function $\bar f$ in the same formal chart.

Let $\mathcal T=\mu_{p-1}\subset\mathbf Z_p^\times$ and let $\mathcal U$ be representatives of $\mathcal T/\mu_6$, with the indicated $\pi$-identification. The tame idempotent for $\eta$ acts in the additive transform by the finite sum of $f_{\rm unit}([t]z)$ with coefficients $\eta(t)^{-1}/(p-1)$. In reduction, the six terms of each coset agree after their coefficients are included. Suppose the remaining sum were zero as a formal germ. Take the closed Zariski closure of the formal subgroup $z\mapsto([u]z)_{u\in\mathcal U}$ in $E^{\mathcal U}$ over the algebraic closure of the residue field. The germ maps into the identity component and its closure is a connected algebraic subgroup: the germ is irreducible, and its product is dense in the product of its closures, so addition and negation preserve the closure. Each coordinate maps onto $E$. Two distinct coordinates together map onto $E^2$. Otherwise the image would be an elliptic curve and there would be a nonzero endomorphism relation between its two projections. On an ordinary reduction the geometric rational endomorphism algebra is $K$, and on the height-one formal group this relation reads $a u+b v=0$ in $\mathbf Q_p$, for $a,b\in K$. The ratio $u/v$ is a root of unity outside $K$, since the representatives differ modulo $\mu_6$. This is impossible.

For one coordinate, any irreducible component above a pole of $\bar f$ has codimension one in this abelian subvariety. The simultaneous inverse image of that pole and a pole in any other coordinate has codimension two, by pairwise surjectivity and the constant dimension of fibers of a homomorphism. Thus the poles from the chosen coordinate cannot disappear in the tame sum. This proves the reduced measure is nonzero. Equivalently its Iwasawa series on $1+p\mathbf Z_p$ has at least one unit coefficient: multiplication and additive-coordinate descriptions of the same tame component are identified by restriction to $1+p\mathbf Z_p$ and its finitely many disjoint translates, with $(p-1)^{-1}$ integral. Write $d_{\eta,p}$ for the least exponent of such a coefficient. At a primitive wild root $\zeta$ of order $p^{m-1}$, $v_p(\zeta-1)=1/\varphi(p^{m-1})$. Once $\varphi(p^{m-1})>d_{\eta,p}$ the unit term of that degree has uniquely smallest valuation. This proves (3), including when smaller characteristic-zero coefficients are nonzero multiples of $p$. The primitive quotient adjoining $\zeta$ to the unramified integers is a discrete valuation ring, so (3) gives the asserted integral inverse after multiplication by $p$. This is a statement on the primitive quotient: it uses no integral idempotent separating primitive and imprimitive parts in the full group ring.

## Frobenius and the shorter torsion sums

For the external estimate reduce at a good $\ell\nmid 30p$; throughout this section character values and points denote their actual reductions. The old level and every $\pi$-power point have coprime orders, so all values in (1) are defined and integral. The product of the two primitive Gauss sums for inverse characters is a unit times $N$, a unit here. Noninvertibility of (1) is therefore equivalent to the vanishing of $S_f(\nu^{-1})$ in the residue field.

Choose $D_p$ divisible by the degree of a fixed Galois old field containing the complete old data, by $\varphi(p)$ and by $\varphi(p-1)$. Increasing it by their product is harmless. Put $Q=\ell^{D_p}$ and $w=v_p(Q-1)\ge1$. The $Q$-Frobenius fixes the old data and the CM action, hence acts by a scalar unit on the cyclic $E[\pi^m]$. It also fixes all reduced tame character values: their order divides the prime-to-$\ell$ part of $p-1$. A zero of the character sum gives zeros at every character obtained by raising it to $Q^j$: the point has only been multiplied by a unit and reindexing changes the sum by a nonzero scalar. On the principal units a primitive character has order $p^{m-1}$, and $Q$ generates $1+p^w\mathbf Z_p$ modulo this order. Therefore the differences from the original character run over the entire dual of
$$
 (\mathbf Z/p^m)^\times/\bigl(\mathcal T(1+p^{m-w}\mathbf Z_p)\bigr)
$$
when $m\ge2w+1$. The smaller $m$ already satisfy (2). The displayed quotient is a $p$-group, even if $\ell\mid p-1$, so Fourier inversion is valid at $\ell$. Its vanishing on every frequency says that the corresponding original weighted sums vanish separately on each coset of $\mathcal T(1+p^{m-w}\mathbf Z_p)$.

In particular take coset representatives of the form $s\equiv1\bmod p^w$, allowing repetitions. Set $T=[p^{m-w}]P_m$ and let $\xi=\nu(1+p^{m-w})^{-1}$, a primitive $p^w$-th root. Since $m\ge2w+1$, the map $b\mapsto1+p^{m-w}b$ is additive modulo $p^m$, and $[s]T=T$. Dividing out the nonzero common factor $\nu(s)^{-1}$, the resulting equation is
$$
 \sum_{u\in\mathcal U} \nu(u)^{-1} F_u([us]P_m)=0,\qquad
 F_u(Z)=\sum_{b\bmod p^w}\xi^b f(Z+[ub]T).
 \tag{5}
$$
The six equal terms in each $\mu_6$-orbit have been combined and their common factor six removed. Each $F_u$ has a pole: the $p^w$ translates have pairwise disjoint sets of poles because their nonzero differences belong to $E[\pi^w]$ and all old poles belong to $E[M]$. Their total polar degree is bounded by a fixed constant times $p^w$, uniformly in the residue characteristic.

## A zero estimate on the product of the original elliptic curve

Use the $\pi$-embedding to regard $\mathcal T$ as the roots of unity in $L=\mathbf Q(\mu_{p-1})$. This field contains $K$. The chosen representatives of $\mathcal T/\mu_6$ span $\mathcal O_L=\mathbf Z[\mu_{p-1}]$ over the principal ring $\mathcal O$. Choose an $\mathcal O$-basis $\beta_1,\ldots,\beta_d$ of $\mathcal O_L$ and write $u=\sum_i a_{ui}\beta_i$. On $A=E^d$ use the actual maps
$$
 L_u:A\longrightarrow E,\qquad
 L_u(Z)=\sum_i [a_{ui}]Z_i,\qquad
 \Gamma_n=\{([\beta_i]_\pi V)_i:V\in E[\pi^n]\}.                    \tag{6}
$$
Brackets with subscript $\pi$ in (6) act only on the indicated finite cyclic group by the residue of the $p$-adic integer. Thus $|\Gamma_n|=p^n$, since the representatives span one. The maps $L_u$ are algebraic CM maps on the full abelian variety. Any two different representatives are independent over $K$; the corresponding pair of maps is surjective on $E^2$ in every residue characteristic considered here. For instance an invertible two-by-two minor gives an isogeny even when its degree is divisible by $\ell$.

As in the connected argument, the rational function $\sum_u \nu(u)^{-1}F_u\circ L_u$ has a noncancelling pole. Its zero divisor $D$ is proper and has degree at most $c(p)p^w$ in the fixed product polarization: its poles are bounded by the pullbacks of the polar divisors already counted for $F_u$, and all the maps $L_u$ are fixed for this $p$. Formula (5) puts one full coset of $\Gamma_{m-w}$ in $D$. There is no evaluation on a pole on that coset. The following degree argument controls the depth of any such coset uniformly in $\ell$.

In a fixed product projective embedding write $\deg X$ for the sum of the degrees of the irreducible components, with reduced structures. For arbitrary intersections of translates of a closed set of degree at most $h$, the degree of the intersection is bounded by $(1+h)^{O_p(1)}$. Here is one elementary justification for this use of Bézout. A projective set of total degree $h$ is set-theoretically cut out by hypersurfaces of degree at most $h$: for each component and a point outside it, a generic linear projection to dimension one greater than the component separates the point from its image hypersurface, of degree at most the component degree. Multiply the separating equations for the components. Translation preserves degrees on $A$, by numerical equivalence of the polarization with its translates. On an affine projective chart all the equations obtained have degree at most $h$. Successive generic linear combinations of them cut away components outside the common zero set, with a drop in dimension at each step. Keeping components already contained in that set gives the claimed power bound by Bézout in the fixed ambient dimension. The finitely many charts, or homogenized versions of these cuts, bound the projective components as well. This bound does not depend on how many translates were intersected.

Put $\Gamma=\Gamma_{m-w}$. The intersection $X=\bigcap_{g\in\Gamma}(D+g)$ is nonempty, proper and preserved by $\Gamma$. Choose one irreducible component $Y$. Its degree and the index of its stabilizer in $\Gamma$ are at most $(1+\deg D)^{O_p(1)}$: the latter is bounded by the number of components. The reduced stabilizer $S$ of $Y$ in $A$ has degree bounded by a power of $1+\deg Y$, by the same argument applied to $\bigcap_{y\in Y}(Y-y)$. Indeed inclusion of a translate of $Y$ in $Y$ implies equality by irreducibility and equality of dimensions. Dividing by the number of components of $S$ bounds the further index necessary to land in $S^0$.

The cyclic group $\Gamma$ is stable under $[\omega]$, where $\omega=(-1+\sqrt{-3})/2$. Its subgroup in $S^0$ is stable under this same action because a cyclic group has only one subgroup of a given order. Form
$$
                    B=(S^0\cap[\omega] S^0)^0.
$$
Here and henceforth the connected subgroups in these intersections have reduced structure. The whole intersection is $\omega$-stable: if $x=\omega y$ with $x,y\in S^0$, then $\omega x=-x-y\in S^0$, and $\omega x$ also belongs to $\omega S^0$. Thus $B$ is a proper CM-stable abelian subvariety. Bézout in the fixed embedding and the component bound just used give
$$
     \deg B,\quad [\Gamma:\Gamma\cap B]\ \le\
                       c(p)(1+\deg D)^{C(p)} .                        \tag{7}
$$
The constants include the product embedding and are independent of the characteristic. In particular there is a full $\Gamma_{n'}\subset B$ with $n'\ge m-w-O_p(1+w)$.

For clarity, we give a bound on the coefficients of a CM relation defining $B$. Put $b=\dim B<d$. If $b=0$, then $n'=0$ and (7) already suffices. Otherwise choose $b$ coordinate projections that give an isogeny $P:B\to E^b$. They can be selected successively by increasing the dimension of the image. Its degree $d_P$ is at most a constant times $\deg B$, by intersecting with general coordinate point fibers in the product polarization, including inseparability multiplicities. Choose an omitted coordinate $j$. There are $a_i\in\mathcal O$, indexed by the selected coordinates, satisfying on $B$
$$
         [d_P]\operatorname{pr}_j=\sum_i[a_i]\operatorname{pr}_i,
            \qquad |a_i| \ll_p \deg B .                               \tag{8}
$$
Indeed $[d_P]$ kills the kernel group scheme of the isogeny and factors through it. The resulting homomorphisms commute with $[\omega]$ because $B$ and its coordinate maps do. The centralizer of $K$ in the geometric rational endomorphism algebra of $E$ is $K$: this holds in the ordinary field and in the supersingular quaternion algebra. Its integral centralizer is the maximal order $\mathcal O$. For the size, replace coordinate $i$ in $P$ by $j$, obtaining $P_i'$. Multiplying that coordinate of $P_i'$ by $d_P$ gives, after $P$, an integral matrix equal to the identity except in row $i$, whose entries are the $a_i$ of (8). If $a_i=0$ no estimate is needed; otherwise degrees give
$$
             {\rm N}(a_i)=d_P\deg P_i'\ll_p(\deg B)^2.
$$
This also explains why new supersingular endomorphisms do not change the norm estimate.

The algebraic integer $u_*=d_P\beta_j-\sum_i a_i\beta_i\in\mathcal O_L$ is nonzero by basis independence. Evaluation of (8) on $\Gamma_{n'}$ says that its $\pi$-adic component is divisible by $p^{n'}$. Since it is integral everywhere,
$$
       p^{n'}\mid |{\rm N}_{L/\mathbf Q}(u_*)|,\qquad
       |{\rm N}_{L/\mathbf Q}(u_*)|\ll_p (1+\deg B)^{[L:\mathbf Q]} .
$$
Combining this with (7) and the bound for $\deg D$ gives $m\ll_p1+w$, proving (2). The argument gives the restriction on moving residue primes directly for the whole original elliptic multiplier. For the general nonvanishing method using rational functions on CM elliptic curves and their products, see [Finis, *Divisibility of anticyclotomic $L$-functions and theta functions with complex multiplication*](https://annals.math.princeton.edu/wp-content/uploads/annals-v163-n3-p02.pdf).


## The four native reference factors at the polar tame character

The exterior-prime argument also applies to $J=-y/x$. Its simple poles on $E[\sqrt{-3}]$ have residues $1,-1/2,-1/2$, units at all the good residue primes in (2). Its weight under $\mu_6$ is the same as that of $f$. The point $O$ never occurs as an argument in the original primitive unit sum in (1), or in a summand of (5) on the test coset since $m>w$. The private-pole argument uses the entire three-point polar divisor, including $O$. Thus after increasing $C_p$ once, (2) holds for $\Theta_J$ and for the entire primitive multiplier $\Theta_f\Theta_J^4$. This also ensures simultaneous characteristic-zero nonvanishing of all five factors on every compatible primitive branch at sufficient depth, by using just one fixed external good prime.

There is an exact connected valuation for all four reference factors on the tame branch $\eta=\omega_p^{-1}$, where $\omega_p$ is the Teichmüller character. To see it in the same physical normalization, use a coordinate $T$ on the formal multiplicative group as above. Since $J$ has a simple pole of unit residue in the original differential, its expansion is
$
                  J(T)=U/T+B(T),\qquad U\in W^\times,\quad B\in W[[T]],
$
where $W$ denotes the unramified integer ring of the ordinary chart. Choose the rational integer $c=1+p$ and form $J_c=J-cJ\circ[c]$. This is a regular odd germ. As actual finite Fourier measures its eigenvalues on units are
$
                   \Theta_{J_c}(\nu)=(1-c\nu(c))\Theta_J(\nu).        \tag{9}
$
The odd value of $J_c$ at zero agrees with the original convention $J(O)=0$; a different isolated value there would in any case cancel on the primitive multiplicative characters.

The smooth part arising from $U/T$ has additive transform
$
              U\left(\frac1T-\frac{c}{(1+T)^c-1}\right).
$
Its $(k-1)$st moment on units for $k\ge2$ is $U(1-p^{k-1})(1-c^k)B_k/k$, with $B_k$ the ordinary Bernoulli number. Indeed $T=\exp z-1$ gives this moment on the whole additive group without the Euler factor. The average of its translates over the $p$th roots of unity gives this same additive transform with $1+T$ replaced by $(1+T)^p$ (use the partial fractions of $X^p-1$ and $p\nmid c$). Subtracting this average gives exactly the displayed Euler factor. The $B(T)$-part of the same unit moment is $(1-c^k)$ times the integral unit-domain moment of $B$. For $k=p-1$, von Staudt--Clausen gives $v_p(B_k)=-1$, while $v_p(1-c^k)=1$ and $p\nmid k$. The first contribution is a unit and the latter lies in $pW$. The moment of the actual smooth reference at the character $x^{p-2}$ is therefore a unit. Its reduction detects the constant coefficient on the tame branch $\omega_p^{-1}$, since the principal-unit character $x^{p-2}/\omega_p^{-1}(x)$ has values in $1+pW$. The branch series for $J_c$ is consequently a unit. For $m\ge2$, $c=1+p$ generates the principal-unit quotient, so $v_p(1-c\nu(c))=1/\varphi(p^{m-1})$ at every primitive $\nu$ on that branch. We obtain
$
 v_\pi\Theta_J(\nu)=-\frac1{\varphi(p^{m-1})},\qquad
 v_\pi\bigl(\Theta_f(\nu)\Theta_J(\nu)^4\bigr)
       =\frac{d_{\omega_p^{-1},p}-4}{\varphi(p^{m-1})}               \tag{10}
$
in the second formula for all sufficiently large $m$. In particular $d_{\omega_p^{-1},p}<4$ is a sufficient condition for finiteness of the usual primary group: under the contrary infinite-primary condition the complete original unit array is integral by [the fourth-order criterion](../notes/2026-12-09-a-single-cyclotomic-fourier-coefficient-detecting-the-fourth-order-ordinary-condition-on-the-curve-with-coefficient-225.md), and so is its value on every finite character. A reduction of the branch series may have larger order than its characteristic-zero native zero, so the converse does not follow from (10).

## What the inverse recovers in the fivefold table

At a primitive compatible character the multiplicative transform of the original raw table is exactly $\Theta_f(\nu)\Theta_J(\nu)^4$. Consequently division by the first multiplier gives the original fourth power in every one of these character spaces. The loss in the primitive quotient at the connected place is bounded by (3); at a fixed external place the loss is zero past the threshold in (2). No smoothing, change of reference or omission of an Euler factor is made in this division. At a moving external prime the height of the inverse still includes the valuations at the primes allowed by (2). There is also a distinction between these finite primitive characters and the native logarithmic derivative at the augmentation point: an order-four zero there is compatible with (2) and (3). These results alone do not give infinitely many finite usual primary groups.


## 补证：原有理函数的两个普通系数与split-7移动jet

完整补证原稿见 [来源笔记](../notes/2026-12-09-two-ordinary-characteristic-p-coefficients-of-the-original-marked-rational-function-and-the-primitive-inverse.md)。以下保留全部证明正文。

# Two ordinary characteristic-p coefficients of the original marked rational function that detect a short primitive inverse

Use $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, $M=90$, and the original conductor-$90$ character $\chi$. In the marked differential $dz=dx/(2y_E)$ let $G=\frac16\sum_{C=b\Omega/M}\chi(b)Z(z+C)$ and $f=DG$. Fix a sufficiently large ordinary prime $p$ split in $K$ and its connected marking $\pi$. Write $k=(p-1)/6$. The following test uses the reduction of a fixed rational function and coefficient extractions through degree $4k-1$. It avoids a choice of ordinary period in the test. Its conclusion concerns the usual primary group of this original rank-two curve.

Put $w=x^{-1/2}$ with $w=z+\cdots$ and $t=w^6$. Let $\mathcal A$ be the original 648 marked torsion points, the representatives with $\chi=1$ modulo the six rotations. With $S_A=x(A)^3$ and $H_A=x(A)^2 y_E(A)$, set
$$
  g(t)=-t\sum_{A\in\mathcal A}\frac{H_A}{1-S_A t},\qquad
  g'(t)=-\sum_{A\in\mathcal A}\frac{H_A}{(1-S_A t)^2}.
 \tag{1}
$$
This is exactly $G(z)=g(t)$, with the original $G(0)=0$. Indeed the zeta addition formula gives the nonconstant term $(y_E(z)-y_E(C))/(x(z)-x(C))$ in addition to $Z(z)$, whose old character sum is zero. For $C=\epsilon A$ the weight is $\epsilon$. The $y_E(z)$ parts cancel under $\epsilon\mapsto-\epsilon$, and averaging the remaining terms gives $-H_A/(x(z)^3-S_A)$. All denominators in (1) have constant term one in good reduction.

Write $D(t)=(1+225t)^{-1/2}=\sum d_i t^i$, and work through degree $4k$ over the residue field. Define
$$
 H=\bar d_k,\qquad V^\circ(t)=
 \sum_{\substack{0\le i\le4k\\ i\ne k}}
       \frac{\bar d_i}{6i+1}t^i,\qquad
 Z(t)=V^\circ(t)-Ht^k\log Z(t),\quad Z(0)=1.                       \tag{2}
$$
The logarithm in (2) is the formal logarithm of a unit with constant term one, truncated in degrees at most $4k<p$. All its denominators are units. The factor $t^k$ makes this equation triangular and uniquely defines $Z$. Set
$$
       A_j=\frac1{jk}[t^{jk-1}]\,\bar g'(t) Z(t)^j,
                  \qquad 1\le j\le4.                                \tag{3}
$$
Then $A_1=A_2=0$. If $A_3$ or $A_4$ is nonzero, the usual group $\Sha(E/\mathbf Q)[p^\infty]$ is finite. More precisely the first nonzero $A_j$ in this range occurs at $j=d+1$, where $d$ is the order of the reduced Iwasawa series of the **first physical multiplier** on the tame branch $\omega_p^{-1}$. Thus (3) captures exactly the alternatives $d=2,3$; when all four vanish this reduction does not determine the characteristic-zero order.

## The additive germ of a multiplicative branch

Use integral ordinary multiplicative coordinates temporarily to identify measures. Let $\gamma=1+p$ and $\mathcal T=\mu_{p-1}\subset\mathbf Z_p^\times$. The units-only Amice germ of the actual $f$-measure reduces to $\bar f$ by the division formula
$$
       f(z)-\chi(\pi)^{-1}(\pi/\bar\pi)f([\pi]z).
$$
This uses the exact factors in [the primitive inverse calculation](../notes/2026-12-09-the-primitive-inverse-of-the-first-elliptic-multiplier-and-the-residue-primes-in-its-denominator.md). Let $\eta=\omega_p^{-1}$. The $\eta$-component of measures on the units is free of rank one over the measures on $1+p\mathbf Z_p$, with generator
$$
   e_\eta=(p-1)^{-1}\sum_{u\in\mathcal T}\eta(u)^{-1}\delta_u.
$$
The coefficient series $\Theta(Y)$ for this generator uses $Y=[\gamma]-1$. Its values on primitive finite characters are $\Theta_f(\nu)$ in the indicated convention. The original rank-two condition gives a zero of order at least two in this series at the inverse first-power character, with wild coordinate $\gamma^{-1}-1\in pW$. Here $W$ is the unramified coefficient ring of the chart. Equivalently it is the branch of $x$ times the original unit measure of $G$, whose zero is at the trivial character before that multiplication; this is the numerator in the [single native fourth-order criterion](../notes/2026-12-09-a-single-cyclotomic-fourier-coefficient-detecting-the-fourth-order-ordinary-condition-on-the-curve-with-coefficient-225.md). Translation by a member of $pW$ preserves integral formal expansions and takes that point to the origin. Consequently $Y^2\mid\bar\Theta$. More generally $d=\operatorname{ord}_Y\bar\Theta$ is at least the native characteristic-zero order $h_p$. Its finiteness follows from the private old poles in the primitive inverse calculation.

For any integral ordinate $y=w+O(w^2)$ on which $\mathcal T$ acts linearly, the additive transform of $e_\eta$ in the special fiber starts with a nonzero coefficient times $y^{p-2}$. In a multiplicative coordinate $T$ it is the sum of $(1+T)^u$ times $u/(p-1)$. Up to degree $p-2$ one may use the polynomial $\binom{u}{i}$ in $\mathbf F_p[u]$; all power sums vanish prior to $i=p-2$ and the top term then gives $1/(p-2)!$. Passing to $y$ preserves the order and a unit leading coefficient. In $y$ the operator $Y$ acts on germs by
$$
            B(y)\longmapsto B([\gamma]y)-B(y).
$$
On an ordinary elliptic curve $[p]y=h y^p+\cdots$ with $h\ne0$. The formal group law shows $[\gamma]y=y+h y^p+\cdots$. Applying $Y$ to a germ starting in degree $n$ with $p\nmid n$ moves the leading degree to $n+p-1$ and multiplies its leading coefficient by $nh$. If $p\mid n$ the increase is at least $p-1$. These statements apply to arbitrary series, so powers tending to infinity converge in the $y$-adic topology. In particular for $0\le i\le4$ the leading degree of $Y^i e_\eta$ is precisely $(i+1)(p-1)-1$, since all the preceding multipliers are prime to $p$. As $y$ is tame-linear, its projection onto this branch just takes the degrees congruent to $-1\bmod p-1$. It follows that the coefficients
$$
             [y^{j(p-1)-1}]\bar f,\qquad 1\le j\le4,                 \tag{4}
$$
are zero up to $j=d$ and nonzero at $j=d+1$ if that index occurs. This conclusion for the first nonzero coefficient is independent of the higher terms of the chosen tame-linear ordinate.

## An integral ordinary ordinate directly on the given Weierstrass model

We construct the coordinate needed to evaluate (4) with fixed algebraic coefficients. In $w$ the differential and its logarithm are
$$
  dz=D(w^6)\,dw,\qquad z(w)=\sum_{i\ge0}d_i\,w^{6i+1}/(6i+1).
$$
Write $z(T)=\sum_{n\ge1}b_n T^n/n$, with $b_1=1$. There is an integral change $w=\tau(y)$ with derivative one for which
$$
             z(\tau(y))=\sum_{a\ge0} b_{p^a}y^{p^a}/p^a.             \tag{5}
$$
One can obtain it using the formal group law of this elliptic curve without any comparison of complex and ordinary periods. In that group form the sum, for integers $n\ge1$ prime to $p$, of the formal curves
$$
    [\mu(n)/n]\left(\mathop{\sum\nolimits^{E}}_{\zeta^n=1}(\zeta y)\right).
$$
The rational multipliers here are in $\mathbf Z_p$; multiplication by $n$ is an integral automorphism of the formal group. The inner sum is invariant under permutation of the roots, descends to the unramified base, and begins in degree at least $n$, as is seen by applying $z$. Thus the infinite formal sum is coefficientwise defined and integral. Taking logarithms retains exactly the exponents which have no prime-to-$p$ divisor greater than one, by Möbius inversion. This proves (5). It is a strict change of formal coordinate. For every Teichmüller $u$, its right hand side scales by $u$ under $y\mapsto uy$, hence $[u]$ acts linearly in this coordinate. It is also equivariant under the six actual CM rotations, so $\tau^{-1}(w)/w$ is a series in $t=w^6$.

To the required degree the right hand side of (5) is $y+(d_k/p)y^p$: $p^2>4(p-1)+1$. Put $y=w Z_0(t)$ over the unramified integers. In the terms through $w^{4(p-1)+1}$ the unique denominator in $z(w)$ divisible by $p$ occurs at $w^p$. Indeed an exponent there is $1\bmod6$ and the next positive multiple of $p$ with that property is $7p$. The equation for the change of coordinate is therefore
$$
      Z_0=V^\circ_{\rm lift}-d_k t^k (Z_0^p-1)/p
                      \pmod {t^{4k+1}},
$$
using the same truncation and the unremoved rational coefficients for the lift of $V^\circ$. For a series with constant one, $(Z_0^p-1)/p\equiv\log Z_0\bmod p$ through degrees smaller than $p$. This follows by expanding $(1+D)^p$, whose coefficient of $D^i/p$ after division of the binomial coefficient reduces to $(-1)^{i-1}/i$ for $1\le i<p$. The degree-$p$ term is beyond the window. Thus the reduction of $Z_0$ is exactly (2). Ordinarity also gives $H\ne0$ here: $\binom{-1/2}{k}$ reduces to $\binom{(p-1)/2}{k}$, and $225$ is a unit.

The sixth power of the change of variable is $y^6=t Z_0(t)^6$. Lagrange inversion first over characteristic zero, then in the degrees $jk<p$, gives
$$
 [y^{j(p-1)}]\bar G
    =\frac1{jk}[t^{jk-1}]\,\bar g'(t)Z(t)^{-j(p-1)}=A_j.
$$
For the last equality $Z(t)^{pj}=1+O(t^p)$ in the residue field. Finally (5) gives $dz/dy=1+d_k y^{p-1}+\cdots$ up to the required degree. Since $dG/dy=f\,dz/dy$, writing $B_j$ for (4) gives
$$
        j(p-1)A_j=B_j+H B_{j-1},\qquad B_0=0.                        \tag{6}
$$
All four diagonal multipliers in (6) are units. Equations (4)–(6) prove the claimed identification with $d$ and the sufficient condition for finiteness. A nonzero value for infinitely many ordinary primes is still required.

If explicit algebraic extractions with no implicit series are desired, use a variable $v$ and put $V=V^\circ(t)$. The expression in (3) can use
$$
 Z^j=V^j+\sum_{a=1}^{j-1}\frac{j(-H t^k)^a}{a!}
  \left(\frac{d}{dv}\right)^{a-1}\!\bigl(v^{j-1}(\log v)^a\bigr)_{v=V}
                  \pmod{t^{jk}}.                                     \tag{7}
$$
This is formal inversion of $Z=V-Ht^k\log Z$ with respect to $-Ht^k$. The logarithms are expanded at $v=1$ and only degrees below $p$ occur. Formulas (1), (2) and (7) keep every one of the original 648 marks, the ordinary Hasse coefficient, and the one term removed from the elliptic logarithm.

## Joint detection of the moving jets on the split seven-division tower

There is a distinction between the two evaluations (3) at $O$ and their values after a conductor change. It can be quantified on the original elliptic curve. On the ordinary special fiber set
$$
       U_i(V)=[y^{i(p-1)}]\,\bar G(V+\tau(y)),\qquad 0\le i\le4 .
$$
These are rational functions: translate the fixed rational function in the group law over the function field and take its indicated regular local coefficient. In this normalization they are defined over $\mathbf F_p$ for a split $p$. Indeed the field of the original rational function is $K$ (equivalently use the arithmetic CM character on the whole marked orbit), the differential and the parameter in (5) are defined over the good base, and $K$ splits at $p$. Every $U_i$ is invariant under the six actual units. At any old pole of $G$ it has a pole of exact order $i(p-1)+1$: in two copies of the same local ordinate the group law begins with the sum of its two arguments and $\tau$ has derivative one. The coefficient of order $n$ in the translation of a unit times a simple pole has leading polar coefficient $(-1)^n$ times that unit. This follows also by expanding the reciprocal of the local parameter of $V+\tau(y)$: the order $n+1$ pole uses exactly $n$ copies of its linear term in $y$. The other terms have smaller polar order. Consequently every nonzero linear combination of the five $U_i$ has a pole, and its polar degree is at most $3888(4(p-1)+1)$, where $3888=6\cdot648$ counts the whole original grid of poles.

Fix either prime $\mathfrak l$ over seven, $P_e$ a generator of $E[\mathfrak l^e]$ in the special fiber, and any multiplicative character $\theta$ of exact conductor $7^e$ that is trivial on the six actual units. The five numbers
$$
         \sum_{a\in(\mathbf Z/7^e)^\times}\theta(a)\,U_i([a]P_e),
                 \qquad 0\le i\le4,                                  \tag{8}
$$
where the character is read in $\overline{\mathbf F}_p$, are linearly independent over $\mathbf F_p$ whenever
$$
        w_7=v_7(p^6-1),\qquad
       7^{e-2w_7}>3888(4(p-1)+1),\quad p>7.                          \tag{9}
$$
This includes both CM directions individually and uses the same prime $p$ as in (3).

For the proof take any nonzero $\mathbf F_p$-linear combination $U$ of the five functions. If (8) for $U$ vanishes, Frobenius to the sixth power, acting by a scalar on $E[\mathfrak l^e]$, propagates its vanishing to all twists of $\theta$ by characters of the quotient by $\mu_6(1+7^{e-w_7}\mathbf Z_7)$. The wild part of $\theta$ is primitive and $p^6$ generates $1+7^{w_7}\mathbf Z_7$. Fourier inversion on this quotient is permitted in characteristic $p$. The tame group at seven is exactly the image of $\mu_6$, and it acts trivially on every $U_i$. Setting $T=[7^{e-w_7}]P_e$ and $\zeta=\theta(1+7^{e-w_7})$, the resulting equation is
$$
        \sum_{b\bmod 7^{w_7}}\zeta^b U([s]P_e+[b]T)=0
                 \quad(s\equiv1\bmod 7^{w_7}).
$$
As a rational function of $[s]P_e$ the left side has a noncancelling pole: the $7$-power translates have disjoint copies of the old pole grid. Its polar degree is at most $7^{w_7}\cdot3888(4(p-1)+1)$, while the displayed coset contains $7^{e-w_7}$ distinct regular points. This contradicts (9). The same argument allows coefficients in $\mathbf F_{p^a}$ on replacing $w_7$ by $v_7(p^{6a}-1)$.


The first two of the five rows admit an instructive calibration in the same field. The invariant derivation satisfies $D^p=H D$: its $p$th power is again invariant, and $Dy=(1+Hy^{p-1}+\cdots)^{-1}$ gives $D^p y(O)=H$ by $(p-1)!=-1$. Since $z=y+O(y^p)$ at the identity, translation and the order $p-1$ Taylor coefficient give $U_1=-D^{p-1}\bar G$. The function $D^{p-1}\bar G-H\bar G$ is a $p$th power in the function field over the perfect residue field, by applying $D$. At an old pole of residue $r$ its leading term is $-r w^{-p}$. Every such $r$ lies in $\mathbf F_p$, since $p$ splits in $K$, and its $p$th root has precisely the same principal part as $-\bar G$. The two functions differ by a constant, which is zero by $G(O)=U_1(O)=0$. Therefore
$
                  U_1=\bar G^p-H\bar G.                              \tag{10}
$
In particular, if arithmetic Frobenius at $p$ acts by $b_p$ on $E[\mathfrak l^e]$, the ratio of the $i=1$ to the $i=0$ entry in (8) is exactly $\theta(b_p)^{-1}-H$. This is consistent with their independence over $\mathbf F_p$: the multiplier lies in the character field, and need not belong to its prime field. It also identifies explicitly a component of the moving nonvanishing already supplied by the old Frobenius action.

For comparison, the complete unweighted sum on the same exact-order sphere is the difference of the two full division sums on $E[\mathfrak l^e]$ and $E[\mathfrak l^{e-1}]$. For a generator $\lambda$ of $\mathfrak l$, the full sum of $G(z+T)$ on $E[\lambda^b]$ is $\lambda^b\chi(\lambda)^{-b}G([\lambda^b]z)$, using the shifted-zeta distribution and the entire old character. This identity has good reduction at $p$. Since $[\lambda^b]$ commutes with every tame scalar, the coefficient of $y^{i(p-1)}$ here depends only on the coefficients of $G$ in the same tame branch up to that degree. If $A_1,\ldots,A_4$ vanish, all the complete unweighted sums of the $U_i$ in this range therefore vanish, including $i=0$ because $G(O)=0$. The independent values (8) are genuine nontrivial one-sided character projections. A comparison preserving the fixed factor for $E_{225}$ would have to identify one of these projections with such a factor; the complete sphere sum itself has the different behavior just computed.


## 补证：全部原普通矩的固定3889维整旧函数迹

完整补证原稿见 [来源笔记](../notes/2026-12-09-the-integral-trace-of-the-original-ordinary-moments-in-a-fixed-space-of-old-elliptic-functions.md)。以下保留全部证明正文。

# The integral trace of the original ordinary moments in a fixed space of old elliptic functions

Let $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, $M=90$, and $G=\sum_B r_B Z(P+B)$, where $B=b\Omega/M$ is primitive and $r_B=\chi(b)/6$. There are 3888 nonzero residues; the poles are at $-B$. The curve, function and Néron differential have the normalization of [the ordinary two-coefficient test](../notes/2026-12-09-two-ordinary-characteristic-p-coefficients-of-the-original-marked-rational-function-and-the-primitive-inverse.md). In particular $G(O)=0$. Take a good ordinary prime $p>7$ and write $p=\pi\rho$, with $\rho=\bar\pi$ and $\pi$ the connected marking. In the statements on the full fixed old ray choose $\pi,\rho\equiv1\bmod M^2\mathcal O_K$; expansion of the fixed ray to include the old coefficient fields used below is permitted. This specifies a positive-density family of split primes by the ray class theorem. The differential scalars are the indicated CM elements themselves.

Let $n\ge2$, $N=p^n$, $H=E[\rho^n]=\langle Q\rangle$. At $\pi$ this is the étale direction. Fix $D\in E[M]$ nonzero and nonprimitive, for instance a nonzero two-division point. Its coset is disjoint from all the primitive poles of $G$. For any integral data $s(a)$ on $\mathbf Z/N$ there is a unique rational function $K_s^D$ with at most simple poles in $-D+H$ and
$$
                          K_s^D([a]Q)=s(a).
 \tag{1}
$$
The ordinary full trace to the quotient, identified by $[\rho^n]$ with $E$, is
$$
                     T_s(V)=\operatorname{Tr}_{[\rho^n]}(G K_s^D)(V).
 \tag{2}
$$
Every $T_s$ belongs to one space of dimension 3889, independent of $n,p$, with at most simple poles at the 3888 primitive old points and at $-D$. It has the exact value $T_s(O)=\sum_a s(a)G([a]Q)$.

For its arithmetic meaning choose the generator obtained from the original elliptic Fourier pairing, including the division by $M$ in the point of the opposite group. At every nonzero finite index $a$, the additive Fourier coefficient of $G$ at level $\pi^n$ is exactly $c\chi(\pi^n)^{-1}\rho^{-n}G([a]Q)$, with $c=\pm1$ from the full old Gauss sum; see [the native Fourier transposition](../notes/2026-12-09-the-denominator-at-the-opposite-ordinary-place-and-the-archimedean-size-of-the-native-fivefold-fourier-coefficient.md), (3) and the preceding distribution. Thus (2) reads the original unit measures for functions supported on the units. In particular at $n=2$, $s_j(a)=\mathbf 1_{p\nmid a}\binom{t_n(a)}j$, $0\le j\le3$, with $t_n(a)$ the exponent of the principal component in base $1+p$ modulo $p^{n-1}$, gives the first four coefficients of the mod-$p$ trivial-tame branch of $G$, up to that common unit. Multiplication of the measure by $x$ transfers it to the branch of $DG$ at the inverse character; its wild change of variable reduces to the identity. These are the same native zero tests as in the cited two-coefficient calculation.

## The two-pole kernel and integral elliptic interpolation

The following construction works at $\pi$ before imposing the full old ray. The function
$$
       L_Q(P)=Z(P+D+Q)-Z(P+D)-Z(Q)
$$
is the algebraic chord expression $(y_E(P+D)-y_E(Q))/(x(P+D)-x(Q))$. Its poles at $-D-Q$ and $-D$ have residues $+1,-1$, respectively. In the following group sum the $Q$-translates telescope, giving a constant $C=\sum_{a\bmod N}L_Q(P+[a]Q)$; over the complex lattice it is $-NZ(Q)$. The constant is an algebraic integer locally at $\pi$ by evaluating away from the two pole orbits in good reduction. In fact it is a unit.

Here is a proof of the last assertion which also applies to every depth. The $N$ points of $H$ remain distinct in the special fiber at $\pi$. If the reduction of $C$ were zero, additive Hilbert 90 for the cyclic separable function-field extension defined by the translations would give $\bar L_Q=B(P+Q)-B(P)$ for a rational function $B$ there. Use residues with respect to the invariant differential. Off the orbit of $-D$, the residues of $B$ must be constant along each orbit. On the orbit of $-D$ the two neighboring differences $+1,-1$ force a common residue at $N-1$ points and a residue differing by a unit at the remaining point. Since $N=0$ in the residue field, the sum of all residues of $B\,dz$ is then $+1$ or $-1$, violating the residue theorem. This argument allows higher poles of $B$ and shows directly that the normalized weight is integral.

The $N$-tuple $C^{-1}L_Q([a]Q)$ is integral and has augmentation one. In the group ring of the cyclic $p$-group over the local integers at $\pi$ it is invertible, since the augmentation ideal is nilpotent after reduction. Thus there are unique integral $c_b$ such that
$$
   K_s^D(P)=C^{-1}\sum_b c_b L_Q(P+[b]Q)
$$
interpolates (1); the harmless reversal of the argument in the group convolution preserves invertibility. Riemann--Roch gives the same uniqueness globally. The degree-$N$ pole divisor minus the degree-$N$ interpolation divisor has class $-ND\ne O$. On the elliptic curve its space of sections is zero. All assertions descend with their marked torsion data.

For explicit formulas use the completed Kronecker function
$$
 \Psi_A(P)=\exp(-P\bar A/A_\Lambda)
                 \frac{\sigma(P+A)}{\sigma(P)\sigma(A)}.
$$
For the cardinal data $s=\mathbf 1_{\{0\}}$ the interpolation function is
$$
      K_{0,n}^{D}(P)=\rho^{-n}
       \frac{\Psi_{[N]D}(P)}
            {\Psi_{[\rho^n]D}([\rho^n]P)} .                          \tag{3}
$$
The flat characters of numerator and denominator agree: pulling the latter character back by $\rho^n$ multiplies its parameter by $\bar\rho^n$, giving $ND$. Its divisor is
$$
 H-[O]+[-ND]-[-D+H],
$$
where $H$ and its translate here denote sums over their points. Its value at $O$ is one by the two simple pole residues. This proves (3), including any cancellation of entries of the divisor, with no period in the rational function. In general
$$
                    K_s^D(P)=\sum_b s(b)K_{0,n}^{D}(P-[b]Q).
 \tag{4}
$$
On the full ray the numerator and denominator of (3) use the same flat parameter $D$. In particular the cardinal functions multiply in the tower:
$K_{0,n+m}^{D}(P)=K_{0,n}^{D}(P)K_{0,m}^{D}([\rho^n]P)$. This is an equality of rational functions with their specified value at the origin.

The two families of poles in (2) can be read directly. At the image of $-B$ the residue is $\rho^n r_B K_s^D(-B)$, the factor $\rho^n$ coming from the invariant differential under the quotient. At the image of $-D$ the residue is
$$
          \rho^n C^{-1}\sum_{a\bmod N}
                         (c_{a-1}-c_a)G(-D-[a]Q).
 \tag{5}
$$
Indeed the parenthesis is $C$ times the residue of $K_s^D$ there. No pole from $G$ coincides with this orbit. The full residue sum is zero. Formula (5) includes the possible cancellation of this whole extra pole.

## All the coefficients, the bottom old line, and Galois

On the full old ray there is an explicit formula stronger than the two pole bounds. For the datum supported at $b$, write $T_b=T_{\mathbf1_{\{b\}}}$. At a fixed nonzero $b$ choose a lift of $Q$ whose $\rho^n$ multiple lies in $M\Lambda$; this is possible because $M$ is invertible on $H$. Then
$$
 T_b(V)= G([b]Q)+
      \sum_B r_B\,\Psi_D(-B-[b]Q)
                        \frac{\Psi_D(V+B)}{\Psi_D(V)} .              \tag{6}
$$
The same formula holds at $b=0$. To check it, multiply by $\Psi_D(V)$. By (3) the numerator on the left is $\rho^{-n}$ times the trace of $G(P)\Psi_D(P-[b]Q)$ as a meromorphic section of the corresponding flat line. At $V=-B$ it has residue $r_B\Psi_D(-B-[b]Q)$; the old arguments differ by periods in $M\Lambda$ on this ray. At $V=O$ the other residue is $G([b]Q)$. The sum on the right times $\Psi_D(V)$ has these same principal parts. There is no nonzero holomorphic section of the nontrivial degree-zero line with parameter $D$. This proves equality. Equivalently the residues can be compared after trivializing the line on multiplication by $M$. The functions of the moving point which supply the coefficients in (6) are genuine algebraic functions of $Z$ on writing $[b]Q=[M]Z$. In particular $\Psi_D(-B-MZ)$ is single valued in $Z$, is smooth at $O$, and is integral there away from a fixed finite old set. The displayed normalization of its flat frame at the old point may be taken in the chosen fixed algebraic old field: equivalently use its ratio to $\Psi_D(-B)$, and absorb this nonzero constant in the fixed meromorphic section. The ratio has fixed torsion divisor and value one at $O$. This gives good integral marked bases after excluding finitely many old primes. Here $B$ is primitive and $D$ is not, so the denominator is nonzero.

If $s_0=\mathbf1_{p\nmid a}$, the whole section in (2) satisfies the characteristic-zero equality
$$
                         T_{s_0}=(\rho^n-\rho^{n-1})G .              \tag{7}
$$
For the complementary indicator $p\mid a$, (1) is constant on translates of $E[\rho^{n-1}]$. Its interpolation function is the pullback under $[\rho^{n-1}]$ of the single zero-cardinal function of degree $p$ with old pole parameter $[\rho^{n-1}]D$. Its value at every primitive $-B$ is $\rho^{-1}$ by (3): the two Kronecker values have identical old arguments and the periods discarded in moving the arguments lie in $M\Lambda$. Consequently $K_{s_0}^D(-B)=1-\rho^{-1}$. The residues at $-B$ in (7) agree; their sum is zero so the extra simple pole in (5) is absent. The remaining constant is zero since the unweighted sums of $G$ on both full division groups are zero at the origin by the original $G$ distribution and $G(O)=0$. The factor in (7) is a unit at $\pi$. Indeed a nonunit $\rho-1$ there would give $a_p\equiv1\bmod p$, so $a_p=1$ for large $p$ by Hasse. But the nonzero rational three-division point $(0,15)$ survives in $E(\mathbf F_p)$, whereas $a_p=1$ would give this group order $p$. Thus every one of the 3888 native residues in the bottom row is a unit.

For an automorphism fixing the old data and sending $Q$ to $[r]Q$, uniqueness in (1) transports $s(a)$ to $s(r^{-1}a)$. With the standard representatives $0\le t_n<p^{n-1}$, for $j<p$ this sends $T_{s_j}$ modulo $p^{n-1}$ in the integral interpolation model at $\pi$ to
$$
                   \sum_{i=0}^{j}\binom{-t_n(r)}{j-i}T_{s_i}.        \tag{8}
$$
This uses the binomial identity and the fact that $j!$ is a unit: changing an exponent by $p^{n-1}$ does not change this congruence. At $O$, if the lower coefficients vanish in the residue field, the next one is fixed by this Galois action. Equation (7) shows why that inference does not apply to the complete section in (8): its bottom term is the nonzero old function $G$.

## The connected place on the other side and the boundary of a lifted logarithm

At the conjugate marking $\rho$ the same $Q$ is connected. We give an estimate for all coefficients of (6), including its constant term. For each fixed $j\le3$ there is a constant $c_p$ independent of $n$ such that, in a fixed integral old frame,
$$
                    v_\rho(T_{s_j})\ge n-1-c_p.                     \tag{9}
$$
Here this notation means coefficientwise divisibility by the indicated power, with valuations normalized by $v_\rho(p)=1$. This estimate does not assume any vanishing of the associated primary group.

It suffices by (6) to sum $s_j(a)F([a]Q')$ for finitely many genuine fixed old germs $F$ integral in a connected ordinary coordinate, with $Q'=Q$ or its inverse image under $M$ in the same division group. Each such germ is an integral additive Amice transform, so it suffices to bound the scalar sums with $F([a]Q')$ replaced by $\zeta^{ax}$, $\zeta$ of order $p^n$, uniformly in $x\in\mathbf Z_p$. One may use the analytic weight $\binom{\log_p\langle a\rangle/\log_p(1+p)}{j}$; for integral representatives of $a$ it differs from the chosen finite weight by a multiple of $p^{n-1}$. Write $a=a_0+pt$ on each unit residue class modulo $p$, $0\le t<p^{n-1}$. The analytic weight as a function of $t$ has ordinary power-series coefficients of valuation at least $k-O_j(1+\log_p(k+1))$ in degree $k$. Indeed its logarithm part is a constant in $\mathbf Z_p$ plus the series of $\log(1+pt/a_0)/\log(1+p)$. Taking at most $j$ products gives the bound from $v_p(r)\le\log_p r$ for the positive indices $r$ in each product. The same bound, with an enlarged constant, holds for its coefficients in $\binom{t}{k}$, by expressing each $t^r$ as an integral linear combination of the falling factorials of order at most $r$.

For $L=p^{n-1}$ and $X^L=1$, the transform of $\binom{t}{k}$ over $0\le t<L$ is the coefficient of $z^k$ in
$$
               \frac{1-(X(1+z))^L}{1-X(1+z)}.
$$
At $X=1$ the coefficient is $\binom{L}{k+1}$. Otherwise $v_p(1-X)\le1/(p-1)$ and the nonconstant binomial coefficients of the numerator have valuation at least $n-1-v_p(i)$ in degree $i$. The resulting lower bound is $n-1-\lfloor\log_p(k+1)\rfloor-(k+1)/(p-1)$. Coefficients with $k\ge L$ of the original transform are zero. The decay of the analytic coefficients just proved absorbs these losses, uniformly in $x,n$. Integrating against the bounded Amice measures proves (9). In particular $\rho^{1-n}T_{s_j}$ is bounded at the connected place on the other side, while the bottom of its Galois filtration is $(\rho-1)G$.

There is a precise boundary contribution at this scale. Choose an inertia automorphism at $\rho$ acting by $1+p$ on the connected group and fixing the old field, which is possible away from the fixed old set by ordinary CM reciprocity. Write $s_1=\mathbf1_U t_n$ and let $s_{\rm bd}$ be the indicator of the $p-1$ Teichmüller representatives in $(\mathbf Z/p^n)^\times$. The standard representatives of the discrete logarithm give the exact identity
$$
       (\sigma-1)\bigl(\rho^{1-n}T_{s_1}\bigr)
               =-(\rho-1)G+\pi^{n-1}T_{s_{\rm bd}} .                \tag{10}
$$
Indeed subtracting one from the exponent wraps to $p^{n-1}-1$ exactly at exponent zero. At $\rho$, every one of the $p-1$ points $[a]Q$ in this boundary reduces to $O$. Formula (6), with its integral fixed flat frames, therefore reduces each $T_a$ there to $T_0$ for the cardinal datum at zero. As a whole function this cardinal $T_0$ equals $G$ on the old ray: (3) gives $K_{0,n}^D(-B)=\rho^{-n}$, so its old residues agree with those of $G$ and its value at $O$ is $G(O)$. Thus the right side of (10), which is integral, has reduction
$$
                               (1-\bar\pi_{\rm red}^{\,n-1})\bar G,  \tag{11}
$$
where $\bar\pi_{\rm red}$ denotes the image of the **unit $\pi$ at $\rho$**. In particular whenever this coefficient is nonzero the normalized section on the left before applying $\sigma-1$ cannot be integral: inertia acts trivially on the residue field of any integral coefficient. This illustrates the difference between boundedness (9) and integral descent. Even when (11) vanishes, the finite expression in (10) remains the correct boundary term. A logarithm cocycle in a characteristic-zero limit would require control of this term beyond the displayed reduction.

The evaluation at the origin in (2) is a specified linear functional on the fixed old space. Its vanishing in the native moment test can coexist with the nonzero bottom section in (7), since $G(O)=0$. Neither the unit bottom residues nor the unconditioned connected bound alone give a nonzero value of that functional at infinitely many primes.


## 补证：Higher integral Galois differences of the original function in the opposite division tower

完整补证原稿见 [来源笔记](../notes/2026-12-09-higher-integral-galois-differences-of-a-fixed-elliptic-function-in-the-opposite-division-tower.md)。以下保留全部证明正文。

# Higher integral Galois differences of a fixed elliptic function in the opposite division tower

Let $E/\mathbf Q$ be $y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, $M=90$, and use the invariant differential $dx/(2y)$. In the purely imaginary period marking write $B_b=b\Omega/M$ on $E$. The function throughout is the original rational function
$$
 G(P)=\frac16\sum_{b\in(\mathcal O_K/M)^\times}\chi(b) Z(P+B_b),
 \qquad Z(z)=\zeta(z)-\bar z/A_\Lambda ,
 \qquad G(O)=0.
$$
The full character $\chi$, additive Fourier sign and choice of period are those of [the old Fourier transposition](../notes/2026-12-09-the-denominator-at-the-opposite-ordinary-place-and-the-archimedean-size-of-the-native-fivefold-fourier-coefficient.md), (3). In particular the additive transform reproduces this same $G$ with a fixed sign. Use a fixed number field $F$ containing the old marks and coefficients, for example the full old CM division field over $K$ enlarged at a fixed old level if necessary. We take an old division field, Galois over $\mathbf Q$. Let $S$ be a fixed finite set of its finite places containing the bad reductions, the divisors of $M$ and any denominators of the fixed model and old residues.

Take a sufficiently large good split prime $p=\pi\rho$ with $\rho=\bar\pi$, $\pi,\rho\equiv1\bmod M^2\mathcal O_K$, splitting completely in $F/K$ at both markings. Additional fixed old ray conditions thus give a positive-density set. We exclude the primes below $S$. In particular the scalar $\rho$ is a unit at the place marked by $\pi$ and a uniformizer at the other place. The unit $\pi$ at $\rho$ has $\pi-1$ a unit there. Indeed otherwise $a_p$ is $1\bmod p$ and for sufficiently large $p$ Hasse's bound gives $a_p=1$. This is incompatible with the nonzero rational three-division point $(0,15)$ in a group of order $p$.

Choose a primitive compatible sequence $Q_n\in E[\rho^n]$ with $[\rho]Q_{n+1}=Q_n$. For definiteness use the generator dual under the original split pairing to the connected multiplicative coordinate at $\pi$, including the inverse of $M$ on the opposite group. Compatibility follows from
$$
 e^{\pi^n}([p]P,[\rho]Q)=e^{\pi^{n+1}}(P,Q)^p.
$$
Changing the compatible generator reindexes the unit group everywhere. In this marking $E[\rho^\infty]$ is étale at $\pi$ and connected at $\rho$. Over $F$ the Galois image on $E[\rho^n]$ is $(\mathbf Z/p^n)^\times$. Already inertia at a chosen place over $\rho$ has this image by good ordinary CM and the height-one formal character, or by local CM reciprocity for this unramified old field. Write $\mathcal U=\mu_{p-1}\subset\mathbf Z_p^\times$ and set
$$
 L_n=F(E[\rho^n])^{\mathcal U},\quad
 l=p^{\,n-1},\quad
 \Gamma_n=\operatorname{Gal}(L_n/F)=\langle \sigma\rangle,\quad
 \gamma=1+p,\quad \Delta=\sigma-1 .
$$
Here $\sigma$ is induced by $Q_n\mapsto[\gamma]Q_n$. Define the element of this particular cyclic field
$$
                  A_n=\sum_{u\in\mathcal U}G([u]Q_n).
 \tag{1}
$$
We use $\mathcal O_{L_n,S}$ for the ring of integers with the places over $S$ inverted.

Let $\Theta_\pi(X)$ be the original unit measure of $G$ on the trivial tame character, pushed to the principal units and written using $X=[\gamma]$. The origin of its augmentation expansion is $X=1$. Use the entire tame sum in the finite coefficients; an alternative probability normalization multiplies all of $\Theta_\pi$ by a unit. Write
$$
                  h_p=\operatorname{ord}_{X=1}\Theta_\pi(X).
$$
This is the characteristic-zero order before the first-power translation that changes $G$ to $DG$. The original rank-two input gives $h_p\ge2$. Infinitude of the usual $p$-primary group implies $h_p\ge4$, as in [the native fourth-order criterion](../notes/2026-12-09-a-single-cyclotomic-fourier-coefficient-detecting-the-fourth-order-ordinary-condition-on-the-curve-with-coefficient-225.md). Conjugation preserves this order at the other marking. Indeed the residues of $G$ transform by a common sign under complex conjugation: $B_b$ goes to $B_{-\bar b}$ and $\overline{\chi(b)}=\chi(\bar b)$. The constant is fixed by $G(O)=0$. An old Galois scalar acting by $b\mapsto a b$ likewise changes all residues by a common old unit. A change of generator in the multiplicative chart acts on the trivial tame group ring by translation by a group element, a unit. These checks give the same order at all the places used below.

For every fixed integer $k\ge1$ we prove the equivalence
$$
 h_p\ge k\quad\Longleftrightarrow\quad
       A_n\in\Delta^k\mathcal O_{L_n,S}\quad\hbox{for every }n .
 \tag{2}
$$
There is a stronger statement about the choice of the primitive. Write $B_{k,n}$ for the unique element of $L_n$ of total trace zero satisfying $\Delta^k B_{k,n}=A_n$. Then
$$
 \operatorname{Tr}_{L_{n+1}/L_n} B_{k,n+1}=\rho B_{k,n},\qquad
 h_p\ge k+1\ \Longrightarrow\ B_{k,n}\in\mathcal O_{L_n,S}
                       \quad\hbox{for every }n.                    \tag{3}
$$
When $h_p=k$, the canonical primitive is still integral at the connected place $\rho$, but its denominator at the étale place $\pi$ has an exact slope. With $m_k=[(X-1)^k]\Theta_\pi(X)$ we have at each chosen marked embedding, for $n-1>v_\pi(m_k)$,
$$
                       v_\pi(B_{k,n})=v_\pi(m_k)-(n-1).
 \tag{4}
$$
In particular the primes with $h_p\ge4$ give three canonical integral coherent primitives of the original $A_n$, as well as the fourth integral preimage of (2). At the first nonvanishing order, the difference between an arbitrary integral preimage and the trace-zero one matters.

## The original numbers and the rational inverse

At good places outside $S$ the poles of $G$ are the nonzero old primitive marks. At every evaluation in (1), its reduction cannot coincide with one of these marks: a point killed by $p^n$ cannot become a nonzero point of order dividing $M$ there. The old marks remain disjoint. Thus $A_n\in\mathcal O_{L_n,S}$. For fixed $p$, the absolute logarithmic heights $h(A_n)$ are bounded independently of $n$. In fact the fixed rational map $G:E\to\mathbf P^1$ has bounded height on torsion; this follows from the bounded difference between a symmetric ample height and its canonical height and the height upper bound for a fixed rational map on a projective curve. Apply the height inequality for a sum of $p-1$ algebraic numbers. The assertion allows a bound depending on $p$.

The full old distribution is
$$
               \sum_{T\in E[\rho]}G(P+T)=\rho G([\rho]P).
 \tag{5}
$$
For $Z$ itself the poles and the antiholomorphic linear term agree on both sides, and oddness fixes the constant. Summing with the original weights gives (5), since $\rho$ fixes the old labels. Consecutive unit lifts of $[a]Q_n$ in (1) exhaust its $\rho$-fiber. Consequently $\operatorname{Tr}_{L_{n+1}/L_n}A_{n+1}=\rho A_n$. The total trace of $A_n$ is $(\rho^n-\rho^{n-1})G(O)=0$, by subtracting the nonprimitive subgroup from the full division sum. In characteristic zero the cyclic difference $\Delta$ is invertible on the trace-zero part of $L_n$. This constructs $B_{k,n}$ without choosing any embedding or additive constant. Taking relative traces and using uniqueness proves the first identity of (3).

At a place outside $S$ of residue characteristic different from $p$, the group order $l$ is a unit. The augmentation-zero projector and the inverse of $\Delta$ on its image preserve the integral lattice: one can use $l^{-1}\sum_{t=0}^{l-1} t\,\sigma^t$, whose product with $\Delta$ is $1-l^{-1}\sum\sigma^t$. Thus $B_{k,n}$ is integral at all these places, unconditionally.

## The étale marked place and its exact denominator

Let $W$ be a complete unramified coefficient ring at $\pi$ containing the Igusa frame; it is harmless to take the completed maximal unramified integers. At this place the cyclic field $L_n$ is unramified, possibly split locally. After extending the semilocal integers to $W$, the $l$ conjugate coordinates form $W^l$. The finite additive Fourier comparison with the canonical dual marking says exactly
$$
          \Theta_\pi(X)\bmod(X^l-1)
              = c\rho^{-n}\sum_{t=0}^{l-1}\sigma^t A_n\,X^t ,
                     \qquad c=\pm1.                                \tag{6}
$$
Indeed the coefficient of an individual nonzero additive residue $a\bmod p^n$ before the tame sum is $c\chi(\pi^n)^{-1}\rho^{-n}G([a]Q_n)$. The fixed ray makes $\chi(\pi^n)=1$. Grouping precisely $a=u\gamma^t$ gives (6); this also explains the omission of nonunits. The pushforward relation across levels follows from (5).

In the vector polynomial $\sum_t\sigma^t b\,X^t$, applying $\Delta$ to $b$ multiplies the polynomial by $X^{-1}-1$. If $h_p\ge k$, the bounded integral series
$$
               U_k(X)=\Theta_\pi(X)/(X^{-1}-1)^k
$$
therefore supplies an integral preimage in $W^l$ after multiplying the finite coefficients by $c^{-1}\rho^n$. If an equality in the finite semilocal module with right side in its base field has an integral solution over $W$, it has one locally before extension: the obstruction is its class in the cokernel of the integral linear map, and $W$ is faithfully flat over the old unramified valuation ring. This proves the required local integral image for (2).

Subtracting the common mean gives the actual rational inverse, by the same trace-zero uniqueness as above. More explicitly, let $u_{t,n}$ be the finite coefficients of $U_k$; they are all integral. In the chosen embeddings
$$
             \sigma^t B_{k,n}
                =c^{-1}\rho^n\left(u_{t,n}-U_k(1)/l\right).
 \tag{7}
$$
If $h_p\ge k+1$ the mean is zero. If $h_p=k$ it equals $(-1)^k m_k/l$. This proves (4) since $\rho$ is a unit at $\pi$ and a negative valuation cannot cancel an integral coefficient.

Conversely, an integral preimage as in (2) gives divisibility of (6) by $(X-1)^k$ in every finite integral cyclic group ring. Put $Y=X-1$. Modulo $Y^k$, the coefficients of $(1+Y)^l-1$ are in $p^{n-1-C_k}W$ for a constant $C_k$ independent of $n$, by $\binom li=(l/i)\binom{l-1}{i-1}$. Thus all coefficients of degrees below $k$ of the fixed $\Theta_\pi(1+Y)$ must vanish in characteristic zero. Even an unbounded subsequence of depths suffices in this direction.

## The connected marking and descent of the analytic primitive

Work now at $\rho$. We give the argument for any fixed $k$ with $h_p\ge k$. On the connected formal group write
$$
   H(P)=\sum_{u\in\mathcal U}G([u]P),\qquad
   H_U(P)=H(P)-\pi^{-1}H([\rho]P).
 \tag{8}
$$
In a height-one Igusa coordinate these are bounded integral power series over the complete unramified integers. The formula for $H_U$ is the restriction of the Amice measure to units. Indeed projecting to the nonunits is the average over the connected $p$-division translations, which gives $\rho/p=\pi^{-1}$ by (5). The formula extends from the individual rational $G$ to the tame sum since the automorphisms $[u]$ commute with this average. The average over the finite Teichmüller group here uses its full $p-1$ elements. In particular it agrees with (1) on the chosen connected division points.

Let $\delta_\gamma F(P)=F([\gamma]P)-F(P)$ on integral formal germs. On the unit measure this is the cyclic Iwasawa difference. The tame-invariant unit measures form a free module of rank one over the measures on the principal units, because multiplication decomposes $\mathbf Z_p^\times$ into the product of its tame and principal groups. Thus $h_p\ge k$ at this marking gives bounded tame-invariant unit-supported Amice germs $J_i$, $0\le i\le k$, with $J_0=H_U$ and $\delta_\gamma J_i=J_{i-1}$. These are identities of integral germs. Their mass $J_i(O)$ is zero for $i<h_p$, and it can be nonzero for $i=h_p$.

The nonunit part must be restored before evaluation on (1). For any such $J$ define
$$
 \mathcal E(J)(P)=\frac{J(O)}{1-\pi^{-1}}+
       \sum_{a\ge0}\pi^{-a}\big(J([\rho]^aP)-J(O)\big).
 \tag{9}
$$
This converges integrally in the formal $(p,T)$-adic topology, where $T$ is any integral parameter. The power series $[\rho](T)$ has constant zero and linear coefficient divisible by $p$. Iteration therefore takes the ideal $(T)$ into successively higher powers of $(p,T)$. The constants in (9) are integral by the unit condition on $\pi-1$. The resulting bounded germ solves
$$
       (1-\pi^{-1}[\rho]^*)\mathcal E(J)=J .
$$
The solution is unique among integral formal germs by first comparing the constant and then iterating on zero-constant series. The construction commutes with $[\gamma]^*$ and with all tame rotations.

Put $K_i=\mathcal E(J_i)$. Then $K_0=H$, $\delta_\gamma K_i=K_{i-1}$ and $K_i(O)=J_i(O)/(1-\pi^{-1})$. There is a complete trace formula, including when the last constant is nonzero:
$$
              \sum_{D\in E[\rho]}K_i(P+D)=\rho K_i([\rho]P).
 \tag{10}
$$
Indeed the trace of the unit-supported $J_i$ is zero in an additive multiplicative coordinate, since the $p$ translates give the sum of a nontrivial $p$th-root character on every unit. The $[\rho]^*K_i$ term on the right of the defining equation for $K_i$ has $p$ identical translates. This proves (10) inside the open formal group, where all the substitutions converge.

The value $K_k(Q_n)$ belongs to the integers of the connected division field composed with the complete unramified coefficient field. The local Galois generator $\sigma$ acts on this compositum as $\gamma$ on the connected torsion and trivially on the unramified coefficients. All $K_i$ are tame invariant. Hence
$$
             \Delta^k K_k(Q_n)=A_n
$$
in the unramified scalar extension of the wild field. The following computation identifies the trace-zero element in the *actual finite field*. The sum of all the wild conjugates of $K_k(Q_n)$ is $(p-1)^{-1}$ times the sum over all the units. Subtracting the nonprimitive subgroup in (10) gives
$$
 \frac1l\sum_{t=0}^{l-1}K_k([\gamma]^tQ_n)
     =\frac{\rho-1}{p-1}\,\pi^{\,1-n} K_k(O).                       \tag{11}
$$
This lies in the unramified integer ring because $\pi$ is the unit at this marking. Subtract (11) from $K_k(Q_n)$. The result is integral and has the prescribed difference and total trace zero. After base change the trace-zero solution is still unique in characteristic zero, as $\sigma$ has order $l$ and the averaging projector still exists. The result is consequently exactly the image of the algebraic number $B_{k,n}$. The wild local extension is totally ramified and its base change to the complete unramified integers is integral (a uniformizer still has its Eisenstein equation). Equivalently any element of the original local field with an integral image has nonnegative valuation. This proves that $B_{k,n}$ itself is integral at $\rho$. The individual formal coefficients of $J_i$ and $K_i$ were never required to be algebraic numbers.

When $i<h_p$, (11) vanishes and $B_{i,n}=K_i(Q_n)$ at the connected marking. This yields explicit formulas for the finite ordinary moments, including their boundary. Let $s_j(a)=\mathbf1_{a\ {\rm unit}}\binom{t_n(a)}j$, using the actual representatives $0\le t_n(a)<l$ of the principal exponent. Set
$$
 W_{j,n}=\frac1l\sum_{a\bmod p^n}s_j(a)G([a]Q_n).
$$
When $h_p\ge4$, summation by parts on the circle gives the exact evaluations
$$
 \begin{aligned}
 W_{1,n}&=B_{1,n},\\
 W_{2,n}&=(l-3)B_{1,n}/2-B_{2,n},\\
 W_{3,n}&=(l^2-6l+11)B_{1,n}/6+(5-l)B_{2,n}/2+B_{3,n}.
 \end{aligned}                                                       \tag{12}
$$
For detail, writing $\mathscr M_j(F)=l^{-1}\sum_{t=0}^{l-1}\binom tj F([\gamma]^tQ_n)$, the boundary on moving one difference off $F$ is
$$
 \mathscr M_j(\delta_\gamma F)=
    \frac{\binom{l-1}j-\binom{-1}j}{l}F(Q_n)
      -\sum_{i=0}^{j-1}(-1)^{j-1-i}\mathscr M_i(F).
$$
Apply this successively to $K_i$, using $\mathscr M_0(K_i)=0$ for $1\le i\le3$. This proves (12). It is precisely the evaluation at $O$ of the original moment sums in [the fixed integral trace space](../notes/2026-12-09-the-integral-trace-of-the-original-ordinary-moments-in-a-fixed-space-of-old-elliptic-functions.md), after dividing their unnormalized values by $l$. The comparisons at both markings now show that these three actual algebraic numbers are $S$-integers. The entire trace functions in that earlier comparison have additional old residues and a boundary which can fail integrality. Equation (12) concerns the original evaluation functional.

Finally the local image conditions combine globally. The cokernel of $\Delta^k$ on $\mathcal O_{L_n,S}$ is a finite-type module over $\mathcal O_{F,S}$. A given element represents zero if its image does so after localization at all maximal ideals. Indeed any nonzero class has a proper annihilator contained in a maximal ideal; completion at each such prime is faithfully flat over the corresponding local ring. We proved local integral solvability at $\pi$, at $\rho$, and away from $Sp$, also for each conjugate old marking. This proves the forward direction of (2). Equation (7) and the connected integrality of the canonical inverse complete (3) and (4). The same computations show that, if $h_p\ge k$, integrality of $B_{k,n}$ at all depths is equivalent to $h_p\ge k+1$.

The original numbers (1) are nonzero at all sufficiently deep levels for fixed $p$. The primitive inverse calculation proves that the reduced first physical multiplier on the compatible inverse tame branch is nonzero. Multiplication by the unit variable on unit measures and its inverse are integral and transport this statement to the reduced trivial-tame $G$ branch. Its additive Amice transform $H_U$ therefore has nonzero reduction. Equation (8) then forces the reduction of $H$ to be nonzero. If its first nonzero residual coefficient has index $v$, a primitive connected parameter of exact order $p^n$ has valuation $1/\varphi(p^n)$. For large $n$ the term of index $v$ strictly dominates the earlier terms with coefficients divisible by $p$ and the higher integral ones. This proves the assertion with $v_\rho(A_n)=v/\varphi(p^n)$, in a strict or unit-linear-term ordinary parameter.

The new global divisibility condition involves the true traces of a single rational function on the fixed rank-two curve, together with the exact unnormalized transition $\rho$ in (3). Bounded torsion height and nonvanishing of these inputs alone do not bound the number of times the difference is integrally invertible. To conclude finiteness of the usual primary group at infinitely many study primes still requires a failure of the fourth difference condition, or of its implied lower canonical integrality, on infinitely many of the prime towers.


## 补证：The original integral Galois difference on simultaneous opposite division towers

完整补证原稿见 [来源笔记](../notes/2026-12-09-the-diagonal-integral-galois-difference-on-simultaneous-opposite-ordinary-division-towers.md)。以下保留全部证明正文。

# The diagonal integral Galois difference on simultaneous opposite ordinary division towers

Let $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, and let $G=\frac16\sum_b\chi(b)Z(P+b\Omega/90)$ be the original fixed elliptic function. Retain the fixed old field $F$, exceptional finite set $S$, marked invariant differential and full old ray of [the single-prime Galois difference theorem](../notes/2026-12-09-higher-integral-galois-differences-of-a-fixed-elliptic-function-in-the-opposite-division-tower.md). We give a simultaneous version in the actual division fields. The first function and its parameter on $E$ are the same at every modulus.

Fix a nonempty finite set of distinct sufficiently large study primes
$$
              p_i=\pi_i\rho_i,\qquad \rho_i=\bar\pi_i
$$
on this ray; in particular $\pi_i,\rho_i\equiv1\bmod 90^2\mathcal O_K$, and the old field splits at the chosen markings. Let $h_i$ denote the order of the trivial tame unit measure of $G$ at $\pi_i$ at its augmentation, exactly as in the single-prime theorem. Take $n_i\ge1$, and put $l_i=p_i^{n_i-1}$. For each $i$ fix primitive single-tower generators $Q_{i,n}$ in the complete opposite direction $E[\rho_i^n]$ with $[\rho_i]Q_{i,n+1}=Q_{i,n}$. Write
$$
 \lambda=\prod_i\rho_i^{n_i},\quad
 Q_{\mathbf n}=\sum_i[(\lambda/\rho_i^{n_i})^{-1}]Q_{i,n_i}.
 \tag{1}
$$
Each inverse is taken on the indicated finite division group where it is a unit. Thus $Q_{\mathbf n}$ generates $E[\lambda]$ as a CM module, and $[\rho_i]Q_{\mathbf n+\mathbf e_i}=Q_{\mathbf n}$. The factors in (1) ensure this equality simultaneously for the other coordinates. Using independent unscaled single-tower generators in their sum would introduce $[\rho_i]$ on every other coordinate in the transition below.

Let $\mathcal U_i=\mu_{p_i-1}$ act by its marked local scalar on $E[\rho_i^{n_i}]$. Each factor of the full torsion field is abelian over $F$. At a place above $\rho_i$ the $i$th division field has full inertia and the other fields are unramified by good reduction. The image of inertia in the product therefore contains the full $i$th factor independently. This for every $i$ proves independence of the fields. Write
$$
 L_{\mathbf n}=F(E[\lambda])^{\prod_i\mathcal U_i},\qquad
 \Gamma=\operatorname{Gal}(L_{\mathbf n}/F)=\prod_i\langle\sigma_i\rangle ,
 \qquad \sigma=\prod_i\sigma_i .
$$
Here $\sigma_i$ acts by $1+p_i$ on the $i$th coordinate, has order $l_i$ and fixes the other coordinates. The full group is cyclic of order $l=\prod l_i$, with generator $\sigma$. Our algebraic input is the complete tame sum
$$
                 A_{\mathbf n}=\sum_{u\in\prod_i\mathcal U_i}
                                      G([u]Q_{\mathbf n}).
 \tag{2}
$$
This sum uses no tame-group denominators. Its terms are $S$-integral since torsion of order prime to $90$ cannot reduce at a good place outside $S$ to a nonzero primitive old mark. For fixed study-prime set its absolute logarithmic height is bounded independently of all $n_i$, by the bounded height of torsion under the fixed rational map $G$ and the sum inequality.

For any fixed $k\ge1$ we have
$$
 \bigl(h_i\ge k\text{ for every }i\bigr)
 \quad\Longleftrightarrow\quad
 A_{\mathbf n}\in(\sigma-1)^k\mathcal O_{L_{\mathbf n},S}
                                 \text{ for all }\mathbf n.        \tag{3}
$$
Moreover there is a unique $B_{k,\mathbf n}\in L_{\mathbf n}$ of total trace zero satisfying $(\sigma-1)^k B_{k,\mathbf n}=A_{\mathbf n}$. Its adjacent transitions and an integral range are
$$
 \operatorname{Tr}_{L_{\mathbf n+\mathbf e_i}/L_{\mathbf n}}
         B_{k,\mathbf n+\mathbf e_i}=\rho_i B_{k,\mathbf n},\qquad
 \min_i h_i\ge k+1\Longrightarrow B_{k,\mathbf n}\in\mathcal O_{L_{\mathbf n},S}.
 \tag{4}
$$
At every place over any $p_i$ this also identifies precisely the component where a denominator of the canonical primitive can occur. The other wild characters require no assumptions about the orders of multiplicatively twisted elliptic $L$-functions.

## Exact parent factors and the integral decomposition

The original full-ray identity $\sum_{T\in E[\rho_j]}G(P+T)=\rho_j G([\rho_j]P)$ retains its given differential scalar. In (2) the $p_i$ distinct lifts of any given unit whose wild index is fixed modulo $l_i$ fill the entire $\rho_i$-fiber of that point in the next level. The other coordinates are fixed and are the compatible lifts specified in (1). Hence
$$
 \operatorname{Tr}_{L_{\mathbf n+\mathbf e_i}/L_{\mathbf n}} A_{\mathbf n+\mathbf e_i}
        =\rho_i A_{\mathbf n}.
 \tag{5}
$$
The total trace is zero: iterating the division sum minus its nonprimitive parent at each prime leaves a scalar multiple of $G(O)=0$. This remains true when $n_i=1$. This proves existence and uniqueness of the characteristic-zero trace-zero inverse and its transitions in (4).

Fix $i$ and use the averaging idempotent $e_{\ne i}$ for $\prod_{j\ne i}\Gamma_j$ at places above $p_i$. Its denominator $\prod_{j\ne i} l_j$ is a $p_i$-unit. For any CM scalar $v$ prime to $\rho_i$ write $[v]_i$ for its Galois action on the tame-summed single-tower field: it sends $Q_{i,n_i}$ to $[v]Q_{i,n_i}$ up to the tame subgroup. Then
$$
 e_{\ne i} A_{\mathbf n}=D_{i,\mathbf n}\, A_{i,n_i},\qquad
 D_{i,\mathbf n}=\prod_{j\ne i}
     \frac{\rho_j^{n_j}}{l_j}\big(1-\rho_j^{-1}[\rho_j^{-1}]_i\big).
 \tag{6}
$$
Indeed before (1) is undone, summing the entire unit set at $j$ applies
$\rho_j^{n_j}[\rho_j^{n_j}]-\rho_j^{n_j-1}[\rho_j^{n_j-1}]$
to the remaining argument. The full term cancels the inverse in (1), and choosing the parent leaves exactly $[\rho_j^{-1}]_i$. This proves all factors in (6) regardless of any divisibilities among the $p_j-1$.

On the complementary summand $1-e_{\ne i}$, $\sigma-1$ is an integral automorphism at every place above $p_i$. To see this, first extend unramified scalars to contain the roots of unity of orders dividing $\prod_{j\ne i} l_j$. The corresponding character projectors are integral there. In any nontrivial joint character, $\prod_{j\ne i}\sigma_j$ acts by a root of unity $\xi\ne1$ of order prime to $p_i$: the separate character values have pairwise coprime orders. The reduction of $\sigma_i$ is unipotent because $\sigma_i^{l_i}=1$. Thus $\xi\sigma_i-1$ has invertible reduction, and hence is invertible on the full local integral summand. The integral inverse descends by faithful flatness, or by its unit determinant before extension. This argument includes the interacting characters at different conductor primes.

On $e_{\ne i}$ the operator is precisely $\sigma_i-1$ on the $i$th field. If $h_i\ge k$, the integral preimages from the single-prime theorem, operated on by (6), are integral at every place over $p_i$. This gives (3) in the forward direction by the local-to-global cokernel argument over $\mathcal O_{F,S}$, since at the remaining places the cyclic group order is a unit and the total trace is zero. If $h_i\ge k+1$, the canonical single-prime preimage is already integral; (6) sends it to the canonical preimage on the averaged component. The complementary component has integral inverse as above. This proves the integrality in (4).

For the converse keep the other depths fixed and let $n_i$ tend to infinity. Apply $e_{\ne i}$ and then (6) of the single-prime theorem at $\pi_i$. The group action on a polynomial of conjugate coefficients is the inverse-index action. Accordingly $D_{i,\mathbf n}$ acts on the native series by an Iwasawa multiplier, with unit reindex for each $[\rho_j^{-1}]_i$. Its augmentation is exactly
$$
                  D_{i,\mathbf n}(1)=\prod_{j\ne i}
                          \frac{\rho_j^{n_j}}{l_j}(1-\rho_j^{-1})
                         \ne0.                                      \tag{7}
$$
Each $\rho_j$ has complex absolute value $\sqrt{p_j}$. Thus the multiplier has order zero in characteristic zero even if (7) is not a $p_i$-unit. Integral divisibility of all finite levels implies characteristic-zero divisibility by $(X-1)^k$, by the same truncation of $(1+Y)^{l_i}-1$ in bounded $Y$-degree as at one prime. Removing the nonzero-augmentation multiplier proves $h_i\ge k$. The same argument shows that if $h_i=k$ the canonical $i$-axis denominator, with the other depths fixed, has eventual valuation
$$
  v_{\pi_i}\big(D_{i,\mathbf n}(1)\,[(X-1)^k]\Theta_{\pi_i}\big)-(n_i-1).
 \tag{8}
$$
This refers to the averaged component; the complementary component is integral. The same negative valuation then also holds for the complete canonical element whenever the expression in (8) is negative. The nonvanishing of $A_{i,n_i}$ at large $n_i$ established in the single-prime theorem gives that of $A_{\mathbf n}$: already (6) is nonzero since the factor $1-\rho_j^{-1}[\rho_j^{-1}]_i$ has no kernel in characteristic zero, its Galois element having finite order.

The cyclic generator can be replaced by any other compatible generators on the wild factors, without strengthening these integral conditions. For $\gcd(a,l)=1$, let $ab\equiv1\bmod l$ with $a,b>0$. On the trace-zero lattice the two integral geometric sums $(\sigma^a-1)/(\sigma-1)$ and $(\sigma^{ab}-1)/(\sigma^a-1)$ multiply to the identity, using $\sum_{t<l}\sigma^t=0$ on that lattice. For the image on the whole integer ring, $(\sigma^a-1)^k$ divides $(\sigma-1)^k$ and conversely by the same integral geometric sums and $\sigma^{ab}=\sigma$, which gives equality of images as well. The third preimage and the fourth difference forced by the usual infinite-primary assumption are thus statements about specific algebraic numbers in a complete mixed tower. To use them for the infinitely-many-primes question still requires an independent obstruction to the displayed integral difference for the original function.


## 补证：A fixed two-point function and the full integral augmentation condition

完整补证原稿见 [来源笔记](../notes/2026-12-09-a-fixed-function-of-two-division-points-and-the-integral-augmentation-condition-on-the-full-ordinary-fields.md)。以下保留全部证明正文。

# A fixed function of two division points and the integral augmentation condition on the full ordinary fields

Let $G$ be the level-$90$ function on $E:y^2=x^3+225$ with the original primitive residues $r_B=\chi(b)/6$ at $-B$, the differential $dz=dx/(2y)$ and $G(O)=0$. Use the fixed old field $F$, integer ring outside $S$ and ordinary full-ray conditions of [the integral Galois difference theorem](../notes/2026-12-09-higher-integral-galois-differences-of-a-fixed-elliptic-function-in-the-opposite-division-tower.md). The following single rational function on $E^2$ will be used at every prime and every depth:
$$
 W(P,R)=G(P+R)-G(P)
      =\sum_B r_B\frac{y(P+B)-y(R)}{x(P+B)-x(R)} .                 \tag{1}
$$
The chord identity follows from zeta addition and $\sum_Br_B=0$, first at regular generic points and then as a rational-function identity. The polar divisors are the old vertical curves $P=-B$ with residues $-r_B$ in the $P$ coordinate and the oblique curves $P+R=-B$ with residues $r_B$. Evaluation on $R=O$ gives zero. There is an absolute constant $C_E$ with $h(W(P,R))\le C_E$ whenever $P,R$ are torsion and both arguments of $G$ are regular. Indeed $G$ has bounded height on torsion under this fixed rational map on $E$, and so do the two separate summands.

Fix first a single sufficiently large good ordinary study prime $p=\pi\rho$ on the prescribed ray, and compatible primitive $Q_n\in E[\rho^n]$ with $[\rho]Q_n=Q_{n-1}$ and $Q_0=O$. Use the original dual marking. Write $\widetilde L_n=F(E[\rho^n])$ for the full division field. The local scalar $s=1+\rho$ on the $\rho$-adic direction generates the principal units: its difference from one has valuation exactly one, with $v_\rho(p)=1$ and $p>2$. It is trivial on the Teichmüller component. Let $\sigma_s$ be this Galois action, choose a generator $\epsilon$ of the Teichmüller group $\mathcal U$ and let $\tau=\epsilon\sigma_s$. Then $\tau$ generates $\operatorname{Gal}(\widetilde L_n/F)$. The input
$$
          C_n=W(Q_n,Q_{n-1})=(\sigma_s-1)G(Q_n)                     \tag{2}
$$
is a single algebraic value, before any tame average. Its absolute height is bounded by the same $C_E$ independently of $p$ and $n$. Write $h_p$ for the characteristic-zero order of the original trivial-tame $G$ unit measure at its augmentation. Then for each fixed $k\ge1$,
$$
        h_p\ge k\quad\Longleftrightarrow\quad
        C_n\in(\tau-1)^{k+1}\mathcal O_{\widetilde L_n,S}
                         \quad\text{for all }n.                    \tag{3}
$$
There are no denominators supported on the divisors of $p-1$ in this assertion. The unique total-trace-zero characteristic-zero inverse of order $k+1$ for $C_n$ has trace transition $\rho$ in the tower. It is integral at every place outside $S$ if $h_p\ge k+1$. If $h_p=k$, its valuation at the étale place $\pi$ is eventually $v_\pi([(X-1)^k]\Theta_\pi)-(n-1)$ in the original principal-unit coordinate.

Here is the local decomposition proving these assertions. At the places above $p$, the full tame projector $e_\mathcal U=(p-1)^{-1}\sum_{u\in\mathcal U}u$ is integral. On each nontrivial tame character $\tau-1$ is an integral automorphism: the tame character of $\epsilon$ stays different from one in the residue field and the wild factor reduces to a unipotent operator. Unramified scalar extension to split characters, followed by faithful flatness, verifies the assertion over the original ring. On the trivial tame component one has exactly
$$
                e_\mathcal U C_n=(p-1)^{-1}(\sigma_s-1)A_n,
                \qquad A_n=\sum_{u\in\mathcal U}G([u]Q_n).
 \tag{4}
$$
Thus integral solvability from the single-prime difference theorem gives one extra difference for this actual $C_n$. Replacing the principal generator $1+p$ by $s$ changes its Iwasawa difference by an integral unit factor; in the marked completion $s=(1+p)^b$ with $b\in\mathbf Z_p^\times$. Conversely an integral preimage at all depths in (4) implies characteristic-zero divisibility of $(X^b-1)\Theta_\pi(X)$ by $(X-1)^{k+1}$ by the finite-truncation argument of that theorem (using inverse indices gives the same order). This proves the necessary order $h_p\ge k$.

At *every* finite place outside $Sp$, the full wild averaging projector is integral since its group order is $p^{n-1}$. Its image on $C_n$ is exactly zero by (2). On the remaining summand $\tau-1$ is invertible. Indeed after splitting the wild group a nontrivial wild value has nontrivial $p$-power order in the residue field, while the semisimple values of the tame group have order dividing $p-1$. Their product cannot be one. This proof works even when the tame group itself is not semisimple at the place under consideration. The integrality of (2) before taking differences follows directly from the disjoint old poles and the $p$-primary torsion orders. Applying the integral cokernel criterion over $\mathcal O_{F,S}$ now proves (3). The trace-zero inverse on the trivial tame component in (4) is $(p-1)^{-1}$ times the canonical order-$k$ inverse for $A_n$ in coordinate $s$; the other tame components are integral above $p$. At the outside places the full wild projection of the canonical inverse is zero as well, by trace-zero uniqueness. This proves both claims about its integrality and its boundary valuation. Finally the true distribution of $G$ gives $\operatorname{Tr}_{n+1/n} C_{n+1}=\rho C_n$ for $n\ge1$, since $\sigma_s$ commutes with trace. The same transition for the rational canonical inverse follows from uniqueness.

The actual connected value of (2) can have a small nonzero valuation irrespective of $h_p$. Let $b_0=\operatorname{ord}_O G$, a fixed positive finite integer since $G$ has nonzero old poles. Exclude primes dividing $b_0$ or its first nonzero Taylor coefficient. In any good unit-linear-term parameter $t$, reduction of $[\rho]t$ starts at $u t^p$ for a nonzero $u$, by ordinarity. The group law gives $t(P+R)-t(P)=t(R)(1+O(t(P),t(R)))$. Thus reduction of (1) on $R=[\rho]P$ starts with $b_0 c u\,t^{p+b_0-1}$ if $G$ starts with $c t^{b_0}$. Whenever $p+b_0-1<\varphi(p^n)$, the smaller terms with positive integral valuation cannot cancel this term at the primitive parameter. Consequently
$$
                      v_\rho(C_n)=\frac{p+b_0-1}{\varphi(p^n)}.
 \tag{5}
$$
For $p-1>b_0$ this leading term has nontrivial tame weight $b_0\bmod(p-1)$. The complement in the proof of (3) explains why this particular nonzero value alone does not settle the native condition.

## The complete two-variable grids

Take any finite set of distinct full-ray study primes $p_i=\pi_i\rho_i$ with $p_i\nmid p_j-1$ for $i\ne j$, and any depths $n_i\ge1$. Such sets can be enlarged by choosing a new split prime on the old ray whose norm avoids the class one modulo each previous $p_i$; this is a finite ray class prescription at the old split pairs, followed by excluding the smaller primes. Use the compatible CRT marking from [the simultaneous wild difference theorem](../notes/2026-12-09-the-diagonal-integral-galois-difference-on-simultaneous-opposite-ordinary-division-towers.md):
$$
 \lambda=\prod_i\rho_i^{n_i},\qquad
 P=Q_{\mathbf n}=\sum_i[(\lambda/\rho_i^{n_i})^{-1}]Q_{i,n_i}.
$$
Let $\widetilde L_{\mathbf n}=F(E[\lambda])$, let $I$ be the augmentation ideal of its **full** Galois group over $F$ in $\mathcal O_{F,S}[\operatorname{Gal}(\widetilde L_{\mathbf n}/F)]$, and put $\lambda_0=\prod_i\rho_i$. Then $R=[\lambda_0]P$ is the simultaneous immediate parent, with the zero-depth coordinates omitted. On each $i$th direction the scalar $s=1+\lambda_0$ is a principal unit generator. In particular the values $W(P,[\lambda_0]P)$ still have the exact transition $\rho_i$ under increasing any single depth. In the full primitive fibers this follows either from $W=(s-1)G$ with fixed $s$ for this prime set, or by applying the distribution of $G$ to both arguments using $[\rho_i]Q_{\mathbf n+\mathbf e_i}=Q_{\mathbf n}$.

More generally let $P$ range over all primitive generators of $E[\lambda]$, and let $R$ range independently over $E[\lambda/\lambda_0]$. Then $P+R$ remains primitive and $R=(s'-1)P$ for a principal-unit action $s'$ in the product of the wild groups, with no generation requirement on $s'$. We have
$$
 \begin{split}
 h_i\ge k\text{ for every }i
  \quad\Longleftrightarrow\quad
 W(P,R)\in I^{k+1}\mathcal O_{\widetilde L_{\mathbf n},S}
                       \quad\text{on all these grids.}              \tag{6}
 \end{split}
$$
It is enough in the converse to use the marked immediate parents. In the forward assertion both points of the rational function really vary. Even for a single fixed $p$, as $n\to\infty$ the complex grids of primitive $P\in E[\rho^n]$ and arbitrary $R\in E[\rho^{n-1}]$ become dense in $E(\mathbf C)^2$. The lattice $\rho^{-n}\Lambda$ has covering radius $O(p^{-n/2})$; avoiding its sublattice $\rho^{1-n}\Lambda$ costs at most one additional short lattice step. The two variables can be chosen independently in these grids.

For the proof above $p_i$ take the integral projector onto the trivial joint character of *all* tame factors and all wild factors except the $i$th. All these orders are prime to $p_i$ by the stated choice of primes. On the complementary component $I$ acts as the unit ideal: a nontrivial character of that prime-to-$p_i$ group has some group value different from one in the residue field. On the projected component $I$ is generated by $\sigma_i-1$, and (6) of the simultaneous wild theorem identifies the projection of $G(P)$ with
$$
  \frac1{\prod_j(p_j-1)}
    \prod_{j\ne i}\frac{\rho_j^{n_j}}{p_j^{n_j-1}}
                 (1-\rho_j^{-1}[\rho_j^{-1}]_i)\,A_{i,n_i}
 \tag{7}
$$
up to the unit reindex for changing the primitive $P$. All denominators in (7) are $p_i$-units. Multiplication by $s'-1$ on this component is an integral multiple of the native Iwasawa difference. For $s=1+\lambda_0$ that multiple is a unit; the remaining Euler factors have nonzero augmentation in characteristic zero. The single-prime criterion proves the local sufficiency and the converse along unbounded $i$-depths. At an outside place distinct from all study primes, the entire wild product has unit order. Its trivial character gives zero on $(s'-1)G(P)$, and on its other characters $I$ again acts as the unit ideal. These are all the finite places required by the local-to-global integral image test. This proves (6). In particular the fourth-order assumption at each native factor imposes the **fifth** full augmentation condition on the globally fixed function (1), with fixed $S$ and the same uniform torsion height bound. Inferring failure of this integral condition for infinitely many study primes from the two fixed polar divisors remains open.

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

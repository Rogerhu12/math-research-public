# Rotation-character quotients of ordinary class groups at deep original denominator primes

Let $E/\mathbf Q$ be non-CM with nonintegral $J=j(E)$, and let $p>37$ be an actual nonsplit-normalizer prime. Put $n=p+1$, $M=\mathbf Q(\sqrt{-3})$, let $K$ be the actual quadratic field of rotations, and let $D=\mathbf Q(\mathbf P E[p])$. With $\epsilon=\pm1$ congruent to $p\bmod6$ and the discriminant $\Delta$ of any rational equation put

$$
 B:y^2=x^3+b,\qquad b=-1728\Delta^\epsilon,\qquad F=DM,\quad F_0=KM .

$$
The rational height $h(J)$ is logarithmic and $H=\operatorname{den}(J)>1$ is the positive reduced denominator. The fields and curves in what follows use this actual $E,p$. The statements have no restriction on $K$, root numbers, or $\omega(p+1)$.

For each $q\mid H$ set $t_q=v_q(H)/p$, a positive integer. Call $q$ deep for this theorem if $t_q\ge7$. For any nonempty selection $\mathcal Q$ of deep primes put

$$
 k_q=\lfloor(t_q-1)/6\rfloor,\quad Q_q=q^{k_q},\quad
 Q=\prod_{q\in\mathcal Q}Q_q,\quad X_q=F(B[Q_q]),\quad V_q=F_0(B[Q_q]).

$$
Inside the ordinary ideal class group of $X_q$ consider the finite $q$-group

$$
 C_q=\mathrm{Cl}(X_q)[q^\infty]\cap
       \ker N_{X_q/F}\cap\ker N_{X_q/V_q},\qquad
 r_q=\dim_{\mathbf F_q}C_q/qC_q.

$$
Here class norms go to the ordinary ideal class groups of the indicated fields; there are no primes inverted. In fact only the character components described in §3 are needed in $C_q$.

**Theorem.** There is an absolute constant $c_1>0$. Write $d_0=\sum_{j=1}^{18}\varphi(j)$. For positive integers $m$ and $a\ge2$ satisfying

$$
 m\le\lceil\sqrt{2p}\rceil-d_0,\qquad
             m(a-1)\sqrt{1+h(J)+\log p}< c_1 Q ,
 \tag{1}

$$
the very same set of marked neighbors gives

$$
            m\log a\le 2\sum_{q\in\mathcal Q} r_q\log Q_q .       \tag{2}

$$
In particular, if every $q\mid H$ is deep and $h(J)\le C(1+\log H)$ for fixed $C$, then, for sufficiently large $p$, one true pole has

$$
 r_q\gg_C\frac{\sqrt p}{(\log p)^{3/2}}.
 \tag{3}

$$
This includes $|J|\le1$. If $Q=\prod_{q\mid H}Q_q\ge p^2$, the same hypotheses give $r_q\gg_C\sqrt p$. If $p^2\mid v_q(H)$ for every $q\mid H$, then $r_q\gg_{C,A}\sqrt p$ already under $h(J)\le C(1+\log H)^A$, for any fixed $A>0$. In particular this last statement applies at every attained original depth at least two with this height comparison. More generally (1)–(2) apply to the deep portion of any actual denominator, irrespective of the archimedean size, and retain each individual $\log Q_q$ weight.

The earlier [ordinary quotients at the largest original pole](R2119-ordinary-class-quotients-at-the-largest-original-pole.md) use the rational point $(c_4,c_6)$, and yield natural rank-two torsion quotients. The present source is the marked orbit with its small rotation characters removed. Both of the indicated norms vanish on its detecting class-group components. The height comparison in (3) is a hypothesis, and the assertion for an arbitrary collection $\mathcal Q$ does not identify one prime in advance.

## 1. A uniform canonical height lower bound in the actual fields

The [full-normalizer theorem](https://arxiv.org/abs/2305.17780) gives $\operatorname{Gal}(D/\mathbf Q)=C_n\rtimes\langle c\rangle$, $c^2=1$, $c\sigma c^{-1}=\sigma^{-1}$. Its rational quadratic subfields are $K,\mathbf Q(\sqrt{p^*}),K\mathbf Q(\sqrt{p^*})$, where $p^*=(-1)^{(p-1)/2}p$. Indeed in the projective nonsplit normalizer the determinant square class is well-defined and nontrivial on rotations, and its Galois pullback is the quadratic cyclotomic character. Both fields other than $K$ ramify at $p$, since $K$ is unramified there. Consequently $D\cap M=\mathbf Q$ unless $K=M$, and in both cases $\operatorname{Gal}(F/F_0)=C_n$, with its original action on the lines.

We prove that every nontorsion point of $B(F)$ has canonical height at least an absolute positive constant. Take

$$
 T=D\, M(\sqrt[6]b).

$$
It is normal over $\mathbf Q$. Over $T$ scaling by the square and cube of this radical identifies $B$ with the fixed $B_1:y^2=x^3+1$, preserving canonical height. At $5$ the original $E$ has potentially good reduction: a genuine pole is at least $2p-1$. For residue characteristic $5$ the potentially good geometric inertia has cyclic order among $1,2,3,4,6$, by its faithful prime-to-five Tate action and the automorphisms of the good special fiber in characteristic $>3$. Its projective order is at most three, since the involution acts as $-1$. This is a statement about the original coefficient $p\ne5$. The inertia of $M(\sqrt[6]b)/\mathbf Q$ has order at most six at five, since $M$ is unramified there. Hence the inertia of $T$ has order at most $18$.

Choose an arithmetic Frobenius lift $g$ in one decomposition group at five and put $u=g^{12}$. Its image in $D$ is a rotation and in $M(\sqrt[6]b)$ it is the identity. The latter field has a cyclic subgroup of order dividing six over $M$, and exponent dividing twelve over $\mathbf Q$. Consequently at every place of $T$ above five, either $u$ or $u^{-1}$ is the twelfth power of a Frobenius lift there: any conjugate of $u$ is $u^{\pm1}$, as checked on the two generating fields. In particular **both** elements preserve each such place. The good fixed $B_1/\mathbf F_5$ has trace zero (cubing permutes $\mathbf F_5$), so its Frobenius endomorphism satisfies $\mathrm{Fr}_5^2=[-5]$. For a nontorsion $Z\in B_1(T)$, put $a_0=5^6$ and

$$
           Z'=(u-[a_0])(u^{-1}-[a_0])Z .

$$
This is nontorsion since on the rational span of the finite Galois orbit the two factors are invertible (the eigenvalues of $u$ are roots of unity). The two factors commute. At each place above five one acts as zero on reduction by the twelfth-power formula, so $Z'$ is in the formal group everywhere above five. With $v(5)=1$ its formal parameter has valuation at least $1/18$. Multiplication by five raises a positive valuation $s$ to at least $\min(s+1,2s)$, using the integral formal group law and linear coefficient five. Thus after an absolute number $c$ of iterations every one of these valuations exceeds an arbitrarily prescribed absolute constant. On $B_1$, $v(x)=-2v(-x/y)$ in the formal neighborhood. All the local degrees above 5 together have normalized weight one, giving an arbitrarily prescribed lower bound for $h(x([5^c]Z'))$ by this fixed choice of $c$. The absolute height comparison $|\widehat h-\tfrac12h(x)|\le C_1$ on the fixed curve gives $\widehat h([5^c]Z')\ge1$ for such a $c$. The canonical norm triangle inequality and Galois invariance give

$$
 1\le5^{2c}(a_0+1)^4\widehat h(Z).
 \tag{4}

$$
In particular (4) is independent of both the discriminant class of $B$ and the rotation field. This proof uses only the single fixed prime $5$ and the bounded conjugacy of this power of Frobenius on $T$.

## 2. Integral marked points with prescribed rotation support

Let $Y_i=\sigma^iY_0$ be the genuine marked neighbor points in $B(D)$, indexed by the $n$ distinct original cyclic lines. We use [the rational eta marking, §§1 and 3](../notes/2026-12-08-a-rational-quadratic-mordell-twist-from-all-original-isogeny-neighbors.md) and [the two-sum rank bound](R2119-full-rotation-rank-and-a-two-sum-basis-for-the-marked-neighbors-of-any-original-curve.md). The first gives one Galois-compatible orbit. In the $B_1$ coordinates its $x_i$ satisfy $x_i^3=-j(E/L_i)/1728$. At a true pole $q$, $p\mid v_q(H)$, $q\equiv\pm1\bmod p$ and $q\ge2p-1$. After the common model change to good Mordell coordinates all the formal parameters of these points at *every* place above $q$ have valuation at least $t_q/6$, with $v(q)=1$; the $p$ étale-neighbor parameters have valuation $t_q/6$ and the multiplicative one has valuation $p^2t_q/6$. One can also read the valuations directly from the Tate neighbors' $j$-invariants and $x_i^3=-j_i/1728$, since $q\nmid6$. Changing the chosen sixth root just applies a good automorphism. The rank bound states that

$$
       V=\mathbf Q[C_n]Y_0\subset B(D)\otimes\mathbf Q,\quad
       \dim_{\mathbf Q}V\ge\lceil\sqrt{2p}\rceil .

$$
This module is cyclic over the cyclic group ring, so each complex character occurs at most once. Put $A(X)=\prod_{j=1}^{18}\Phi_j(X)$ and $Z_i=A(\sigma)Y_i$. The points $Z_i$ span a space of rank at least $\lceil\sqrt{2p}\rceil-d_0$, since $A$ removes exactly the character orders at most $18$. Here and below integral group-ring operators act by actual addition and subtraction of points. In particular all the $Z_i$ are in the same formal subgroups at the true poles.

By the fixed $B_1$ height comparison and the explicit modular height estimate for a cyclic $p$-isogeny ([Pazuki, Theorem 1.1](https://arxiv.org/abs/1611.01094)), one has

$$
 \sqrt{\widehat h(Z_i)}
 \le \|A\|_1\sqrt{\widehat h(Y_i)}
 \le C_2\sqrt{1+h(J)+\log p}.                                        \tag{5}

$$
Alternatively the stable Faltings isogeny bound and the usual $j$-height comparison at both ends give the same coarse inequality. The factor $\|A\|_1$, the sum of the absolute values of its integer coefficients, is absolute. The preceding canonical norm inequalities also apply to differences of finite linear combinations of these points.

## 3. The full unramified Kummer map and its two class norms

Fix $q\in\mathcal Q$, write $j=k_q$, $X=X_q$, and $G=\operatorname{Gal}(X/F_0)$. This group is abelian: $F/F_0$ is cyclic and $F_0\supset M$ defines all the CM endomorphisms, so the action on $B[q^j]$ is through the units of $\mathcal O_M/q^j$. No claim that $X/F$ has degree prime to $q$ is needed.

First consider the ordinary Kummer homomorphism over $F$, restricted to $G_X$. It gives an injection

$$
 B(F)/q^jB(F)\longrightarrow\operatorname{Hom}_{\rm cont}(G_X,B[q^j]).
 \tag{6}

$$
For this, the projective original field $D$ is unramified at the true pole $q$. On a Tate curve inertia modulo $p$ is unipotent, with upper entry proportional to $v_q(H)$, a multiple of $p$; a possible quadratic scalar disappears projectively. Since $M$ is unramified there, $F$ is unramified at $q$. In the inert CM case, after adjoining a sixth root to a completion at $q$, the twist is isomorphic to good $B_1$. On $B_1[q]$ the inertia over the maximal unramified local base has full image $\mathbf F_{q^2}^\times$: the formal group has height two, and in the unramified normalized valuation the first unit coefficient of $[q](T)$ is in degree $q^2$; the $q^2-1$ nonzero torsion parameters have valuation $1/(q^2-1)$. Their orbit under inertia has size at least this denominator, and inertia commutes with CM. Restricting to the sixth-root field loses index at most six. In the split case ordinary good $B_1$ has the two CM lines, one étale, the other cyclotomic on inertia by the Weil pairing. At the two completions above the two primes of $M$ these roles switch. After goodization one therefore obtains in $\operatorname{Gal}(X/F)$ residual elements $(a,1),(1,b')$ with $a,b'\ne1$, since $q-1>6$. Taking the product in the split case, or any nonidentity surviving rotation in the inert case, gives an element $s$ for which $s-1$ acts invertibly on $B[q]$, hence on $B[q^j]$. Its prime-to-$q$ component still has this property. This element is central. On $H^1(\operatorname{Gal}(X/F),B[q^j])$, $s-1$ acts as zero by the cocycle identity on $sg=gs$ and as an automorphism by invertibility on coefficients. Inflation-restriction and the Kummer sequence prove (6).

The subgroup generated by the $Z_i$ maps into
$\operatorname{Hom}(\mathrm{Cl}(X),B[q^j])$. At primes away from $q$ the curve over $X$ has good reduction: it is potentially good everywhere and its finite $q$-adic inertial action lies in the torsion-free kernel of reduction modulo $q>3$. The Néron–Ogg–Shafarevich criterion and finite étaleness of multiplication by $q^j$ on the good model give unramified division of any integral section. At every place above $q$, §2 gives depth $s_q=t_q/6$ on the fixed good curve. We have $s_q-j\ge1/6>1/(q-1)$. The formal logarithm and exponential on the ball of normalized depth $>1/(q-1)$ preserve valuations; dividing the logarithm by $q^j$ therefore gives a true local $q^j$-division point over the goodization. The coordinate change from $B$ to $B_1$ requires only $b^{1/6}$, a local extension of degree at most six, prime to $q$. Taking the trace of a division point on $B$ and applying Bézout with that degree and $q^j$ gives division already over $F_w$. This applies to every $Y_i$ and hence every $Z_i$. Over $X$, where the torsion is rational, the local Kummer homomorphisms above $q$ are in fact zero. The field $X$ has no real places. Ordinary global class field theory applies.

For precision about the components, take the prime-to-$q$ Hall subgroup $S$ of $G$ (the product of its prime-to-$q$ Sylow groups). It surjects onto $\Gamma=\operatorname{Gal}(F/F_0)$, since $q>n$. Its Teichmüller characters split after one finite unramified coefficient extension of $\mathbf Z_q$. Their idempotents are integral because $|S|$ is a unit. On $B[q^j]$ the two characters of $S$ over this coefficient extension will be denoted by $\alpha$; these are the split coordinates, or the two embeddings of the unramified quadratic CM ring. Every such $\alpha$ is nontrivial on $S\cap\operatorname{Gal}(X/F)$ by the element $s$ above. On the $S$-orbit of the classes of the $Z_i$ in $B(F)/q^j$ the only possible characters are inflations of characters $\chi$ of $\Gamma$ with order $>18$. Indeed $q\nmid n$ and $A(\sigma)$ annihilates all the smaller integral idempotents; no divisibility or saturation of the global Mordell–Weil lattice is asserted here.

The Kummer map is equivariant with the action $(g f)(c)=g f(g^{-1}c)$, where $c$ is a class-group argument. On a $\chi$ summand of the input and an $\alpha$ summand of its torsion target, the class-group arguments thus belong to the $\alpha\chi^{-1}$ summand. Each of these characters restricts nontrivially to $S\cap\operatorname{Gal}(X/F)$, where $\chi$ is trivial. It is also nontrivial on $\operatorname{Gal}(X/V_q)$. This latter group embeds in $\Gamma$, is already in $S$, and $\alpha$ is trivial on it. If $\chi$ were trivial there it would factor through $F\cap V_q$ over $F_0$. On restriction to the original inertia at $p$ over $F_0$, $\chi$ has order at least $\mathrm{ord}(\chi)/3>6$: its index in $\Gamma$ divides three by [the original full-depth inertia theorem](R2118-full-depth-inertia-and-principal-ideals.md), and adjoining $M$ to $K$ is unramified at $p$. In contrast $B_1$ is good at $p>37$, $q\ne p$, and over a sixth-root extension at $p$ so is $B$. The inertia in $V_q/F_0$ consequently has order at most six, also for the full level $q^j$. This proves the second nontriviality.

The sum of these character idempotents and their coefficient conjugates descends to an integral idempotent in $\mathbf Z_q[S]$. Its summand in $\mathrm{Cl}(X)[q^\infty]$ is contained in $C_q$. Indeed for either norm the target is fixed by the corresponding subgroup, so equivariance and nontrivial character on its prime-to-$q$ part force that norm to vanish. This uses norms to the actual base fields, without an injectivity assumption on extension of classes or division by the possibly $q$-divisible order of $G$. All Kummer maps constructed from the integral span of the $Z_i$ are zero on the complementary summand. Consequently their joint target at this $q$ has at most

$$
       |\operatorname{Hom}(C_q,(\mathbf Z/q^j)^2)|
                      \le q^{\,2j r_q}                                  \tag{7}

$$
elements. For the first comparison restriction to $C_q$ is injective on these maps, since the idempotent summand is contained therein. One may also replace $r_q$ in the theorem by the rank of the smaller idempotent summand.

## 4. Counting small independent combinations

Choose $m$ independent $Z_i$ modulo torsion as permitted by (1). For coefficients independently in $\{0,\ldots,a-1\}$, the $a^m$ sums are distinct modulo torsion. If two had the same class-group images for all $q\in\mathcal Q$, (6) shows that their difference $W$ belongs to $q^{k_q}B(F)$ for *each* $q\in\mathcal Q$. These powers are mutually coprime, hence $W\in Q B(F)$ by the ordinary Bézout identity, even in the presence of torsion. Since $W$ is nontorsion, (4) gives $\sqrt{\widehat h(W)}\ge c_3 Q$ with absolute $c_3>0$. On the other hand (5) and the triangle inequality give $\sqrt{\widehat h(W)}\le C_2m(a-1)\sqrt{1+h(J)+\log p}$. Taking $c_1=c_3/C_2$ gives a contradiction. Multiplying (7) over the selected, possibly numerous, primes gives precisely (2). No independence of the class fields $X_q$ or equality of their ranks has been used.

Suppose all poles are deep, and take all of them. For integral $t\ge7$ one has $t\le12\lfloor(t-1)/6\rfloor$, so that

$$
       \log H=p\sum_{q\mid H}t_q\log q\le12p\log Q,\qquad Q\ge2p-1.
 \tag{8}

$$
If $h(J)\le C(1+\log H)$, the square root in (1) is $O_C(\sqrt{p\log Q})$. For $Q\le p^2$ choose $a=2$ and $m=\lfloor c_4\sqrt{p/\log p}\rfloor$ with $c_4>0$ small depending only on $C$. Both constraints in (1) hold for all sufficiently large $p$, and $2\sum r_q\log Q_q\le2(\max r_q)\log Q$. This gives (3). For $Q\ge p^2$, choose $m=\lfloor c_5\sqrt p\rfloor$ with a small positive fixed $c_5$ and $a=\lfloor Q^{1/4}\rfloor$. Condition (1) now follows from $O_C(p\sqrt{\log Q})=o(Q^{3/4})$ uniformly for $Q\ge p^2$. Since $\log a\gg\log Q$, this proves the stronger bound.

Finally if every $t_q$ is divisible by $p$, then $\log Q\gg p\log p$ from any single pole. For fixed $C,A>0$, the hypothesis on $h(J)$ and (8) imply

$$
  m\sqrt{1+h(J)+\log p}\ll_{C,A}\sqrt p\,(1+p\log Q)^{(A+1)/2}
                          =o(Q^{3/4}).

$$
The same $m,a$ yield $\max r_q\gg_{C,A}\sqrt p$. This comparison requires no bound on $q$, the number of poles, the positive-contact primes or the discriminant of $K$. If some poles are shallow their contribution to $\log H$ cannot be inserted into (8), and the unconditional inequality for the selected deep primes remains (2).

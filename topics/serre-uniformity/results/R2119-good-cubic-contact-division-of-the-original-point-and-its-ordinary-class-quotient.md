# Good cubic contact, division of the original point, and its ordinary class quotient

Let $E/\mathbf Q$ be non-CM, let $p>37$ be an actual nonsplit Cartan normalizer prime, and let its normalizer contain the original image through $p^h,\ h\ge1$. Assume

$$
 p\equiv2\pmod3,\qquad J=j(E)=a^2t^3,\qquad
 a\in\{2,3\},\qquad 0<s=v_p(t).

$$
Put $D=\operatorname{den}(J)$ in lowest terms. For rational Weierstrass invariants of $E$ put

$$
 B:y^2=x^3-1728\Delta,\quad R=(c_4,c_6),\quad M=\mathbf Q(\zeta_3),
 \quad L_l=M(B[p^l]).

$$
There is no condition on the sign field $\mathbf Q(\sqrt{J-1728})$, the rotation field of $E[p]$, the archimedean size of $J$, or the number of poles.

**Theorem.** One has $s\ge h+1$. The point $R$ is nontorsion and its exact local $p$-division index at $p$ is $s-1$. Put $b=\max\{r:R\in p^rB(\mathbf Q)\}$. For every $1\le l\le s-1$ the ordinary Artin map on a quotient split at all the indicated places gives a $\operatorname{Gal}(L_l/\mathbf Q)$-equivariant surjection

$$
 \operatorname{Cl}(L_l)/\langle[\mathfrak q]:\mathfrak q\mid pD\rangle
                    \longrightarrow B[p^{\max(0,l-b)}].             \tag{1}

$$
If $R=[n]Q$ rationally with $n=p^r,\ r\ge1$, then $r\le s-1$ and for $n$ exceeding an effective absolute constant,

$$
 \log D\ge
 (n^2-C(\log(2n))^8)\left(\min(3(s-r)\log p,n)-C\right)-C,          \tag{2}

$$
with an effective absolute $C$. In particular for each fixed $\epsilon>0$, all sufficiently large $p$ on this branch satisfy

$$
 \log D\le(3-\epsilon)p^2\log p \quad\Longrightarrow\quad
 \operatorname{Cl}(L_l)/\langle[\mathfrak q]:\mathfrak q\mid pD\rangle
                    \twoheadrightarrow B[p^l]\quad(1\le l\le s-1). \tag{3}

$$
This includes $l=h$, an isolated first level, and $D=1$. A loss of $r$ levels in the maximum equivariant ordinary quotient at $l=s-1$ forces (2) at this $r$.

## The zero residue at the coefficient prime

Write $H(f)$ for the ring class field of conductor $f$ of $M$, $\zeta=\zeta_3$, $c=ap$ and $\alpha=\sqrt[3]a$ real. The principal singular modulus $J_a=j(\mathbf C/\mathcal O_a)$ is $ab_0^3$, with $b_0=30,-160$ at $a=2,3$. The orders have class number one. See [Bilu, Luca and Masser, Table 1](https://msp.org/ant/2017/11-5/ant-v11-n5-p02-p.pdf). For $f=a,c$, the real cube root $s_f=\sqrt[3]{j(\mathbf C/\mathcal O_f)}$ satisfies $M(s_f)=H(3f)$, cyclic of degree three over $H(f)$. Indeed these discriminants are divisible by three, and a translate of the principal basis has leading coefficient one and middle coefficient divisible by three, as required by [Schertz, Theorem 2](https://jtnb.centre-mersenne.org/item/10.5802/jtnb.361.pdf#page=7). The cube-root choice does not affect the field. In particular $H(3a)=M(\alpha)$.

Restriction identifies the order-three relative groups at $f=a,c$. Both are the local unit quotient $\mathcal O_{a,3}^\times/\mathcal O_{3a,3}^\times$; the global units in all the orders at these conductors are $\{\pm1\}$. The quotient of the symplectic level-three group acting on $\sqrt[3]j$ is ${\rm PSL}_2(\mathbf F_3)/V_4=C_3$: translation multiplies the Fourier expansion of the cube root by a primitive cube root of unity, giving the nontrivial cubic character on full level three. Equivalently the abelianization of ${\rm PSL}_2(\mathbf Z)$ has a unique quotient of order three and reduction to $A_4/V_4$ is one. A basis change of nonsquare determinant in $\mathbf F_3$ inverts this quotient by conjugation in $S_4/V_4=S_3$. The degree-$p$ CM isogeny $\mathbf C/\mathcal O_c\to\mathbf C/\mathcal O_a$ scales the alternating pairing on 3-torsion by $p=-1\bmod3$. Thus, in the oriented complex bases, multiplication by the same local unit at three has conjugate matrices with this nonsquare basis-change determinant. By CM reciprocity its action on $s_c$ is inverse to its action on $s_a=b_0\alpha$. Consequently $\theta=s_c/\alpha^2\in H(c)$. Its cube generates $H(c)/M$, so $\theta$ generates that field. Complex conjugation fixes $\theta$ and preserves $H(c)/M$, hence its monic polynomial $P$ over $M$ is rational. Its coefficients are $p$-integral since $p\nmid a$.

The relative ring class group at $p$ is $\mathbf F_{p^2}^\times/\mathbf F_p^\times$, using the same global order units at $a,c$. Since $H(a)=M$, inertia acts transitively on all $p+1$ conjugates. Thus $P\bmod p=(T-d)^{p+1}$ with $d\in\mathbf F_p$, as the reduction polynomial is rational. The indicated CM isogeny specializes in the supersingular fiber to Frobenius up to isomorphism (its connected kernel is the unique subgroup of rank $p$). Its two $j$-invariants are therefore Frobenius conjugate, with the target $J_a\in\mathbf F_p$. So $d^3=J_a/a^2\ne0\bmod p$.

In $H(3c)$ take $z=\zeta\alpha^2t-s_c$. Its two terms cube to the original $J$ and the indicated singular modulus; $z\ne0$ by non-CM. The extension $H(3c)H(p^{h+1})/H(3c)$ has exponent dividing $p^h$ as $H(p)\subset H(3c)$. We verify the Artin symbols of $z$ outside $p$ as in [the ordinary CM contact argument](R2119-a-nonreal-two-isogeny-and-the-wild-ring-class-norm-for-every-negative-sign-field.md). At a true pole the CM term is integral and three times the valuation of the other term equals that of $J$, divisible by $p^h$ by Tate inertia at the attained normalizer level. At an inert or ramified rational prime $q\ne p$ the underlying ideal in $M$ is rational or its square is rational, since $q$ is prime to the conductor $p^{h+1}$. Its symbols in this relative $p$-group are therefore trivial.

At a positive valuation over $q\ne p$ split in $M$, the geometric reductions agree after cubing. Both curves obtain good reduction and the same ordinary fiber after increasing the local degree by a factor prime to $p$: use full 3-torsion for $q\ne3$, which gives semistable reduction and hence good reduction here (for $q=3$, the preceding ramified case suffices). The geometric fiber isomorphism has residue degree at most 24 over the common good-reduction field. Thus these enlargements erase no $p$-power obstruction. The multiplier order of the common $p$-adic Tate lattice is $\mathbf Z_p+p\mathcal O_{M,p}$ by invariance of prime-to-$q$ torsion from the CM lift. Write ordinary Frobenius $\pi=u+vp\omega$, for $\mathcal O_{M,p}=\mathbf Z_p[\omega]$. Multiplication by $p\omega$ is a nonzero nilpotent modulo $p$ on this lattice: vanishing would give the larger multiplier order and its square is zero by the quadratic equation. The residual Frobenius is semisimple in the given normalizer and has repeated eigenvalue, so is scalar. Its level-$p^h$ lift therefore belongs to the inner Cartan. If $v_p(v)<h$, subtract $uI$ and divide by $p^{v_p(v)}$ in the saturated inner Cartan algebra, producing a nonzero nilpotent in the residual field, a contradiction. Hence $\pi\in(\mathbf Z_p+p^{h+1}\mathcal O_{M,p})^\times$. Ordinary Frobenius generates the full power of one of the primes over $q$ dictated by this residue degree, proving its Artin class trivial in the relative extension. The negative and positive valuations just treated exhaust all nonunits outside $p$.

Global reciprocity and norm compatibility now give trivial local symbol at $p$ in $H(p^{h+1})/M$ for

$$
 \beta=N_{H(3c)/M}(z)=N_{H(3c)/M}(\alpha^2)\,P(\zeta t)^3 .

$$
The first factor is rational: the three conjugates of the real $\alpha^2$ over $M$ have product $a^2$. The cube comes from $[H(3c):H(c)]=3$, as $\zeta t-\theta$ belongs to $H(c)$.

Since $t=0\bmod p$, $P(\zeta t)$ and $P(\zeta^2t)$ are units with the same reduction. Over the class-number-one field $M$, the local ring-class kernel at the inert prime is rational units times $1+p^{h+1}\mathcal O_{M,p}$ and the global units $\mu_6$. Divide the norm $\beta$ by its conjugate. The common rational factor cancels, the unit ambiguity reduces to $\mu_3$, and its reduction is one. Cubing is an automorphism of the principal units, whence
$P(\zeta t)=P(\zeta^2t)\bmod p^{h+1}$.
In the polynomial
$(P(\zeta T)-P(\zeta^2T))/(\zeta-\zeta^2)$, the constant is zero and the linear coefficient $P'(0)\equiv(p+1)(-d)^p\bmod p$ is a unit. Evaluation in the zero residue therefore has valuation exactly $v_p(t)$, proving $s\ge h+1$.

## Exact local division in the good model

The identities $c_4^3=J\Delta,\ c_6^2=(J-1728)\Delta$ and the unit $J-1728=-3y_0^2$ over $\mathbf Q_p$ put the pair $(B,R)$ into the good model

$$
 A:Y^2=X^3+a^4,\qquad R'=(-a^2t/12,a^2y_0/24).

$$
Indeed set $w=c_6t/(-3c_4y_0)$; then $w^2=(c_4/t)/(-3a^2)$, $w^3=(c_6/y_0)/(9a^2)$, and the change of coordinates divides abscissas by $(6w)^2$ and ordinates by $(6w)^3$. The two points $T=(0,\pm a^2)$ are rational 3-torsion by the tangent formula. Exactly one is the reduction of $R'$, and for that choice the numerator of the slope for $R'-T$ is a unit, while its denominator has valuation $s$. The abscissa of $R'-T$ has valuation $-2s$, so the formal logarithm has valuation exactly $s$. This nonzero point proves nontorsion.

Cubing permutes $\mathbf F_p$; summing over the ordinates gives $\#A(\mathbf F_p)=p+1$. Thus the full group of residue points has order prime to $p$. On the formal kernel the logarithm identifies multiplication by $p^r$ with multiplication by $p^r$ on $p\mathbf Z_p$. The torsion lift $T$ is divisible by all powers of $p$. These facts prove the exact local index $s-1$. More precisely if $R=[p^r]Q$ rationally, transport $Q$ to $Q'$. Its reduction equals that of the unique $T'\in\langle T\rangle$ with $[p^r]T'=T$, since multiplication by $p$ acts bijectively on $A(\mathbf F_p)$. The logarithm of $Q'-T'$ has valuation $s-r$. The translated chord formula, or the local parameter $X$ vanishing simply at the smooth point $T'$, then gives $v_p(X(Q'))=s-r$. As $J_Q=x(Q)^3/\Delta=-1728X(Q')^3/a^4$, one has

$$
                   v_p(J_Q)=3(s-r),\qquad h(J_Q)\ge3(s-r)\log p.  \tag{5}

$$

## The Artin map and the denominator

At every true pole $q$, the original point is formally $p$-divisible on the fixed good curve $y^2=x^3-1728$ after scaling by a sixth root of $\Delta$. Here $q\ge2p-1$, and trace down the splitting extension of degree dividing 12 gives divisibility over $\mathbf Q_q$. At places outside $p$, $B$ is potentially good and becomes good over $L_l$ since finite inertia on the $p$-adic Tate module is detected modulo $p$. The Kummer fiber of $R$ is thus unramified there. At the places above $pD$ all points of this fiber are rational over the local torsion field, by the preceding local divisions.

The translation group is precisely $B[p^{\max(0,l-b)}]$, by the argument of [the original invariant point, §3](R2119-the-original-invariant-point-its-division-index-and-ordinary-class-groups-at-both-contacts.md). Its hypotheses hold in this case: the CM image over $M$ is abelian and good supersingular inertia at the inert prime contains a nonscalar multiplier modulo $p$. Indeed the nonzero formal $p$-division parameters over the unramified base have valuation $1/(p^2-1)$; inertia on $B[p]$ over $M_p$ has order $p^2-1$. Such a multiplier acts irreducibly and its difference from 1 is invertible. It kills the first cohomology of the finite torsion group over $M$ by centrality. A rational $p$-primitive point remains primitive over $M$ by trace and over $L_l$ by this cohomology vanishing. Its nonzero residual translation subgroup is therefore all of $B[p]$; successive lifting, or Nakayama, gives the full translation group at $l-b$. If $l\le b$, the fiber already splits over $L_l$. Ordinary class field theory proves (1).

For the finite height cost, the fixed-curve height comparison gives $\left|h(J_Q)-6\widehat h(Q)\right|\le C_0$, since the cube of the abscissa in the fixed model is $J_Q$. Put $A_0=\min(3(s-r)\log p,n)$. Then $6\widehat h(Q)\ge A_0-C_0$ by (5). Apply the denominator calculation in §6 of the same invariant-point paper with this lower bound: if $\log D\ge n^2A_0$ there is nothing to prove. Otherwise $A_0\le n$ gives $\widehat h(Q)\ll n^3$ by its fixed-degree division-polynomial upper bound, so the fixed-curve elliptic-logarithm estimate there gives
$\log D\ge6(n^2-C_1(\log(2n))^8)\widehat h(Q)-C_2$.
This proves (2). Since $s-r\ge1$, its minimum is at least $3\log p$ at every $r\ge1$ for sufficiently large $p$. Taking $r=1$ proves (3). If the largest detected quotient has exponent $e<s-1$, (1) shows $b\ge s-1-e$, proving the last assertion.

The cubic contact hypothesis of the earlier invariant-point paper was $3\nmid v_pJ$, and its quartic contact hypothesis was $v_p\Delta_{\min}=3,9$. Here $v_pJ=3s$ and $\Delta$ is a sixth power times a local unit, so both earlier hypotheses are absent. [R2060](R2060-uniform-primitivity-and-the-original-bounded-degree-strict-selmer-class.md) already proves integral rational primitivity and local first division in the deep disks. The new input on this branch is that even its first attained layer forces the good contact into the depth needed for ordinary division; (2) retains the abscissa valuation of every actual rational division point. A moving field $L_l$ can have the indicated ordinary quotient.

For each sufficiently large inert $p$ and each prescribed integer $s\ge2$, one can take the rational invariant $J=a^2p^{3s}$. It is non-CM for sufficiently large $p$ by the finite rational singular-moduli list cited above. The integral primitivity theorem and the local and Kummer calculations above give (1) unshortened through $s-1$ for this same invariant, without any exceptional-image assumption. This construction only supplies ordinary class quotients; it makes no assertion about a nonsurjective representation.

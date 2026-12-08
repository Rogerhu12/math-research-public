# R2119 — Two ordinary class groups with one fixed CM auxiliary field

Let $E/\mathbf Q$ be non-CM, nonintegral $J=j(E)$ and an actual nonsplit-normalizer prime $p>37$. Set $M=\mathbf Q(\zeta_3)$, $B_1:y^2=x^3+1$, and fix once and for all the finite normal number field
$$
                              D=M(B_1[5]).
$$
It is independent of $E,p$ and all pole primes. Write $C:y^2=x^3-1728\Delta$, $R=(c_4,c_6)\in C(\mathbf Q)$, and $m$ for the positive content of this point in the free Mordell–Weil group. For any genuine pole $q$ put
$$
 d_q=-v_q(J),\qquad n_q=\left\lfloor\frac{d_q-1}{6}\right\rfloor,\qquad
 e_q=\max(n_q-v_q(m),0).
$$
Consider any finite set $\mathcal Q$ of these poles with $e_q\ge1$. Each $q$ is at least $2p-1$. Write $d_{q'}=d_q/q^{v_q(d_q)}$. Let $t$ be divisible by $6$ and, for every $q\in\mathcal Q$, by $q$ and by $(q^2-1)d_{q'}$. Form
$$
                   Y=D\,\mathbf Q(E[t]),\qquad H_Y=\operatorname{Hilb}(Y),
$$
using the ordinary Hilbert class field. Then for **each** $q\in\mathcal Q$ either $\mathrm{Cl}(Y)$ or $\mathrm{Cl}(H_Y)$ has a quotient isomorphic to $(\mathbf Z/q)^2$. More exactly, let $F_q=\mathbf Q(C[q])$.
* If $F_q\subset Y$, this quotient occurs on $\mathrm{Cl}(Y)$.
* If $F_q\not\subset Y$, the nontrivial cyclic extension $YF_q/Y$ is unramified; its degree divides $h(Y)$, and the rank-two $q$-quotient occurs on $\mathrm{Cl}(H_Y)$.

The two groups named in the conclusion are constructed from the fixed $D$ and the original $E[t]$ alone. One obtains jointly
$$
        \prod_{q\in\mathcal Q} q^2 \ \bigm|\ h(Y)\,h(H_Y).
                                                                            \tag{1}
$$
In each of the two subsets of $\mathcal Q$, that particular class group surjects onto the product of all the indicated two-dimensional modules. There is no assumption that the varying CM division fields embed in $Y$ or that an unramified quotient over $Y$ stays nontrivial over its own Hilbert class field.

## 1. Putting the fixed good CM model on an original division layer

The square root of the original discriminant is in $\mathbf Q(E[2])$ by the discriminant of the cubic. A cube root is in $\mathbf Q(E[3])$. To recall the latter directly on a rational short equation $y^2=x^3+a x+b$, the four abscissas of the nonzero three-torsion modulo signs are the roots of $X^4+2aX^2+4bX-a^2/3$. The three quantities $z=r_ir_j+r_kr_l$ for the three pairings are roots of
$$
 z^3-2az^2+(4a^2/3)z-8a^3/3-16b^2 .
$$
The substitution $z=s+2a/3$ gives $s^3+\Delta/27$, with $\Delta=-16(4a^3+27b^2)$. A rational change of model multiplies the discriminant by a twelfth power and preserves the assertion. The ratio of a square root to a cube root is a sixth root of $\Delta$. Also $M\subset\mathbf Q(E[3])$ by the Weil pairing and $(2\sqrt{-3})^6=-1728$. Thus $C$ is isomorphic to $B_1$ over $\mathbf Q(E[6])$, by the actual sixth-root coordinate scaling. Consequently
$$
                 YF_q=Y(B_1[q]),\qquad \mu_q\subseteq Y
                                                                            \tag{2}
$$
(the latter inclusion uses $q\mid t$). All CM endomorphisms of $B_1$ are defined over $M$. The group $H=\operatorname{Gal}(YF_q/Y)$ acts by elements of $(\mathcal O_M/q)^\times$ of norm one, because $Y$ contains the determinant field. In the inert case this group is a subgroup of the cyclic group of norm one in $\mathbf F_{q^2}^\times$. In the split case it is a subgroup of $\{(x,x^{-1}):x\in\mathbf F_q^\times\}$. It is cyclic of order prime to $q$. Every nonidentity $h\in H$ has $h-1$ invertible on $V=C[q]$, in either case.

The fixed $B_1$ has good reduction at all finite places of $D$. Only 2 and 3 need justification; its discriminant is $-432$. Its inertia there is finite since $j=0$, and is trivial on $B_1[5]$ after passage to $D$. The kernel of $\mathrm{GL}_2(\mathbf Z_5)\to\mathrm{GL}_2(\mathbf F_5)$ is torsion free, so the whole inertia acts trivially on $T_5 B_1$. Néron–Ogg–Shafarevich proves good reduction. It follows from (2) that $YF_q/Y$ is unramified away from $q$.

To check the primes above $q$, work first over $\mathbf Q_q^{\rm nr}$. The original $E$ is a quadratic twist of a split Tate curve with parameter of valuation $d_q$, since the Tate $j$-series starts with the inverse parameter. For $t'=(q^2-1)d_{q'}$, all $t'$-th roots of unity already belong to the maximal unramified field, and $t'$ is prime to $q$. Untwisted inertia on the $t'$-division points is a unipotent translation, of order
$$
                              t'/\gcd(t',d_q)=q^2-1 .
$$
Indeed units have $t'$-th roots over the maximal unramified field by Hensel and the residue field is algebraically closed. Twisting multiplies the unipotent matrices by a quadratic sign. Since $t'>2$, a twisted matrix is the identity only if the sign is positive and the original translation vanishes, by looking at a diagonal entry. Hence $\mathbf Q_q^{\rm nr}(E[t'])$ contains the unique tame extension of the maximal unramified field of degree $q^2-1$. The inertia of $B_1[q]$ at $q$ is tame, since $M$ is unramified there and the Cartan has order prime to $q$. Its inertia is cyclic and has exponent dividing $q^2-1$ in both the split and inert cases. The entire ramified part of the local $B_1[q]$ field is therefore absorbed by the original division field. As $t'\mid t$, the extension $YF_q/Y$ is unramified at $q$ also. The field $Y$ contains $M$ and has no real places.

## 2. The Hilbert class field of the original layer

By [the genuine-pole persistence result](./R2119-actual-ordinary-class-quotients-throughout-the-original-division-tower.md), the true marked Kummer extension at the first $q$-level, over $YF_q$, is everywhere unramified with its full group $V$. Its hypothesis on the field is satisfied: $D\subset M^{\rm ab}$, and both $Y$ and $YF_q$ are contained in $\mathbf Q(E_{\rm tors})M^{\rm ab}$. Explicitly choose $S_q\in C(\mathbf Q)$ primitive at $q$ with $q^{v_q(m)}S_q=R$, absorbing the prime-to-$q$ rational torsion. Put
$$
                       N=YF_q(q^{-1}S_q).
$$
It is a splitting field over $Y$ since $S_q$ is rational and all translations are included. It is unramified over $Y$ by transitivity and §1, and there is an exact sequence
$$
          1\longrightarrow V\longrightarrow\operatorname{Gal}(N/Y)
                    \longrightarrow H\longrightarrow1 .
$$
The conjugation action on $V$ is its indicated linear action on $C[q]$, independently of all choices of lifts or preimages.

If $H=1$, class field theory gives the quotient directly on $\mathrm{Cl}(Y)$. If $H\ne1$, the commutator subgroup is exactly $V$: the quotient by $V$ is abelian and the commutators with any lift of a fixed $1\ne h\in H$ contain $(h-1)V=V$. Thus the maximal abelian subextension of $N/Y$ is $YF_q$, which itself lies in $H_Y$. It follows that $N\cap H_Y=YF_q$ and that $NH_Y/H_Y$ is unramified, abelian and has full group $V$. This produces the stated ordinary class quotient on $H_Y$. For different $q$ in the same case the resulting extensions of that particular field have coprime orders, yielding the simultaneous assertions and (1).

For the largest prime $Q\mid\operatorname{den}J$ the previously proved absolute bound $v_Q(m)\le Z_0+1$ applies, where $Z_0$ is the integral-$j$ uniform primitive-divisor cardinality constant. When the attained original $p\ge6Z_0+13$ we have $e_Q\ge1$ since $d_Q\ge p$. Thus (1) yields a genuine $Q$-rank-two class quotient for the largest pole without an archimedean size condition. Only first-level CM torsion has been removed from the base by this argument; higher $q$-division fields can have wild $q$-ramification. The integer $t$ and both ordinary class groups in (1) may vary with the original input.


The largest-pole input and the precise constant $Z_0$ are in [the original marked class theorem, §2](./R2119-ordinary-class-quotients-at-the-largest-original-pole.md). The fields in this theorem are the actual original division layers and their ordinary Hilbert class fields; their class numbers have not been bounded above here.

# Every exact denominator and either real direction in one traced quadratic norm family

Let $D\ge1$ be any integer and let $\epsilon\in\{1,-1\}$. Choose any prime $r\equiv23\bmod24$ not dividing $D$. There is an explicit nonempty residue condition on the integer $m$ modulo $r$, such that for every $m$ satisfying this condition and $m\equiv0\bmod\operatorname{rad}(D)$, the original rational invariant

$$
                        J_m=1728+\epsilon\frac{m^2+r}{D}                  \tag{1}

$$
has reduced positive denominator **exactly $D$**, has $\operatorname{sgn}(J_m-1728)=\epsilon$, and, whenever non-CM, gives surjective $\bar\rho_{E,p}$ for every prime $p>37$ on every $E/\mathbf Q$ of that invariant. Infinitely many $m$ in the same arithmetic progression give surjectivity at **every** prime, including 2 and 3.

One may first prescribe any finite set of primes $q_i\ge5$ coprime to $Dr$ with $(-r/q_i)=1$, and at each any positive odd order $e_i$. One may also prescribe any disjoint finite set of primes $\ge5$ coprime to $Dr$ at which $J_m-1728$ is to be a unit. Both requirements hold on an entire smaller arithmetic progression with the same conclusions. In particular, for every fixed denominator and each real direction the number and size of actual positive odd $1728$-contacts are unbounded, including on the simultaneous all-prime full-image subfamily. No equality to a prescribed complete contact list is asserted here.

Taking $D=1$ gives integral invariants, and taking $D=\prod_i L_i^{m_i}$ prescribes all poles and all their orders, without any congruence or parity restriction on the $m_i$. For example one may prescribe the sole pole $L\equiv-1\bmod p$ of order $p^h$ for any previously given $p>37,h\ge1$. In this example the local Tate period on the split Tate twist is itself a $p^h$-th power in $\mathbf Q_L^\times$ when $L\ne p$, since the valuation is $p^h$ and the unit group is $p$-divisible. The argument excluding $p$ works also when the pole data by themselves allow that nonsplit-normalizer coefficient.

## Choosing the residue and excluding every large prime

Set $\delta=(\epsilon D/r)$. When $\delta=+1$ take any elliptic curve over $\mathbf F_r$ with trace 3; when $\delta=-1$ take one with trace 2. Both exist by [Waterhouse, *Abelian varieties over finite fields*, Theorem 4.1(1)](https://www.numdam.org/item/ASENS_1969_4_2_4_521_0.pdf), since both integers are prime to $r$ and lie in the Hasse interval. Let $j_0$ denote its invariant. The values $0,1728$ have trace zero here in every $\mathbf F_r$-form: for $y^2=x^3+c$ use bijectivity of cubing, and for $y^2=x^3+c x$ cancel $x,-x$ in the character sum using $(-1/r)=-1$. Thus $j_0$ is non-special.

For trace 3 the number of points $r-2$ is odd, so Frobenius permutes the three nonzero geometric 2-torsion points as a three-cycle. For trace 2 the number $r-1$ is $2\bmod4$, so exactly one nonzero geometric 2-torsion point is rational; the permutation is a transposition. The quadratic symbol of the cubic discriminant, and hence of $\Delta$, is the sign of this permutation in the two cases. Since $c_6^2=\Delta(j_0-1728)$, we have

$$
              ( (j_0-1728)/r)=\delta .

$$
Choose either nonzero root of $m^2=\epsilon D(j_0-1728)\bmod r$ as the residue condition in the theorem. Then $J_m\equiv j_0\bmod r$. At each prime $\ell\mid D$, the congruence $m\equiv0\bmod\ell$ and $r\nmid D$ give $\ell\nmid m^2+r$, so no factor of $D$ cancels in (1).

For reference, $r=23$ admits a short hand certificate whenever $23\nmid D$. In the positive symbol case take the twist of $y^2=x^3+x+3$ of trace $+3$; its invariant is $21\bmod23$. In the negative symbol case $y^2=x^3+x+5$ has invariant 1 and trace $+2$. Indeed $1728\equiv3\bmod23$ and the two $j$-values follow from $j=1728\cdot4/(4+27B^2)$. For $x=1,\ldots,11$ the residues $x^3+x$ are

$$
               2,10,7,22,15,15,5,14,2,21,8.

$$
Writing $\chi=(\,\cdot\,/23)$ with $\chi(0)=0$, the corresponding paired contributions $\chi(B+x^3+x)+\chi(B-x^3-x)$ are respectively

$$
 \begin{array}{c|rrrrrrrrrrr|c}
 B &1&2&3&4&5&6&7&8&9&10&11&\chi(B)\\ \hline
 3 &0&2&-2&2&0&0&0&0&0&0&0&1\\
 5 &0&0&0&2&0&0&-1&-2&0&0&0&-1
 \end{array}

$$
so the original traces are $-3,+2$.

Write $V(J)=\{q\ge5:v_q(J-1728)>0\text{ is odd}\}$. Any $q\in V(J_m)$ lies outside $Dr$: at $D$ there is a pole, and $j_0-1728$ is a unit at $r$. Thus $q\mid m^2+r$ and $m\not\equiv0\bmod q$. Consequently $(-r/q)=1$, which equals $(q/r)$ by quadratic reciprocity since $r\equiv3\bmod4$. In fact the same positive symbol holds at every $q\ge5$ of positive contact, irrespective of parity.

For an exceptional $p>37$, the original mod-$p$ image belongs to a nonsplit Cartan normalizer, with imaginary quadratic rotation field $K$ unramified at $p$. At a potentially multiplicative prime away from $p$, prime-to-$p$ group order precludes projective unipotent inertia. At a potentially good $q\ge5$ away from $p$, exterior determinant-one inertia requires order divisible by four, special $j=1728$, tame index four and odd $v_q(\Delta_{\min})$. So $v_q(J-1728)=2v_q(c_6)-v_q(\Delta_{\min})$ is positive odd there. Hence $K=\mathbf Q(\sqrt{-d_K})$ for positive squarefree $d_K$ supported on $2,3,V(J)$. These are the existing original-curve inputs in [R5](R5-quadratic-self-twist-and-inertness.md) and [R1318](R1318-original-all-primes-inertia-sign-and-two-division-discriminant.md). Since $(2/r)=(3/r)=1$ and all $q\in V(J_m)$ are squares at $r$, this single $r$ is inert in every possible $K$.

With $k=J_m/(J_m-1728)$, the equation $y^2=x^3-3kx-2k$ has invariant $J_m$ and good reduction at $r$, as both $k$ and $k-1$ are units there. Its reduction is a quadratic twist of the specified curve since $j_0\ne0,1728$. Its actual trace is therefore $\pm2$ or $\pm3$. All original curves with invariant $J_m$ are quadratic twists; projective normalizer containment and the rotation field are unchanged. If $p=r$, ordinary good reduction would force an element of order divisible by $p-1$ in projective inertia, impossible in the nonsplit normalizer, whose projective elements have orders dividing $p+1$. If $p\ne r$, Frobenius at the inert $r$ would have trace zero modulo $p$ on this good model, impossible for the given trace. This proves the all-large-prime assertion on the entire progression.

At each prescribed $q_i$, a square root of $-r\bmod q_i$ is nonzero and simple. Choose a residue modulo $q_i^{e_i+1}$ lifting the root with $v_{q_i}(m^2+r)=e_i$: exactly one of the $q_i$ lifts of the root modulo $q_i^{e_i}$ has excessive valuation. Exclusion of a prime from the positive support is achieved by avoiding the at most two roots modulo it. CRT gives the asserted progression. There are arbitrarily large available $q_i$, for example primes $1\bmod4r$ by Dirichlet.

## Surjectivity also at the small primes in each progression

Over $\overline{\mathbf Q}$ the degree-two parameter cover $m\mapsto J_m$ of the $j$-line has branch values $1728+\epsilon r/D$ and infinity. Its finite branch value differs from $1728$, and could equal 0 only if $r=1728D$, impossible. The projective prime-level torsion cover for any prime $\ell$ has geometric group $\operatorname{PSL}_2(\mathbf F_\ell)$; over the complex numbers this is the quotient of the modular group by the image of $\Gamma(\ell)$. For $\ell\ge5$ the simple group has no quadratic quotient, and at 3 the group $A_4$ has abelianization $C_3$, also excluding a quadratic quotient. At 2 the group is $S_3$, and its sole quadratic subfield is $\overline{\mathbf Q}(j)(\sqrt{j-1728})$ by the discriminant of the 2-division cubic. Its finite branch point differs from that of our cover. Thus for each $\ell$ the two geometric fields intersect trivially over $\overline{\mathbf Q}(j)$. This argument for individual $\ell$ makes no assertion of linear disjointness among the different level fields.

For $\ell\le37$, the generic equation used above pulled back to $\mathbf Q(m)$ consequently has geometric projective image $\operatorname{PSL}_2(\mathbf F_\ell)$. Its arithmetic projective image is full $\operatorname{PGL}_2$, since the Weil-pairing determinant surjects onto $\mathbf F_\ell^\times$ over the rational base, and determinant modulo squares distinguishes the two cosets for odd $\ell$. At 2 the geometric image is already full. In any prescribed progression, substituting $m=m_0+Mt$ is an invertible change of rational variable. Apply the integral-parameter form of Hilbert irreducibility to the finite Galois compositum of these projective fields over $\mathbf Q(t)$. Infinitely many integer $t$ specialize with the generic group: choose an integral primitive-element polynomial after removal of finitely many bad values, retain its irreducibility at integral $t$, and the specialized subgroup of the Galois group must then have its full regular degree. Equivalently one may use the thin-set form for the integer line; see [Serre, *Topics in Galois Theory*, Proposition 3.3.5 and Theorem 3.4.4](https://indico.math.cnrs.fr/event/11410/attachments/4760/7351/SerreTopicsGaloisTheory.pdf). Finite CM and branch values may be omitted.

For odd $\ell$, the commutator of an actual linear subgroup with full projective image maps onto $\operatorname{PSL}_2$, the commutator of $\operatorname{PGL}_2$, and is contained in $\operatorname{SL}_2$. A determinant-one lift of a nontrivial projective involution has square $-I$, so the commutator also contains the scalar kernel and is the full $\operatorname{SL}_2$. The arithmetic determinant gives the entire $\operatorname{GL}_2$. This includes $\ell=3$ by $[S_4,S_4]=A_4$; at 2 the scalar kernel is trivial. The same projective and determinant argument applies to every original quadratic twist. The previously established trace argument handles each $p>37$.

The input from [the three-pole construction](R2119-a-sieved-three-pole-family-excluding-every-rotation-field-after-prescribed-local-comparisons.md) concerns a denominator $q^{2p}s^pL^{2p}$ selected along with a CM comparison, and [the three small traces](R2119-three-fixed-frobenius-traces-with-arbitrary-eisenstein-cubic-support.md) bound the exceptional part with a specified Eisenstein rotation field. Here the positive denominator is the arbitrary input $D$, including 1 and single odd-order deep poles. One norm polynomial controls all actual positive contacts for every parameter in the progression. The resulting family does not address arbitrary numerator and denominator pairs outside these progressions.

An earlier [cubic norm pencil](../notes/2026-12-08-a-norm-pencil-with-arbitrary-denominators-and-an-unbounded-two-division-sign-field.md) already gives integral members, marked deep poles and unbounded contact primes. Its square for $1728-J$ fixes the two-division sign field at $\mathbf Q(\sqrt{-3D'})$ with $D'=1$ or a selected positive prime. It does not prescribe an arbitrary exact denominator at the outset with either sign of $J-1728$. The negative family (1) can, for example, be required to have two distinct prescribed odd $q_i\nmid 6D$ in its two-division squareclass, so its sign field has neither of those earlier shapes. The positive family lies on the other real side. The [signed numerator product](R2053-a-signed-numerator-product-for-every-original-cartan-field.md) assumes in particular that 3 divides neither member of the reduced fraction. Here if $3\mid D$ this condition already fails, and if $3\nmid D$ one may in addition impose $m\equiv1\bmod3$, making $3$ divide the reduced numerator in (1). All the conclusions, including integral-parameter Hilbert irreducibility, persist under this additional restriction.
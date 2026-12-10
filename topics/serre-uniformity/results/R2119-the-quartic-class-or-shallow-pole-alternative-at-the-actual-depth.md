# The quartic class-or-shallow-pole alternative at the actual depth

Status: **proved at the stated actual depth; an ordinary-class-or-actual-pole alternative, not the full uniformity theorem**. Date: 2026-12-10 (UTC).

Retain the quartic full-normalizer setting of the [ordinary-class theorem](R2119-ordinary-classes-at-every-quartic-depth-and-the-gaussian-bernoulli-alternative.md), allow arbitrary rational $J$, and assume the actual own-prime and global depths agree, $\nu=h\ge1$. Write $m_q=-v_q(J)>0$ at each true pole, and call it shallow if $v_p(m_q)=h$. Assume the medium Hurwitz coefficient is a unit, equivalently $p\nmid B_{1,\epsilon_4\omega^{-2}}$. If **every shallow true pole** is inert in the actual Cartan quadratic field and
$$
                              q=-1\bmod p^{h+1},                      \tag{1}
$$
then the original ordinary class group $\mathrm{Cl}(L)/p$ has a $p$-split quotient $V_{p+3}$ or $V_{-2}$. For $h=\nu=1$ it has the specified $V_{p+3}$ quotient. The nonsingular reduction primes, all deeper poles, and the number and sizes of the poles are unrestricted. Thus if the relevant class is absent, there must be a genuine shallow pole that is split or has $v_p(q+1)=h$ (an inert pole already satisfies $q=-1\bmod p^h$ by the actual Tate determinant and trace). This includes isolated exceptional primes. Under $p\mid B_{1,\epsilon_4\omega^{-2}}$ the previously established auxiliary ordinary class in $\mathbf Q(i,\mu_p)$ is independent of $J$. Its descent to $L$ still requires $\mathbf Q(i)\subset L$.


In particular, without any Bernoulli hypothesis, condition (1) at every shallow pole forces

$$
                              p\mid h(L(i)).

$$
If $i\in L$, it forces $p\mid h(L)$. Indeed the regular branch gives a nonzero ordinary $p$-class in $L$, which survives adjoining $i$ by norm; the other branch gives the stated class in $\mathbf Q(i,\mu_p)\subset L(i)$, which survives the extension of degree prime to $p$. Equivalently, if $\mathrm{Cl}(L(i))[p]=0$, the original curve has a split shallow pole or an inert shallow pole with $v_p(q+1)=h$. This conclusion is independent of the number, size and depth of the deeper original poles.

## Two different divisibilities of the actual Tate valuations

Use $N=p^2-1$, $k=\mathbf F_{p^2}$, and the low Cartan angle pair $p+3,3p+1$ and high pair $-2,-2p$ modulo $N$. At each true pole pass to a split Tate model of parameter $Q$ with $v_q(Q)=m_q$. Changing from the original curve to that model is a quadratic twist, and cross-ratios in signed $x$-coordinates are invariant under the common change of Weierstrass coordinates. All comparison local degrees are prime to $p$. The Tate label has two independent linear coordinates $a(z),b(z)$ in $\mathbf F_p$, with point represented by $\zeta_p^{a(z)}Q^{b(z)/p}$. Take $b$ for the actual component-line functional. All allowed poles have $q\ne p$, $p^h\mid m_q$ by the normalizer inertia condition.

For $0\le s<p$ let $f(s)=s(s-p)$. The signed pair cross-ratio with labels as in (1) of the ordinary-class theorem has valuation
$$
      \frac{m_q}{2p^2}\sum_{(u,v),\pm}\delta f(\langle b(u\pm v)\rangle),
                                                                        \tag{2}
$$
up to an overall sign depending on inversion of the selected cross-ratio. Here $\langle\ \rangle$ means the residue in $[0,p-1]$. This is the first Bernoulli-polynomial exponent of the Tate theta factors, with the constant canceled by the signed sums. Indeed the sigma addition quotient of the two-point factors cancels all singleton terms and quadratic terms in the unreduced coordinates; the $Q$-order of each balanced theta is $\tfrac12 B_2(\{b/p\})$ after that same quadratic correction. One can verify this directly with $\Theta(Q^n t)=(-t)^{-n}Q^{-n(n-1)/2}\Theta(t)$ and $\Sigma(t)=t^{-1/2}\Theta(t)$, as used below. Valuations in the actual covering completions merely multiply (2) by a prime-to-$p$ ramification index.

For the normalized angular projection the coefficient of any nonzero label $z$ in (2) includes its multiplier $[z]^j$ and the common scalar
$$
 H_j=\frac1N\sum_{r\in k^\times}[r]^{-j}f(\langle b(r)\rangle)
   =\frac1N\left(\sum_{t:\,b(t)=1}[t]^{-j}\right)
                \left(\sum_{s=1}^{p-1}[s]^{-j}s(s-p)\right).        \tag{3}
$$
Only nonzero $b$ contributes and $r=st$ is the unique decomposition; sums and divisibility are in the unramified coefficient ring. For both low and high pairs the last sum vanishes modulo $p$, because its reduction is $\sum_{s\in\mathbf F_p^\times}s^{2-j}$ with $j=4$ or $-2\bmod(p-1)$. For $j=-2$ the first sum also vanishes modulo $p$: it is the sum of the squares on an affine $\mathbf F_p$-line, hence zero for $p>3$. Frobenius gives the same for $j=-2p$. Consequently for each true $q$ the valuations of the **raw projected packets** have $p$-divisibility
$$
       v_p(\operatorname{ord}_w U_{\rm low})\ \ge v_p(m_q)-1,\qquad
       v_p(\operatorname{ord}_w U_{\rm high})\ge v_p(m_q).           \tag{4}
$$
Zero valuation is allowed. Both conclusions hold at every $w\mid q$, irrespective of the choice of $b$ or the splitting of $q$ in the Cartan field. The high gain uses two distinct zero factors in (3), not just that a signed tuple kills a quadratic moment.

## The root-of-unity part of the high packet at an inert pole

At an inert pole $q=-1\bmod p$ and necessarily $q>3$. The Tate parameter $Q$ is rational over $\mathbf Q_q$, as is its unique chosen $p$th root $\rho$: its valuation is divisible by $p$ and the $p$th power is bijective on $\mathbf Z_q^\times$. Work first in $\mathbf Q_q(\mu_p)$, an unramified quadratic field. This contains all signed points of the Tate model and the original cross-ratios. For its nonzero elements take the $p$-primary part of the leading residue after removal of the rational uniformizer $q$. This is a multiplicative map to the subgroup of $\mathbf F_{q^2}^\times$ of $p$-power order. Its value on a balanced theta factor is in $\mu_p$ (half exponents may equivalently be interpreted after tensoring the group with $\mathbf Z_p$). Indeed, the leading residue of any rational $\mathbf Q_q$ factor is $p$-prime; if $b=0\bmod p$ the extra factor $1-\zeta_p^a$ has $p$-primary part $\zeta_p^{a/2}$. Its quotient by this root has Frobenius equal to minus itself, so its square is in $\mathbf F_q^\times$. Here $a\ne0$ for a genuine nonzero marked point on the component line.

Set $B_1^\#(x)=\{x\}-1/2$ for $x\notin\mathbf Z$ and zero on integers. For integer lifts of a label write $t=\zeta_p^a\rho^b$ and $n=\lfloor b/p\rfloor$. Up to the $p$-prime factors just described, the balanced theta $\Sigma(t)=t^{-1/2}\Theta(t)$ has leading phase
$$
 \zeta_p^{a(-n-1/2+\boldsymbol1_{p\mid b}/2)},\qquad
 a(-n-1/2+\boldsymbol1_{p\mid b}/2)=a B_1^\#(b/p)-ab/p.           \tag{5}
$$
This follows from the theta shift formula and the definition of its product on the annulus $0\le v(t)<v(Q)$; at positive intermediate valuation its leading factor is one. In the signed sum over $(u,v),\pm$, use the sums and differences of the same integer lifts of the four input labels. The contribution of $ab/p$ vanishes identically: the sum for a pair is twice the sum of the singleton products, and the signed tuple cancels them. Thus the phase of the cross-ratio is given by the signed sum of the first term on the right of (5). That signed sum is $p$-integral even though a single term may have denominator $p$.

We now prove that the high projected packet has **trivial $p$-primary residue**, even at an inert pole satisfying just $q=-1\bmod p$. Lift $a,b$ to $\mathbf Z_p$-linear maps on $\mathcal O_{K_0}$, and the four labels to units with their specified reductions. Such lifts can be used in (5): approximate each of the four coordinate pairs mod $p^2$ by integers before taking sums and differences. This precision suffices for the final exponent mod $p$, including terms initially of denominator $p$. For an individual signed sum/difference $\xi$ of the chosen lifts, write $\xi=[z](1+p y)$ with $z\ne0$. After scaling the labels by $[r]$, the term to project is $a([r]\xi)B_1^\#(\langle b(rz)\rangle/p)$. Replacing $\xi$ by $[z]$ in the first factor changes its $j=-2$ projection modulo $p$ by a constant times
$$
                 \sum_{x\in k^\times}x^2 a(x\bar y)b(x)=0 .
$$
Indeed $p B_1^\#(\langle s\rangle/p)=s\bmod p$, including $s=0$. The two linears are linear combinations of $x,x^p$, and the resulting exponents $4,p+3,2p+2$ are positive and below $N$. The $b$ residue in the other factor was unchanged. Therefore the projected result for each $\xi$ is $[z]^{-2}$ times the one common, integral coefficient modulo $p$.

That coefficient factors exactly as
$$
 C_{-2}=\frac1N\left(\sum_{t:\,b(t)=1}[t]^2 a([t])\right)
          \left(\sum_{s=1}^{p-1}[s]^3(s/p-1/2)\right).              \tag{6}
$$
The second factor is $p$-integral because $\sum s^4=0\bmod p$. The first vanishes mod $p$ since $t^2a(t)$ restricts to a polynomial of degree at most three on the affine line $b(t)=1$. Thus $C_{-2}=0\bmod p$. Frobenius, or the same computation conjugated in the coefficient ring, proves the assertion for $-2p$. Using the rational projector to the sum of these two angles gives a genuine assertion in the local completed multiplicative group, where each original cross-ratio's $p$-primary residue lies in $\mu_p$. The low packet's $p$-primary residues lie in $\mu_p$ by (5), without needing them to vanish. These statements persist in the actual field on extending the split Tate comparison. More intrinsically the original Kummer coordinates differ from the split model by one common quadratic change; choose as comparison field the compositum of their torsion fields, of prime-to-$p$ degree over the original, with the same rational uniformizer input throughout.

## Global class or a genuine shallow pole

Use the original ordinary-class theorem's local $p$ computation with the same low and high tuple packets. Their logarithms in the good own-prime model do not depend on integrality at the other places. Write $d_{\rm low}=h-1$, $d_{\rm high}=h$. The locally normalized packets have a nonzero Hilbert symbol at the unique $p$-place for suitable true combinations of tuples, because the unit Bernoulli hypothesis gives the nonzero endpoint pairing in (5) of that theorem.

Work globally in the $p$-completed multiplicative group of units away from primes over the true poles. Valuations (4) are divisible by $p^{d_i}$ for both packets. Suppose both packets could globally be divided by their respective $p^{d_i}$ in this group. As in the integral case the rational normalizer projectors kill the $p$-torsion at the own prime, so their global roots have the prescribed local classes there. At a prime outside the poles and $p$, the two roots are units and have zero tame Hilbert symbol. At a deeper pole (4) gives both roots' valuations divisible by $p$; in the quotient by $p$th powers both are again represented by units, so their symbol is zero.

At a shallow pole under (1) the residue multiplicative group of $\mathbf Q_q(\mu_p)$ contains $\mu_{p^{h+1}}$. The two normalized roots at any place in the comparison field have $p$-primary residue components of order at most $p^h$ after the rational valuation factor is removed. Indeed the low raw residue has order at most $p$ and its root has order dividing $p^h$; the high raw residue is trivial and its root also has order dividing $p^h$. To see this without choosing a nonrational uniformizer after a ramified quadratic twist, (4) says the $q$-normalized valuations on the split Tate side are multiples of $p^{d_i}$ in $\mathbf Z_p$. Divide out the corresponding powers of the same rational $q$ for each root in the $p$-completion. This leaves units whose $p^{d_i}$ powers have exactly the residues analyzed in (5)–(6). The decomposition into valuation and the $p$-primary part of the residue commutes with inclusion except for the choice of uniformizer, which has just been fixed. All resulting root-of-unity components are $p$th powers by (1); possible root choices of order dividing $p^{d_i}$ are included. Thus modulo $p$th powers the two roots belong to the same line generated by $q$. Their tame Hilbert symbol is zero by alternation. Restriction to the comparison field scales a local Hilbert value by a $p$-adic unit, so it is zero already in the actual completion.

Hilbert reciprocity now contradicts the nonzero own-prime symbol. Hence for at least one packet the largest global divisibility exponent $a_i$ in the indicated group satisfies $a_i<d_i$. After dividing globally by $p^{a_i}$, one obtains nonzero Kummer classes. Their valuations at all true poles are multiples of $p$ by (4) and $v_p(m_q)\ge h$; at every other finite place away from $p$ they are units. Hence their degree-$p$ Kummer extensions are unramified away from $p$, and they split at $p$ by the remaining local divisibility there. Projection to the irreducible packet gives the stated mirror quotient. This step uses actual global elements with valuations divisible by $p$, and does not require their divisors to be zero. At $h=1$ the low packet has $d_{\rm low}=0$, so the high packet gives the failure and the quotient is $V_{p+3}$. All arguments are symbolic.

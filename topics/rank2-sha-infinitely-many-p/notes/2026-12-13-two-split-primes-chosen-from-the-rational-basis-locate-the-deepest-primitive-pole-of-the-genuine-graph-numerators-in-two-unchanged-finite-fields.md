# Two split primes chosen from the rational basis locate the deepest primitive pole of the genuine graph numerators in two unchanged finite fields

Let $p$ be a sufficiently large strong split study prime for $A=E_{225}$ over $K=\mathbf Q(\sqrt{-3})$. Fix an integer $L\ge1$ and the two original independent rational points $P_1,P_2$, forming the primitive opposite CM basis at $p$. Two good degree-one split primes $\mathfrak l_1,\mathfrak l_2$ can be chosen using just $p,L$, the old markings, and the two points. For every $L/2<b\le L$ the same two finite fields, one per prime, suffice for the following test on the original centered numerators $Y_b^0$.

At a chosen prime set $N=p^b$. Use a suitable $H$ from the fixed pair $P_1,P_2$ as below and test the points
$$
                R=[c](Y_b^0+[Na]H),\qquad a\in\mathbf Z,               \tag{1}
$$
where $c$ is one positive integer for this prime with $c\equiv1\bmod p^L$ that kills the entire prime-to-$p$ subgroup in its single finite field. Ask whether any $R$ reduces to a doubly primitive point of $A[N]$. A positive answer gives a primitive pole of the [actual doubling correction](2026-12-13-all-native-prime-power-numerators-on-one-rational-line-have-simultaneous-independent-doubling-corrections-and-force-asymmetric-deep-frobenius-congruences-at-their-primitive-poles.md) at the source $P=R-[N]U$, which has the same ordinary $N$-Kummer class as $Y_b^0$. Here $U$ is the fixed old torsion translation. Testing $a$ modulo $p^{2L-b}$ suffices.

Write $\nu_p$ for the genuine strict-class content, infinite for infinite usual primary. If $\nu_p<L/2$, the **largest** successful $b$ over the two fixed places is exactly $L-\nu_p$. If $\nu_p\ge L/2$, there is no successful $b$ in the interval. The construction does not require knowing the strict logarithm relation between $P_1$ and $P_2$.

## Choosing the places before the graph points

Use the connected embedding and write $x=\psi_A(\mathfrak l)$, $y=\bar\psi_A(\mathfrak l)$. Require the old field for $U$ to split and at both primes impose
$$
  \omega(x)\ \text{of order }p-1,\qquad
           v_p(x^{p-1}-1)=L,\qquad v_p(y-1)=2L .                        \tag{2}
$$
For $i=1,2$ choose the opposite rational point Kummer row at $\mathfrak l_i$ to be the $i$-th coordinate line modulo $p$: the reduction of $P_i$ has nonzero opposite Kummer coordinate, and that of the other point has coordinate zero. This requirement is unchanged by scaling the local basis.

The CM units at $p$ range independently under the old splitting conditions. The two opposite Kummer coordinates for the rational points on the absolute commutator range independently modulo $p$. Indeed any linear relation between their restrictions would inflate to the abelian quotient, whose first cohomology in the nontrivial residual coefficient is zero by the central-scalar argument. Such a relation contradicts the primitive rational-point basis in the opposite CM coefficient. This is the two-point argument for the [rational strict reference tower](2026-12-13-all-original-stickelberger-division-fields-descend-from-one-sided-unramified-strict-kummer-extensions-of-the-two-fixed-rational-points.md). Thus one can impose both rows separately on their prescribed abelian Frobenius classes. Finite Chebotarev gives positive density for each choice at degree-one primes of $K$, with all conditions involving only a finite extension. In (1) take $H=P_i$ at $\mathfrak l_i$.

Let $q=\operatorname{Nm}\mathfrak l_i$. At each level considered, the full $N$-torsion field, including $U$, has residue degree exactly $p-1$ over $\mathfrak l_i$ since $b\le L$ in (2). The finite field for all these levels is $k_i=\mathbf F_{q^{p-1}}$. Its connected and opposite $p$-primary groups are cyclic of orders $p^L,p^{2L}$, respectively, by (2). The point $H$ generates the opposite primary after projection: the unit Kummer coordinate over $\mathbf F_q$ makes its order there $p^{2L}$ on that line, and the further degree is prime to $p$. Its connected primary is zero because $x\not\equiv1\bmod p$ and $H$ is rational over the smaller field. Choose $c$ by the Chinese remainder theorem using the prime-to-$p$ exponent of $A(k_i)$.

## When a doubly primitive label occurs

Let $\eta_i$ be the valuation of the unramified Kummer localization of the primitive strict reference combination at $\mathfrak l_i$, truncated at $2L$. These numbers need never be computed. The two complementary coordinate lines and the primitivity of the strict combination imply
$$
                              \min(\eta_1,\eta_2)=0 .
$$
The [exact relative Frobenius formula](2026-12-13-the-exact-unrestricted-external-frobenius-distribution-and-simultaneous-size-budget-for-the-native-ordinary-division-fields.md) identifies the connected order of the class of $Y_b^0$ modulo $p^b$ in $A(k_i)$ as $p^{(b-\nu_p-\eta_i)_+}$. Its opposite component is divisible by $p^b$. Including the old field does not change either statement.

If $\nu_p+\eta_i<b$, the actual connected primary of $Y_b^0$ has order exactly $p^{L-\nu_p-\eta_i}$ in the cyclic group of size $p^L$. If $\nu_p+\eta_i\ge b$, its order is at most $p^{L-b}<p^b$ since $b>L/2$. The connected primary is unaffected in order by (1), because $H$ has zero connected primary and $c$ is a $p$-unit.

On the opposite cyclic group, $Y_b^0$ is a $p^b$-multiple and $H$ is a generator. Hence $Y_b^0+p^b aH$ attains every element of the $p^b$-multiple subgroup as $a$ runs modulo $p^{2L-b}$. This subgroup contains elements of order exactly $p^b$ since $b\le L$. Multiplication by $c$ preserves that order and removes all prime-to-$p$ components. It follows that a doubly primitive label occurs at $\mathfrak l_i$ exactly when
$$
                              b=L-\nu_p-\eta_i
                    \quad\hbox{and}\quad b>L/2.                         \tag{3}
$$
When this happens the equality of the reduction with a label produces a genuine pole, since $R$ has order $p^b$ on both lines and $W_0=[N]U$ has old order. The source point $R-W_0$ is nontorsion in this case: the original nonzero $N$-Kummer class of $Y_b^0$ cannot be torsion on the graph field, and adding a rational multiple of $H$ cannot cancel its nontorsion anti-invariant component. Equation (3) and the minimum of the two local valuations prove the assertions. The calculation is exact at every finite precision, but it does not ensure that successful depths occur as the study prime varies.

# Opposite central characters and simultaneous local triples in deep B2

Assume [the coarse ordered block hypotheses](R2119-coarse-ordered-blocks-and-two-explicit-descent-classes-when-nine-divides-p-plus-one.md) and $k=0$. Thus $9\mid p+1$ and the two actual rational points $Q_i$ on $E_i:y^2=x^3+\xi_i^2$, $\xi_i=d^2p^{-i}$, have trivial projected classes $c_i$. Write $P_i=(0,\xi_i)$, $M=\mathbf Q(\omega)$ and $\pi=1-\omega$.

**Theorem.** The rational three-Kummer classes of $Q_i$ have unique representatives in cohomology from additive characters $\psi_i:G_{\mathbf Q}\to\mathbf F_3$ times $P_i$. One has
$$
                  \psi_++\psi_-=0,\qquad
                 \psi_i|_{G_{\mathbf Q_2}}=\psi_i|_{G_{\mathbf Q_p}}=0 .
$$
Outside three, a common ramification prime must satisfy
$$
        q\nmid6p,\qquad 3\nmid v_qd,\qquad q=1\bmod3,\qquad
                               p\in\mathbf Q_q^{\times3}.
$$
Thus both points are local triples at two and $p$. Either both are global triples or neither is. If they are not, at least one prime of the displayed type exists.

## 1. A simultaneous division with a fixed sign

Work over $M$ on each twist. The $\pi$-descent is the class of $y-\xi_i$, which is $c_i^2$ away from the origin by the equation, and trivial at the origin. Thus choose $U_i\in E_i(M)$ with $\pi U_i=Q_i$. The identification on $A:y^2=x^3+1$ uses the real cube root of $\xi_i$ as before. For complex conjugation $c$ we can and do require
$$
                           c U_i=-[\omega]U_i .
$$
Indeed the difference from this identity lies in $\langle P_i\rangle$, since $\bar\pi=-\omega^2\pi$. Translating by $bP_i$ changes that difference by $2bP_i$, so the normalization is unique. With $\bar\pi V_i=U_i$ a further division, $3V_i=Q_i$. For $g\in G_M$ the differences $gV_i-V_i$ belong to the line of $P_i$. The same holds for $c$ because $\pi cV_i=-[\omega]U_i=\pi V_i$, and then $cV_i=V_i$ by $c^2=1$. These differences therefore give an additive rational character times $P_i$. The resulting map on rational cohomology from this line is injective by $\mu_3(\mathbf Q)=0$ in additive notation and the exact sequence
$$
                0\to\langle P_i\rangle\to E_i[3]\to\mu_3\to0 .
$$
It is injective also locally at two and at $p$, both inert.

On $A$ we have the **point identity**
$$
                              U_++U_-=L_0 .                       \tag{1}
$$
Indeed applying $\pi$ gives $S_0$ on each side by the coarse block identities. The difference in $\langle P\rangle$ is fixed by complex conjugation, but also takes its negative by the normalizations and $cL_0=-[\omega]L_0$. This proves (1).

## 2. Local comparison and exact cancellation

At two, $E_i(\mathbf Q_2)/3$ has order three: the formal subgroup is uniquely three-divisible and the group has exactly three rational three-torsion points since $\mu_3(\mathbf Q_2)$ is trivial. The image of $P_i$ generates the quotient because its projected class is $[2\xi_i]$ of valuation one modulo three ($d$ is a dyadic cube and $p$ is odd). This extended value follows from $x^3=(y-\xi_i)(y+\xi_i)$ and the square relation for the projected class. Therefore $c_i=0$ implies $Q_i$ is a local triple and $\psi_i$ is zero at two.

At any $q\nmid6p$ with $3\mid v_qd$, scaling the twist by a cube gives good reduction there. The rational three-Kummer class is unramified by the prime-to-$q$ étale division map. Its character is unramified as well, since the three-torsion action on inertia is trivial. At any prime different from three inert in $M$, a rational additive cubic character is unramified by tame inertia and Frobenius conjugation.

Now take a split $q\nmid6p$ with $3\nmid v_qd$, and a place of $M$ over it. Fix compatible embeddings and real-root identifications before reduction. Both $Q_i$ reduce to $O$ on $A$ by the coarse block theorem. Thus $\bar U_i=r_iP$ with $r_i\in\mathbf F_3$. By (1) and $\bar L_0=O$ we have $r_++r_-=0$. Put $a_i=2\xi_i$. The local characters on the full decomposition group satisfy
$$
                        \psi_i=-r_i\chi_{a_i},                   \tag{2}
$$
using the Kummer exponent over $M$ in the $\omega$ convention. To see this, the point
$$
             R_i=\bigl(-(\sqrt[3]{2\xi_i})^2,(1+2\omega)\xi_i\bigr)
$$
has $\pi R_i=-P_i$, $\bar\pi R_i=P_i$ by the addition formula. It transforms by $gR_i-R_i=-\chi_{a_i}(g)P_i$. The point $U_i-r_iP_i$ is in the formal group after identification with $A$ over a good local extension. It has unique formal $\bar\pi$-division since $q\ne3$. This division is rational over the original completion of $M$: the formal subgroup after identification is stable under its Galois action, the extra twisting automorphisms being powers of $[\omega]$. Uniqueness gives descent. Thus the only character is the one in (2).

As $v_q(a_i)=2v_qd$ for both signs, the sum of the two characters vanishes on inertia there. We have shown $\psi_++\psi_-$ is unramified outside three. By Kronecker–Weber it is a multiple of the unique cubic character of conductor nine. That character is nonzero on Frobenius at two, whereas both actual characters vanish there. This proves exact cancellation globally, without any calculation of their individual wild conductors at three.

## 3. Consequences

If a split defect prime ramifies, then $r_+=-r_-\ne0$ by (2). Exact cancellation on its **full** decomposition group now gives $\chi_{a_+/a_-}=0$. This ratio is $p^{-2}$, proving the claimed local cubic condition. If no such prime ramifies the argument at two kills each character separately.

Finally any rational character of order dividing three is a sum of local Dirichlet factors of conductor nine and of conductors the split ramification primes away from three. The factor at nine vanishes on $p$ since $p=-1\bmod9$, and every other factor vanishes on $p$ by the local cubic condition just proved. Each character is unramified at $p$ and hence trivial there. The assertions about divisibility now follow from the Kummer sequence and the injectivity on the rational line.

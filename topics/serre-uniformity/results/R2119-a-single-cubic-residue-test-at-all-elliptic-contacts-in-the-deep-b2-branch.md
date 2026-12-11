# A single cubic residue test at all elliptic contacts in the deep B2 branch

Keep the integral B2 hypotheses with $9\mid p+1$, $J=1728-3u^2$, and use $k,m',B_j,L_j,Q_i$ of [the coarse ordered block theorem](R2119-coarse-ordered-blocks-and-two-explicit-descent-classes-when-nine-divides-p-plus-one.md). In particular $3\mid m'$ and $2\mid m'$.

**Claim.** If $k\ne0$ then
$$
      p\in\mathbf Q_q^{\times3}
          \quad\text{for every }q\nmid6p\text{ dividing }J(J-1728).
$$
This includes contacts of any multiplicity. In fact, if this local condition fails, every coarse $L_j$ and both $Q_i$ reduce to $O$ on $A$ at $q$, whether or not $k$ is assumed nonzero.

Suppose $p$ is a noncube at such a prime. Then $q=1\bmod3$ since every unit is a cube at an inert prime away from three. At a contact with $3\nmid v_q J$ the coarse block theorem already proves the asserted reductions. Otherwise take a good twist at $q$. Indeed the contact with zero has tripled depth if present, and that with $1728$ has even depth by the expression for $J$. The good-twist argument in §4 of [the support theorem](R2119-primitive-three-descent-and-three-possible-pairs-for-the-actual-b2-traces.md) applies. The projective marks and the block labeling are unchanged.

Since $q$ splits in $M=\mathbf Q(\omega)$, Frobenius acts by a rotation in the original nonsplit Cartan. Its projection to the order-three quotient is nontrivial by $V=-[p]$ and the noncube assumption. Thus Frobenius on $p$-torsion is nonscalar, its projective order is divisible by three, and its linear centralizer is the Cartan. We identify the original prime-to-$q$ markings with their good specializations.

At a contact with zero the special order-three automorphism is defined over $\mathbf F_q$. It commutes with Frobenius and therefore lies in that Cartan on $p$-torsion. The automorphism has projective order three, acts freely on the lines, and preserves each block because $3\mid m'$. As in the CM calculation for the coarse ordered blocks, on one such orbit the specialized ordered points are transformed by
$$
                        T\longmapsto[\omega^a]T+bP,\qquad a=\pm1 .
$$
The rotation is nontrivial on necklaces since the order-three automorphism acts as a nonidentity unipotent on three-torsion. The translation is the fixed binary permutation under the marking change. The three values sum to $O$ by $1+\omega+\omega^2=0$ and $3P=0$.

At a contact with $1728$ one must have $q=1\bmod4$. Otherwise the trace would be zero, since the character sum for $y^2=x^3+ax$ cancels in pairs $x,-x$, giving projective order at most two. Now the special automorphism $\iota$ of order four is defined over $\mathbf F_q$ and hence belongs to the Cartan. Its projective order is two, and each block splits into $m'/2$ pairs. On the ternary necklaces it acts trivially: its determinant is one, so its permutation belongs to the cyclic group of order three, and its projective square is trivial. On the three nonzero binary points it transposes two. Hence the transported signed point $R_H$ goes to $-R_H$, and on the ordered lifts one has
$$
                         \bar T_{\iota H}=-\bar T_H+bP
$$
for a single $b$ independent of $H$. Indeed the binary Möbius function of the ordered cover goes to a fixed cube root of unity times its inverse, as is seen by cubing and using the sign change. These marking identities also hold at the exceptional values by extension of the ordered lift away from six. The pair sum is $bP$, hence the block sum is $(m'/2)bP=O$.

Both calculations give $\bar L_j=O$ and thus $\bar Q_i=O$. The rational descent class of each point is locally trivial by the defining quotient at the origin. By the exact formula $c_i=i k[p]$ this forces $k=0$ since $p$ is a noncube at $q$. This proves the claim.

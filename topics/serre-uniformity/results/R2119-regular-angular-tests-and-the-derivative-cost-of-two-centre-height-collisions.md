# The derivative cost of collisions at the two-centre levels

Let $p>73$, $p\equiv1\pmod4$, $X=X_{\rm ns}^+(p)$ and $J=\operatorname{Jac}(X)$. Write $R=S(\mathbf F_p)$ for **all** rational supersingular invariants, including $0$ if supersingular. The invariant $1728$ is ordinary here. For the actual bad vectors $\beta_i$ of R54 put
$$
          k=|R|-1-\dim_{\mathbf Q}\langle\beta_i-\beta_j:i,j\in R\rangle .
$$
Use the notation of [the compact-type angular separation theorem](R2119-drinfeld-angular-traces-and-the-derivative-cost-of-compact-height-collisions.md). The odd labels now mean the **regular** pairs $\nu,\nu^{-1}$ on $T=\mathbf F_{p^2}^\times/\mathbf F_p^\times$ with $\nu(\iota)=-1$, where $\iota$ has order two. The unique quadratic character is odd and is omitted. There are $M=(p-1)/4$ remaining unordered labels. Let $b_\nu$ count the characteristic-zero geometric systems at this label in the spectrum of $J$ with $L'(f,1)=0$.

**Theorem (proved).** For sufficiently large $p$,
$$
       b_\nu\ge k/2\quad\text{at every primitive order-$(p+1)$ label},
       \qquad \sum_{\{\nu,\nu^{-1}\}}b_\nu\ge\frac{p-1}{8}\,k.
$$
If any two distinct rational supersingular components have the same actual bad target, every primitive label and at least half of all regular odd labels have an omitted system, whose central zero has order at least three. On the full spectrum the primitive labels together with principal trace compensation give affinely independent vectors on $R$.

## 1. The local trace and the two-centre height

Use the tame normal-crossings calculation of [the two-centre graph](R2119-dyadic-class-separation-and-affine-rank-of-the-actual-bad-height-targets.md), §1, valid also when $p\equiv5\bmod8$. The trivalent component at $i$ has multiplicity $m=(p+1)/w_i$ with $w_i$ equal to one or three. Its three neighbours have multiplicities $1,m/2,(p-1)/2$. The last multiplicity is $m/2-1$ modulo $m$. Thus the same Kummer calculation as in [the compact-type Drinfeld theorem](R2119-simultaneous-rational-drinfeld-projections-and-a-strict-gaussian-height-test.md) gives the normalization
$$
              y^m=t(t-1)^{m/2},\qquad x=y^2/(t-1),\qquad
                      y^2=x(x^{m/2}-1).
$$
Here $m/2$ is odd and the two points at infinity go to the two central vertices. In the character calculation the monodromies are the powers $1,m/2,m/2-1$ of a deck generator. A nontrivial character has multiplicity one on $H^1$ if all three local monodromies are nontrivial and zero otherwise. The first two conditions select odd characters. Since $\gcd(m,m/2-1)=2$, the third removes exactly the quadratic one among these. Inflating to $T$ requires triviality on the order-$w_i$ subgroup. The two graph gradeds have inertia of order dividing two, since inertia fixes the paths as sets and at most exchanges their endpoints. No regular odd label occurs on them.

Therefore for every such regular odd label and every $n$ prime to $p$ the same full-chart calculation as in §1 of the companion angular separation theorem gives
$$
       w_i\operatorname{Tr}(P_i e_\nu T_n\mid \operatorname{gr}_1^M H^1)
           =\sum_{u\in R_i,\,\operatorname{nrd}u=n}\nu([u]).                   \tag{1}
$$
Here $P_i$ is the coordinate projection to $H^1(D_i)$ in the middle monodromy graded and $R_i=\operatorname{End}(E_i)$. We justify the passage to that graded in the presence of graph cycles. For a regular split semistable model the identity component of the Néron special fibre is the generalized Jacobian and its abelian quotient is the product of the component Jacobians. The induced action there computes the action on the middle graded. A difference of two points on the smooth open of a single component has degree zero on every component, so its image in this abelian quotient is exactly the corresponding difference on that component. As in the compact-type calculation choose two lifts on the full Drinfeld chart. For each special kernel the two transported targets are on the very same target component, since on the full chart the map of their reductions is simultaneous multiplication of both coordinates by the nonzero tangent scalar of the isogeny. We may choose the sources avoiding the finitely many exceptions for all these kernels. In particular a kernel with a different target invariant contributes zero on the $i$-coordinate of the abelian quotient. The self kernels give precisely (1) with the same factor $2w_i$ from the choices of special identification. No splitting of the semistable Néron extension is used.

Compensate a supported regular odd direction by a fixed regular principal-series projector on the simple-zero quotient, as in §2 of the companion theorem. By R57 (4.6), or the identical integration on the two-centre paths, the resulting direction $G$ has
$$
      k_i(G)-k_j(G)
        =-\frac{p-1}{p+1}
           \big(w_i\operatorname{Tr}(P_iG)-w_j\operatorname{Tr}(P_jG)\big).
$$
Indeed both parts vanish on graph homology, and the principal component has zero partial trace on the $D_i$ by [the principal-series theorem](R2119-the-regular-principal-spectrum-has-constant-bad-height.md). This comparison is independent of a choice of common additive height constant.

## 2. The angular count

On the augmentation subspace $\sum_i c_i=0$ use the ternary series $\Theta_c$ of the companion theorem. Their independence for these rational indices follows verbatim by the odd-class approximation and optimal-embedding count as every $w_i$ is odd. On the actual kernel of dimension $k$, the matrix of the linear functionals
$$
               c\longmapsto\sum_i c_i w_i\operatorname{Tr}(P_i e_\nu T_n)
$$
has rank at most $b_\nu$ for each fixed label, by (1) and trace compensation. The first index $m$ of a nonzero $\Theta_c$ is positive. The exceptional possibility $m=3$ is detected at every regular odd label, since the fourth coefficient is zero in the absence of the supersingular Gaussian invariant. If $m=4n$ the $n$th test sees the nonzero coefficient with sign minus, for all labels. For $m=4n-1\ge7$ the only test needed at $n$ is
$$
              C_m(\nu(t)+\nu(t)^{-1})-C_{m+1},
                 \qquad C_s=[q^s]\Theta_c,
$$
where the class $t$ coming from trace one and norm $n$ has order $q$ outside $1,2,3,4,6$. All earlier tests vanish. This is exactly the trace decomposition of §4 there.

The two primitive label test with $h\equiv3\bmod8$, $h\equiv4\bmod9$ and $h\equiv2\bmod l$ for primes $l\ge5$ dividing $p+1$ still works, as $\gcd(h\pm1,p+1)$ divide four and six in the indicated order. Thus the two primitive labels jointly give an injection, proving the first rank estimate and the full-spectrum assertion.

For the count over all odd labels before dropping the quadratic character, $q/\gcd(q,2)\ge5$ since $4\nmid p+1$. At least three fifths of the characters therefore detect the test. Dropping the quadratic one and identifying inverse pairs leaves at least half the $M$ labels for large $p$. For the regular principal compensator in this argument, when $p\equiv1\bmod8$ one can use order four. When $p\equiv5\bmod8$ and $p>5$, use an odd prime divisor of $(p-1)/2$, as in the proof for the toric multiplicities. Use the same echelon basis by increasing first index as in the companion theorem. For each group at a common $n$, either there is a single row detected by at least $M/2$ labels, or there are two rows and the one with $m=4n$ is detected by all $M$. At each label choosing one detected basis row per detected group gives independent images by the vanishing of all earlier tests. Summing proves the second rank estimate. Taking the difference of two coordinate vectors gives the stated collision criterion.

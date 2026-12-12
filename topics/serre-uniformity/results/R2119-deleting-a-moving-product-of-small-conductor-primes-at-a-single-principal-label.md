# Deleting a moving product of small conductor primes at a single principal label

**Theorem (proved).** Use the hypotheses and notation of [the single-label theorem at a true pole](R2119-linear-irreducible-singular-support-on-a-single-odd-principal-type-at-a-true-pole.md), with $0<\epsilon<1$ and $\operatorname{ord}\alpha\ge p^\epsilon$. Let $U$ be the set of order conductor primes away from $2p$ and $h=h_K$. For any subcollection of $U$ with product
$$
                         Q\le p^{\epsilon/(10^5h)}
$$
the remaining primes of $U$ must account for failures on at least $c_K p/Q^5$ lines at this one label. Under the double binary sum condition of that theorem at most one of those lines is reducible at the chosen place over two. The estimate is uniform over the subcollections. In particular one may omit three whenever present, or any fixed finite set.

## 1. A one-sided comparison

Use the same angular list, the odd character and the two-primary indicators of the single-label theorem; the full label $\Theta$ has local kernel size $g\le144$. Keep the conductor factors at $Q$ in the **left** initial columns. Remove only $U\setminus\{q:q\mid Q\}$ by inversion on the corresponding good residual summands. On the right take the ordinary maximal-order dual columns, with all positions and indicators. No condition on their characteristic-zero support is needed: the retained left columns after inversion are zero on the good part because of the true-pole argument of §1 there. Hence the rank with any prime-to-$2p$ spherical insertion is bounded above by the total failing dimension for the remaining primes. Restoring the omitted left angular positions costs at most
$$
                         p^{1-\epsilon/2+o(1)} .                     \tag{1}
$$

Inverting the odd angular Fourier coordinates on both sides as in §2 there, every kept factor on the left contributes $T_q$ or $T_q$ minus two label translations at a split prime. These are the very same indicator shifts and odd character multipliers of [the lowering calculation](R2119-a-quadratic-conductor-obstruction-in-characteristic-two-at-every-inert-level-three-modulo-four.md), now written in physical labels. Thus with $T_n$, $(n,2pQ)=1$, as insertion, the leading norm list is $nQ$ with coefficient one; every lower list has norm $nQ'$ for a proper divisor $Q'\mid Q$, with translated labels. There are at most $3^{\omega(Q)}$ lists. The operators on opposite models are adjoint by trivial central character.

## 2. One small representative and rational lifting

Choose $\beta$ in the Hurwitz order with primitive residue at two as in [the characteristic-two graph lemma](R2119-the-two-ramified-ideal-contributions-in-characteristic-two.md), and moving every odd ramified line modulo its prime, with unit determinant there. Every prime of $Q$ is unramified in $K$. At $q\mid Q$ prescribe an integral matrix modulo $q^2$ of determinant valuation exactly one, primitive when $q$ is inert and with all four entries units in the diagonalizing basis when $q$ splits. In the latter case take rows $(1,1),(1,1+q)$. These conditions use ordinary integral conjugations at split places. By the Chinese remainder theorem, using least representatives of the four coordinates in a fixed basis, one can achieve
$$
                 \|\beta\|\ll_K Q^2,\qquad
                 \mathrm{Nrd}(\beta)=n Q\ll_K Q^4 .
$$
Here and below the coordinate norm is archimedean. The dyadic residue excludes both normalizer components and $n$ meets the coprimality requirement for large $p$.

Use the class representatives of [the three-index proof](R2119-three-fixed-hecke-indices-separate-the-whole-ideal-class-sum.md), fixed independently of $Q$. For any competing graph $g'=b_j y b_i^{-1}$ of any list, clear fixed denominators. Its coordinates are $O_K(Q^2)$ by definiteness. An identity of shifted projectivities against $\beta$ gives
$$
                             g' t=r\beta,\qquad t,r\in K
                                                                    \tag{2}
$$
first modulo $p$, with the projective shifts on the two input and output planes. The four-by-four linear system in the two coordinates of each of $t,r$ has integer entries $O_K(Q^2)$ after clearing fixed denominators. Its determinant is $O_K(Q^8)<p$, hence zero over the rationals. Its rank is at least three since the two quadratic planes could coincide only if $\beta$ normalizes $K$. The nonzero three-minor remains nonzero modulo $p$. Cofactors therefore give a lift of the required line with integral $t,r$ of sizes $O_K(Q^6)$, using a fixed integral quadratic basis. Both are units at $p$ since their nonzero norms are $O_K(Q^{12})<p$.

For a lower list put $X=(r)\mathfrak a_j^{-1}$ and $Y=(t)^{-1}\mathfrak a_i$. Equation (2) implies $\mathrm N(XY)=Q'/Q$ and local integrality of $X\beta Y$ in the generator sense of the three-index proof. At a prime dividing $Q/Q'$ this is impossible. At an inert prime both local ideals are rational powers times units and $\beta$ is primitive. At a split prime all four entry valuation sums must be nonnegative, whereas their total is $-2$. This excludes every lower identity regardless of the translations.

For a leading identity the two matching labels imply, as in §3 of the three-index proof, that $r^h/\lambda_j$ and $t^h/\lambda_i$ reduce into the kernel of the local angular character, where $\mathfrak a_i^h=(\lambda_i)$. Raise each to the power $g$ and clear fixed denominators. Its coefficient on the nonrational basis vector vanishes modulo $p$ and is bounded by
$$
                         O_K(Q^{6hg})<p .
$$
Thus both powers are rational, forcing $X,Y$ conjugation-stable. This direct height test replaces the three disjoint split supports when the norm list varies. The stable count of §4 of the three-index proof applies with the dyadic correction of the characteristic-two graph lemma. All identities give the same norm ratio. After exact orbit cancellation the coefficient is $-3$ times the common radial weight.

## 3. Counting against all other edges

There are $O_K(Q^5)$ graphs altogether, counting repetitions from all translations. Indeed the number of norm-$m$ Hurwitz elements modulo signs is at most $12\sigma_1(m)$ by the ideal count at odd norm, and $3^{\omega(Q)}\max_{m\ll_K Q^4}\sigma_1(m)\ll_K Q^5$ by the divisor bound. Each graph has at most $g^2$ shift pairs for a match of the two labels, and each nonidentity costs at most two directions. Thus all but $O_K(Q^5)=o(p)$ directions of $\beta$ give surviving entries. No normalizer can give an identity against $\beta$, so possible unit denominators on normalizer orbits have no effect on these entries. There are $\gg_K p$ nonzero rows, and a column has at most $O_K(Q^5)$ possible rows. A column basis covers the nonzero rows. This proves the claimed lower bound, since (1) is $o(p/Q^5)$. The assertion on reducibility is [the binary sum theorem](R2119-one-reducible-line-from-two-binary-sums-in-the-dyadic-sign-module.md).

# The exact linear projective height and local distance of the original ordinary mass vector on one fixed rational line

Let $A:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, $\mathcal O=\mathcal O_K$, $f=90$, and $G$ the original primitive elliptic function. Choose at least two nonzero CM integers $a_1,\ldots,a_r$ distinct modulo the units, and an original rational nontorsion point $P$. Write
$$
 h_i(X)=G([a_i]X),\qquad c_i=h_i(P),\qquad
 \lambda_\pi=\bar\pi\,t_f(\pi),\qquad
 m_i(\pi)=c_i-\lambda_\pi^{-1}h_i([\pi]P).
$$
Here $(\pi)$ is either prime over a good split rational $p$, and $m_i$ is the exact algebraic unit mass of the original source translated through $[a_i]P$, as proved in the [ordinary-order theorem](2026-12-13-the-exact-generic-logarithmic-order-of-two-multiplier-combinations-at-arbitrarily-many-actual-translates-of-the-original-cm-point.md). Put
$$
 D=\deg\left(\bigvee_{i=1}^r[a_i]^*\operatorname{div}_\infty G\right).
$$
The join of effective divisors takes the maximum multiplicity at each point. Assume $\mathbf c=(c_i)_i\ne0$. With the absolute logarithmic projective height and the canonical height for $(O)$, for **every** sufficiently large split $p$ one has
$$
 h([m_1(\pi):\cdots:m_r(\pi)])
                     = Dp\,\hat h_{(O)}(P)+O(\log p).                 \tag{1}
$$
There is no auxiliary constant coordinate. In particular common scalings, even depending on $p$, leave this linear growth intact. Changes by invertible projective matrices of coefficient height $o(p)$ preserve the leading coefficient as well.

There is a simultaneous formula at the study prime. Suppose the map $X\mapsto[h_i(X)]_i$ has nonzero differential at $P$, in addition to $\mathbf c\ne0$. Both requirements can be met by replacing any chosen original rational nontorsion point by one fixed positive integer multiple. Let $\xi_\pi$ be the CM lift of the Frobenius endomorphism of $A$ at $(\pi)$, using the connected marking, so it is an associate of $\pi$. Put $v=v_\pi(\log_A P)$, using the extension of the formal logarithm to $A(K_\pi)$, and $s=v_\pi(\lambda_\pi-1)$. For all sufficiently large split primes,
$$
 \begin{split}
 \min_i v_\pi(m_i(\pi))&=\min(v,s),\\
 v_\pi\operatorname{dist}\big([m_i(\pi)]_i,[c_i]_i\big)
                       &=\max(0,v-s).                                \tag{2}
 \end{split}
$$
In (2), the second line denotes the nonnegative exponent of the projective chordal distance, so that for primitive integral coordinate vectors it is the minimum valuation of their two-by-two minors. Both equations include the case $\lambda_\pi\equiv1\bmod\pi$. Away from that congruence the local intersection exponent is exactly $v_\pi(\log_A P)$ even though the global height has size $p$.

## Degree of the actual pencil

All $h_i$ are regular at $P$ because their poles are torsion. They are even, since $G$ is invariant under the six CM units. They descend via $x:A\to\mathbf P^1$, of degree two, to rational functions $H_i(x)$ over a fixed number field. The join of their pole divisors there has degree $d=D/2$: pullback multiplies each local multiplicity by one common ramification index, so it commutes with the join. Choose a homogeneous binary form $B$ of degree $d$ cutting out the joined divisor, and write the $H_i$ as $A_i/B$ in forms of that degree. At every zero of $B$ at least one $A_i$ is nonzero. Moreover the $H_i$ are linearly independent, even modulo constants. In any putative relation choose an index $i$ maximal under divisibility among nonzero coefficients. The pole at the lattice point $-\Omega/(fa_i)$ can occur for another index $j$ only if $a_i\mid a_j$. Distinct associate classes make that impossible.

Consider the projective pencil
$$
        \phi_\lambda(x)=[A_i(x)-\lambda c_i B(x)]_{i=1}^r.           \tag{3}
$$
It has no base point for all but finitely many values of $\lambda$. At $B=0$ this was already verified. Else a base point must satisfy $H_i(x)=\lambda c_i$ for all $i$. Since $\mathbf c\ne0$ and the functions are independent, one of $c_jH_i-c_iH_j$ is nonzero. Its zeros supply only finitely many possible $x$, each giving at most one $\lambda$. The degree of (3) as a base-point-free linear series is therefore $d$ for every other $\lambda$. Also $X\mapsto[h_i(X)]_i$ is nonconstant. Over characteristic zero it is unramified onto its image at the generic point, so only finitely many points need be avoided for the conditions on $P$ in (2).

For clarity the height constant in (3) is uniform:
$$
             h(\phi_\lambda(x))=d\,h(x)+O(1+h(\lambda))               \tag{4}
$$
outside the finite exceptional set of parameters, enlarged if necessary. The upper bound follows by evaluation of the forms. For the lower bound, over the function field of $\lambda$ those forms have no common projective zero. Hence sufficiently high fixed powers of each of the two coordinate variables lie in their homogeneous ideal. Clearing denominators in the two identities gives a fixed nonzero polynomial $R(\lambda)$ multiplying the coordinate powers, with right sides homogeneous combinations of the forms whose coefficients are fixed polynomials in $\lambda$. Apply the local triangle inequalities at $x$, choosing the larger coordinate at each place, and sum; the product formula removes $R(\lambda)\ne0$, and all coefficient heights contribute $O(1+h(\lambda))$. This proves (4). Since $|\lambda_\pi|=\sqrt p$ at a complex embedding, the exceptional parameters affect only finitely many $p$, while $h(\lambda_\pi)=\tfrac12\log p$. The standard canonical height comparison gives $h(x([\pi]P))=2p\hat h_{(O)}(P)+O(1)$. Substitution in (4) proves (1). The projective-matrix assertion follows by the elementary height inequalities for a matrix and its adjugate, in fixed dimension.

The degree $D$ is explicit. Let $d_f=|(\mathcal O/f)^\times|$. The original pole divisor is reduced on the $d_f$ primitive $f$-torsion points. For a nonempty set $I$ of indices the common pole support of all $h_i$, $i\in I$, has cardinality zero unless $v_{\mathfrak q}(a_i)$ is independent of $i\in I$ at every $\mathfrak q\mid f$. When this condition holds its cardinality is
$$
                    d_f\,N\big((a_i:i\in I)\big),
$$
where the ideal generated by the $a_i$ is their ideal gcd. Indeed at $\mathfrak q\mid f$ the component of the pole point must have exact order $\mathfrak q^{v_{\mathfrak q}(f)+v_{\mathfrak q}(a_i)}$. At other primes it can have any order dividing the common gcd there. Multiplication of the local counts proves the formula. Inclusion–exclusion now gives $D$. For pairwise coprime $(a_i)$ prime to $f$ this reduces to $D=d_f(1+\sum_i(Na_i-1))$.

## Exact study-place intersection

At the connected good split prime the reduction of $[\xi_\pi]$ is the $p$-power Frobenius, so $[\xi_\pi]P-P$ is formal. The invariance under units implies $h_i([\pi]P)=h_i([\xi_\pi]P)$. At all large such primes
$$
         v_\pi\big(t([\xi_\pi]P-P)\big)
              =v_\pi\big((\xi_\pi-1)\log_A P\big)=v
$$
because $\xi_\pi-1$ is a local unit and the formal logarithm has isometric leading parameter on $\pi\mathcal O_{K_\pi}$. The displacement is nonzero by nontorsion, hence $1\le v<\infty$. The fixed vector $\mathbf c$ is integral and primitive at all but finitely many places. In the translated formal coordinate write
$$
      (h_i(P+Z))_i=\mathbf c+\mathbf b\,t(Z)+O(t(Z)^2).
$$
The coefficients are integral at all but finitely many places since the functions are regular at $P$. By the differential hypothesis some minor of $\mathbf c,\mathbf b$ is a fixed nonzero algebraic number and is a unit at all but finitely many places. The exact minors satisfy
$$
 \lambda_\pi(m_i c_j-m_j c_i)
           =c_i h_j([\xi_\pi]P)-c_j h_i([\xi_\pi]P).
$$
Since $\lambda_\pi$ is a study-place unit, their minimum valuation is exactly $v$. Also $\lambda_\pi\mathbf m=(\lambda_\pi-1)\mathbf c-\mathbf b\,t+O(t^2)$ at this displacement. When $s<v$ its minimum coordinate valuation is $s$ by primitivity of $\mathbf c$; when $s\ge v$ it is at least $v$ and the minors of valuation $v$ force equality. Primitive normalization of $\mathbf m$ now gives (2).

These comparisons concern genuine masses on a fixed rational line. At the actual unshifted center $G(O)=0$ and every mass in (3) of the ordinary-order theorem is identically zero there. A transfer of (1) or (2) to the central second logarithmic moment would require a relation with that separate functional.

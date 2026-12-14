# R3582 — One global norm-one element reads the original Fermat derivative at every prime of a finite set with simultaneous integral precision

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-one-global-norm-one-element-reads-the-original-fermat-derivative-at-every-prime-of-a-finite-set-with-simultaneous-integral-precision.md)。以下保留全部证明正文。

# One global norm-one element reads the original Fermat derivative at every prime of a finite set with simultaneous integral precision

Take $n=19$ or $37$. Let $S$ be any nonempty finite set of retained study primes for the [native Fermat comparison](../notes/2026-12-14-one-unprojected-theta-product-gives-both-the-crossed-first-derivative-and-the-equal-weight-adjoint-derivative-for-two-rank-two-fermat-cubics.md). Thus each $p$ is split in $K=\mathbf Q(\omega)$, both required old cubic values are nontrivial in the simultaneous case, and the level-$27$ form $f$ has ordinary unit root $\alpha_p$ with $\alpha_p^2-1$ a unit. Mark one embedding at each $p$. Given depths $b_p\ge1$ choose any integers $k_p\ge2b_p+6$. Write $a_m=a_m(f)$ and set
$$
 H(q,j)=a_{q^j}-a_{q^{j-1}}-a_{q^{j-3}}+a_{q^{j-4}}\qquad(j\ge4).
$$
The construction below gives **one element** $W_n(S,\mathbf k)\in K^\times$ for the whole set, of exact norm one and a unit at both primes over every $p\in S$. With $\ell_\pi=\log_\pi/\log_p(1+p)$, it satisfies, simultaneously,
$$
 \frac{\xi_n(3)^{-1}\sqrt{-3}}8\,\ell_\pi W_n(S,\mathbf k)
 \equiv
       \alpha_p^{k_p-2}(\alpha_p^2-1)
       \prod_{\substack{q\in S\\q\ne p}} H(q,k_q)\,
              \widetilde L'_{n,p}(0) \pmod{p^{b_p}}.                    \tag{1}
$$
We use the unaveraged tame trace of the [cubic-line formula](../notes/2026-12-14-a-cubic-character-of-one-projective-line-computes-the-full-tame-trace-in-the-rank-two-fermat-derivative.md) and its choice of $\sqrt{-3}=\omega-\omega^2$. The conjugate place of the same element has the negative logarithm. Both targets use the same integer cross factors.

For arbitrary $S$, the $k_q$ can grow with arbitrarily prescribed precisions so that all cross factors have fixed finite valuations at the other primes. In addition there are finite sets of unbounded size, nested inside one infinite sequence of retained primes, for which all cross factors may be chosen units. The element in (1) depends on both the finite set and the depths.

## The element on a common collection of actual integral shells

For a vector $\mathbf j=(j_q)_{q\in S}$ of positive integers put $m=\prod q^{j_q}$. Sum over $A,B\in\mathbf Z[\omega]$ with
$$
    9NA+NB=nm,\qquad (\prod_{q\in S}q,NA\,NB)=1.                     \tag{2}
$$
At the old split prime $n$, use the nonzero row line $L(A,B)$ of the matrix with rows $(3A_+,B_+),(-B_-,3A_-)$. There is such a row because $n^2\nmid nm$. Write $w(L)=\xi_n(L)$ on finite nonzero slopes and $0$ on the axes. Put $e(L)=(w(L)-\overline{w(L)})/\sqrt{-3}\in\{0,\pm1\}$, conjugating just the character value. Form the finite product
$$
       C_n(\mathbf j)=\prod_{(2)} (3A/B)^{e(L(A,B))},\qquad
       W_n(S,\mathbf k)=
        \prod_{I\subset S} C_n(\mathbf k-2\mathbf1_I)^{(-1)^{|I|}}.    \tag{3}
$$
Conjugation of both coordinates sends the old line to its perpendicular, also when one of the two matrix rows vanishes. Its cubic value is the conjugate since $\xi_n(-1)=1$. Hence $\bar C_n=C_n^{-1}$. Both study valuations of every factor vanish by (2).

## The Fourier coefficient before cleaning the other primes

Fix $p\in S$, and use the finite ring $R=\mathcal O_p[C_{p^{b_p}}]$ with $[t]$ denoting the basis element indexed by $t\bmod p^{b_p}$. The normalized first-moment functional $[t]\mapsto t\bmod p^{b_p}$ obeys the derivative rule with augmentation as value at zero. Let $J$ be the original unprojected primitive tame trace at $p$ on the native crossed slice. Its $m$-th coefficient in $R$, multiplied by $[\ell_\pi(3)]$, is
$$
 J^*_m=\frac{\xi_n(3)^{-1}}4
       \sum_{\substack{9NA+NB=nm\\p\nmid NA\,NB}}
                   w(L(A,B))[\ell_\pi(3A/B)],\qquad p\mid m,\ n\nmid m. \tag{4}
$$
Indeed the compact trace at $n$ in the cubic-line calculation depends only on $v_n(nm)=1$. Its global support after clearing the conjugate uniformizer is the displayed shell. The second-input $p$-deletion and $p\mid m$ force both norms to be units. These are the only uses there of the Fourier index being a power of $p$, so (4) holds at every such $m$. The factor $9/36$ counts the displacement and the two generator orbits. The monomial factor $[\ell_\pi(3)]$ changes the coordinate $A/B$ to $3A/B$.

For $q\in S-\{p\}$ mark a generator $\lambda$ of either prime above $q$, with the other chosen as $\bar\lambda$. Write $D_q$ for the downward shift $j_q\mapsto j_q-1$. Let a pair $u,v\in\{\lambda,\bar\lambda\}$ act by $(A,B)\mapsto(uA,vB)$. Its multiplier on a summand in (4) is the scalar in $R$
$$
         m_{uv}=\xi_n(u_+/v_+)[\ell_\pi(u/v)].                          \tag{5}
$$
The first row gives the indicated ratio; when the second row supplies the line it gives $v_-/u_-=u_+/v_+$ since the norms agree. All old axes remain axes. Changing the chosen generator only multiplies by sixth roots, invisible to both characters. The scalar for $(q,q)$ is $1$.

Let $A_{\mathbf j}$ temporarily denote a sum as in (4), possibly already subject to norm-prime deletions at any other members of $S-\{p,q\}$. Let $B_{\mathbf j}$ be the same sum with $q\nmid NA\,NB$ added. At $j_q\ge4$ one has the integral identity
$$
              (1-D_q^2) B_{\mathbf j}=
                  \prod_{u,v}(1-m_{uv}D_q)\, A_{\mathbf j}.             \tag{6}
$$
Here shifts landing at depth zero are interpreted by the same explicit shell sum. To prove (6) expand the four factors and substitute the indicated coordinate multipliers. A fixed pair on the original shell occurs for the subsets of the four edges $(u,v)$ whose row degrees do not exceed the two valuations of $A$ at $\lambda,\bar\lambda$, and whose column degrees do not exceed those of $B$. The alternating sum is its signed multiplicity. If the smaller of $v_q(NA),v_q(NB)$ is at least three, there is a row and a column each of capacity at least two. Toggling their common edge pairs every allowed subset with another. If the smaller is at most two, the two totals must agree since $q^{j_q}\mid9NA+NB$ and $q\nmid3n$. For these equal totals the signed multiplicities are $1$ for all zero capacities, $-1$ for all four capacities equal to one, and zero otherwise. For total one there is one allowed edge. For total two with some capacity two, the allowed subsets have alternating sum zero, either by toggling an edge with both endpoints sufficiently free or by the binomial sum on the two permitted edges sharing the capacity-two endpoint. For four capacities one the numbers of allowed matchings are $1,4,2$. Thus the two surviving terms are precisely a $q$-clean pair, and $q$ times a $q$-clean pair with opposite sign. This proves (6), including the nonprimitive boundary allowed by the cofactor $m/q^{j_q}$.

The deletions at different primes commute. Applying (6) for every $q\ne p$ to the fully clean expression turns those differences in (3) into the four-factor operators on (4), leaving the one difference $1-D_p^2$. In particular the local angular monomials in (5) have been retained before taking any moments.

## The integral ordinary projection and the cross factors

Write $b=b_p$, $R_0=b+4$, $\alpha=\alpha_p$ and $\beta=p/\alpha$. Use the [finite classical projector](../notes/2026-12-14-four-unprojected-fourier-coefficients-at-each-precision-give-the-original-first-derivatives-for-two-fixed-rank-two-fermat-cubics.md). At each wild character $U_p^{R_0}(U_p^2-1)$ has image in the two old $f$ lines, and projection of $J$ onto the $\alpha$ line is $\widetilde L_{n,p} f_\alpha$, with $f_\alpha=f-\beta f(pz)$. Put
$$
 B=U_p^{R_0}(U_p^2-1)J
        -\alpha^{R_0}(\alpha^2-1)\widetilde L_{n,p} f_\alpha .
$$
This has integral coefficients in the finite group ring by the cited integral comparison. At each finite character $U_p B=\beta B$, hence this equality is exact over the finite group ring by character separation over its fraction field and torsion freeness. Applying $U_p^{k_p-2-R_0}$ to $B$ kills its coefficients modulo $p^b$ because $k_p-2-R_0\ge b$. It follows coefficientwise, integrally at this precision, that
$$
       U_p^{k_p-2}(U_p^2-1)J
        \equiv\alpha^{k_p-2}(\alpha^2-1)
                    \widetilde L_{n,p} f_\alpha\pmod{p^b R}.
$$
Multiplying by the monomial in (4) is harmless. Reading at every prime-to-$p$ cofactor uses precisely $a_{\prod_{q\ne p}q^{j_q}}=\prod_{q\ne p}a_{q^{j_q}}$. This is how the one remaining difference acts.

In the first moment of this expression the monomial and the angular parts of (5) give zero contributions through their derivatives, since the target has $\widetilde L_{n,p}(0)=0$. At augmentation the two equal multipliers in (5) are one and the other two are reciprocal primitive cubic roots. Therefore the four factors reduce to
$$
 (1-D_q)^2(1+D_q+D_q^2)=(1-D_q)(1-D_q^3).
$$
Acting on the actual $q$-power Fourier coefficients gives $H(q,k_q)$. The possible angular derivatives were removed only after the exact finite-ring identity and the native projection.

Finally, on each fully clean shell put $z=3A/B$. At $\pi$ one has $Nz\equiv-1\bmod p^{j_p}$, so $\ell_\pi(z)+\ell_\pi(\bar z)=0\bmod p^{j_p-1}$. Pairing $(A,B)$ with its conjugate therefore gives
$$
      \sum w(L)\ell_\pi(z)
           \equiv \frac{\sqrt{-3}}2\,\ell_\pi C_n(\mathbf j)
                                             \pmod{p^{j_p-1}} .
$$
All the exponents here satisfy $j_p\ge k_p-2>b$. This proves (1) with the stated constant.

## Locking the scalar factors

For a fixed split $q$, the two complex roots $\alpha_q,\beta_q$ have quotient not a root of unity, as is seen from their opposite valuations at a prime of $K$ above $q$. The formula for $a_{q^j}$ as their complete symmetric sum shows that $H(q,j)$ is a difference of two nonzero multiples of $\alpha_q^{j-3}$ and $\beta_q^{j-3}$. The multiples contain $(\alpha_q-1)(\alpha_q^3-1)$ and their conjugates, which are nonzero by the complex absolute value $\sqrt q$. Thus at most one $j\ge4$ has $H(q,j)=0$. Fix any eligible initial $j_q$ with nonzero integer $H(q,j_q)$. At $p\ne q$ the companion matrix of the recurrence for the $q$-power coefficients has determinant $q$, hence is invertible modulo $p^{1+v_pH(q,j_q)}$. For each $q$, choosing $k_q$ in the common exponent-period class of $j_q$ therefore preserves all cross valuations as the $b_p$ grow. In particular failure of all the corresponding tests at all precisions is equivalent, one prime at a time, to the vanishing of the native derivative there.

For the unit version start with retained split primes and choose a new split $q$ inductively with the CM Frobenius on $f[p]$ equal to $-I$ for every earlier prime $p$. This can be imposed simultaneously with the order-nine old conditions at $19,37$. More explicitly an ideal generator with trivial residue modulo the conductor of the CM character has Hecke value that generator in the chosen CM type, up to the immaterial conjugate convention. Impose this conductor condition, the two desired old split ratios, and the value $-1$ at both components over every earlier $p$ by the Chinese remainder theorem in $\mathcal O_K$. Prime ideals in the corresponding ray class have positive density and degree-one primes predominate. Unit association does not change the specified Hecke value: it is the unique generator with the fixed conductor normalization, and the conductor separates the six units (for this character of infinity type one, any unit congruent to one is one). The retained density-zero exceptions can be deleted. Also avoid the finitely many prime factors of the previously chosen integers $H(p,k_p)$. Existing indices remain fixed at this step.

At each earlier $p$ the complete symmetric sum for the new $q$ is now $a_{q^j}\equiv(-1)^j(j+1)$. Choosing $k_q\equiv4\bmod 2\prod_{p\ {\rm earlier}}p$ gives $H(q,k_q)\equiv12\bmod p$ for every such $p$. The index can be taken arbitrarily large and can avoid the at most one exact zero. This constructs the nested unit sets. For a finite chosen set the preceding common-period argument allows further simultaneous depth increases with all its cross factors still units. Neither the global element nor its exterior divisor is assumed fixed while making these increases.

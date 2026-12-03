# The actual companion has trivial usual primary Sha in every retained paired ratio field

Let $K=\mathbf Q(i)$, $D=5d$, $d=137,219$, $E=E_D$, and choose an ordinary study prime $p$ outside the fixed exceptions of R14 and R17. Let $A/K$ be the retained degree $n=p^a$ subfield of the split $Q$-ratio ring class field, $P=\operatorname{Gal}(A/K)$. Use the notation of [the actual reference-basis supplement](R17-supplement-the-actual-reference-orbit-is-an-integral-basis.md). Its actual reference orbit starts at $Y_G\in E(A)$ after twisting the common-800 reference map and summing over the kernel of the ratio quotient, with the fixed denominators and cusp torsion cleared. The same normalization gives $Y_F$. The cyclic norm $N=\sum_{u\in P}u$ satisfies $NY_G=c_Q P_G$, where $c_Q$ is a unit in $\mathbf Z_p$ and $P_G\in E(K)$ has fixed finite Gaussian index. In fact for the spherical $Q$-Hecke trace $c_Q=a_Q(A_{5bd})-\epsilon_b(z+z^{-1})$, with the harmless fixed multiplicity in the reference normalization included if necessary. Here $\epsilon_b=\chi_b(Q)$, $z^2=\chi_{5bd}(Q)$, and the two horizontal terms are the actual old compact phases as in that companion. Taking either orientation for $z$ so $a_Q(A_{5bd})=z\lambda+z^{-1}\bar\lambda$, the residue at $Q\equiv1\bmod p$ factors as
\[
 c_Q\equiv z(\lambda-\epsilon_b)(\lambda-\chi_{5d}(Q))/\lambda.
\]
The companion evaluates the marked trace over all $Q-1$ labelled branches. No division by their number enters. We use its trace and the R14 conditions $E(K_v)[p]=0$ for the two $v\mid Q$; these and the reference unit hold when $p\nmid\operatorname{Im}\lambda$, as well as under the separate signs of R16.

**Exact usual Selmer control.** There is an equality via restriction
\[
       \operatorname{Sel}_p(E/K)\simeq \operatorname{Sel}_p(E/A)^P.
\]
Indeed $E(A)[p]=0$, since $A/K$ is unramified above $p$, and the two Gaussian axes have nontrivial tame inertia at their respective study primes. Global inflation--restriction thus identifies the *entire* residual cohomology over $K$ with the invariants over $A$. For $w\mid v$, a downstairs cohomology class whose upstairs restriction is Kummer defines an element of the relative local group $H^1(\operatorname{Gal}(A_w/K_v),E(A_w))[p]$. This is zero. At $v\mid Q$ one can directly use R14's vanishing of the full downstairs $H^1(K_v,E[p])$. At a good place of residual characteristic different from $p,Q$ the $p$-group extension is unramified; the formal reduction kernel is uniquely $p$-divisible, and the special-fiber group has zero relative $H^1$ by Lang and inflation--restriction over the residue fields. At $v\mid p$, the unramified extension has absolute ramification index one. The good formal reduction kernel is equivariantly $p\mathcal O_{A_w}$ by its logarithm, with zero higher cyclic cohomology by the integral normal basis, and Lang again handles reduction. At bad places the same argument uses the smooth connected special fiber and the formal kernel of residue characteristic different from $p$; the geometric component group has order prime to $p$ after the fixed exclusions, so contributes no $p$-cohomology. There are no real places. These verifications also apply to every intermediate field. Conversely restriction preserves the usual local Kummer conditions.

The fixed rank-one Gross--Zagier--Kolyvagin result and quadratic descent give dimension two over $\mathbf F_p$ for the group on the left. For $M=\operatorname{Sel}_p(E/A)$ and $T=\sigma-1$ one has $T^n=0$. Multiplication by $T^{j-1}$ maps $\ker T^j/\ker T^{j-1}$ injectively into $\ker T=M^P$; hence $\dim M\le2n$.

On the other hand the restriction of $P_G,[i]P_G$ is independent in $E(A)/p$, by the global inflation--restriction injection and the fixed prime-to-$p$ index over $K$. The same holds for $NY_G,N[i]Y_G$. Map $\mathbf F_p[P]^{\oplus2}\to E(A)/p$ by $Y_G,[i]Y_G$. A nonzero kernel would intersect the socle nontrivially, by nilpotence of $T$. The source socle has basis $N e_1,N e_2$, since $N=T^{n-1}$. Their images are independent. Thus the source embeds into $E(A)/p\subset M$, and the dimension bound forces equality:
\[
  (\mathcal O_K/p)[P]\cdot Y_G=E(A)/p=\operatorname{Sel}_p(E/A),
  \qquad \Sha(E/A)[p^\infty]=0 .
\]
A $p$-primary torsion group with trivial $p$-torsion is zero. Since $E(A)[p]=0$, Nakayama and equality of the underlying $\mathbf Z_p$-ranks also give
\[
  E(A)\otimes\mathbf Z_p=(\mathcal O_K\otimes\mathbf Z_p)[P]\cdot Y_G
\]
with the displayed module free of rank one. No parity theorem in $A$, finite-Sha assumption over $A$, or hypothesized analytic nonvanishing in a ring-class family enters. This assertion concerns the **companion** $E_{5d}$; the original rank-two $E_d$ still has its ordinary primary question.

**Nonzero actual character points.** The displayed basis also shows directly that every characteristic-zero Fourier projection of the actual reference orbit is nonzero in the corresponding complexified Mordell–Weil space: it is the projection of a free rank-one group-ring generator. This is a statement about these actual points. No separate characterwise Gross–Zagier assertion is needed in this proof. The numerator point is a unique element of K[P] times this reference generator, integral at both study embeddings; the reference-basis supplement computes its first and second binomial consequences. It does not prove the numerator coefficient nonzero modulo p.

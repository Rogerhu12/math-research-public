# R4372 — One growing interval of original Rubin weights on the same cubic Hecke block and the pure square logarithm in its actual second digit

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-one-growing-interval-of-original-rubin-weights-on-the-same-cubic-hecke-block-and-the-pure-square-logarithm-in-its-actual-second-digit.md)。以下保留全部证明正文。

# One growing interval of original Rubin weights on the same cubic Hecke block and the pure square logarithm in its actual second digit

Use $p\equiv2\bmod9$, $m=(p+1)/3$, $q=19$ or $37$, and both old colors $\nu,\eta$ under the noncube hypotheses of the [weight-two bracket comparison](../notes/2026-12-14-a-rankin-cohen-return-of-genuine-rank-zero-elliptic-curves-puts-both-original-cubic-weights-in-the-same-primitive-hecke-block.md). Keep its *one* Hecke block $g=\theta(D^{2m})$ at weight $2m+1$. Put $L=p+1$. Let $\Theta$ be the global Teichmüller character of the residual norm-one character $D/\bar D$, using the fixed embedding at $p$. Its order divides $L$; on arbitrary lattice generators it is $\epsilon^2\theta_p$. The finite coefficient ring can be taken to be unramified at $p$ since $\mu_L\subset K_p$.

For every $1\le k\le2m$ set
$$
 k'=2m+1-k,\quad l'=L-k,\quad j=\min(k-1,2m-k),\quad d=2m-2k+1.
$$
Take the weight $|d|+1$ theta series with ideal character $D^d\alpha\Theta^k$ if $d>0$, and $\bar D^{-d}\alpha\Theta^k$ if $d<0$. Denote it by $h_{\alpha,k}$. It is primitive of conductor exponent two at $p$. Use the fixed Eisenstein series $E_N$, the bracket $[h_{\alpha,k},E_N(p^2z)]_j$, the factor $p^{2m}$ and the two traces of the linked comparison. Normalize this row further by dividing by
$$
                         C_k=(-1)^{k+j}\binom{2m-1}{j} .
$$
A common constant from evaluating the old data on $X/p$ may be retained everywhere. Its image in the integral block is denoted $H_\alpha(k)$. For every $k$, $H_\eta(k)$ generates its full Fourier lattice $S$ over $T=O[T_p]$, and
$$
       H_\nu(k)=P_q(k)H_\eta(k),\qquad P_q(k)\in O[T_p^2],
       \qquad v_p(P_q(k)(0))=v_p\mathcal R_q(\rho^{-k}).                \tag{1}
$$
Evaluation at $0$ refers to $T_p=0$. All these statements use a common old marking.

### The uniform second factor

The two centered characters, with their norm twists restored in the arguments of their $L$-functions, give
$$
    L(\bar D^{2k-1}\alpha\Theta^k,k),\qquad
    L(\bar D^{2k'-1}\bar\alpha\Theta^{-k},k').                         \tag{2}
$$
This follows by multiplying the inducing characters and, in the appropriate factor, conjugating the ideals. The first value is the original reading; the second is a genuine high central value with a known leading digit. Apply the [first-orbit jet formula, equation (4)](../notes/2026-12-14-every-negative-rubin-weight-on-one-inert-cm-orbit-and-the-first-wrapped-carry-in-its-genuine-high-toric-derivatives.md) at Taylor order $k'-1$ and angular index $l'$. Their difference in the indexing of that formula is $l'-k'=m-1\equiv0\bmod3$, independent of $k$. On arbitrary generators the old phase is exactly $\bar\epsilon^{2k'-1}\epsilon^{2l'}=\epsilon$. The first residue after division by $t_*^{l'}$ is
$$
     (-1)^{k'-1}\binom{l'-1}{k'-1}\,D_{\bar\alpha}((m-1)/3).
$$
Both factors are units. The coefficient on the right is the previously certified low elliptic value at angular index $m$. This proves that the second factor in (2), multiplied by $p^{k'} c_0^{k'-1}/\Omega$ in the absolute shell scale, has valuation $(L-k)/L$. The corresponding valuation in the first slot is $k/L+v_p(\mathcal R_{\alpha,\eta}(\rho^{-k}))$. Outside the old bad primes the two centered residual ideal characters are respectively $D\alpha$ and $\bar D\bar\alpha\Theta^{-2m}$, independent of $k$. In particular the passive Euler corrections are units uniformly in $k$, using the fixed nonunit complex absolute value of the reciprocal roots and the three possible cubic phases. The active and $3$-factors are ramified.

The archimedean unfolding with $|d|+2j=2m-1$ gives the same $\Gamma(2m)/(4\pi)^{2m}$ up to sign. Indeed integration by parts contributes $\binom{2m-1}{j}$ and the finite Vandermonde sum for $\delta_{|d|+1}^j$ contributes its inverse times $\Gamma(2m)$, exactly as for the weight-two input. The central Dirichlet argument is $2m-j=\max(k,k')$. Both exponents in the shell normalization sum to $k+k'=2m+1$, and the two fractional parts sum to one. The common denominator is therefore $p^{2m}$. The primitive reference theorem at $g$ and Fourier duality give (1). Evenness follows from twisting $f_x$ by $\epsilon_K$, as every $h_{\alpha,k}$ is induced from $K$.

### Exact integral dependence of the outside shell

At the prime $p$ the finite character on the first summation variable is $\widehat{X/\bar X}^{\,k}$, where the hat is Teichmüller lift. The unramified two-dimensional norm Fourier transform of a nontrivial character of the residue quotient by $\mathbf F_p^\times$ has Gauss factor $p$ times its value on a nonzero trace-zero element. The nonzero trace fibers have equal character sum and the total over the field vanishes. Here the trace-zero phase equals $(-1)^k$, included in $C_k$. The inner integral shell has valuation at least $2m-1$, since its finite transform is $p^{-1}$-integral. On the outer shell write
$$
 A=NX,\quad B=d_0NY,\qquad A+B=p^2 n,\quad p\nmid AB,\qquad
 L_X=p^{-1}\log_p\langle\bar X/X\rangle ,
$$
where $d_0$ runs through the fixed old Eisenstein dilations, and $\langle u\rangle=u/\widehat u$. In the summation on each shell the entire old color on $X$ is independent of $k$: its $\epsilon$-power is $2m+1$ in either of the two definitions of $h_{\alpha,k}$, and its other factor is $\alpha$. All other old tests are fixed as well.

On dividing by $C_k$ the complete outside weight, apart from these common old coefficients, is exactly
$$
  {X^{2m}\over\bar X}\exp(pkL_X)
 \sum_{v=0}^j(-1)^v
       \frac{(k-1)_{\underline v}(2m-k)_{\underline v}}
            {v!(2m-1)_{\underline v}}
                         \left(\frac{p^2 n}{A}\right)^v.                 \tag{3}
$$
Subscripts denote falling factorials. In fact substituting $B=-A+p^2n$ in the bracket polynomial and applying Vandermonde gives this finite sum. The remaining ordinary monomial is $X^{2m-k}\bar X^{k-1}$ for either sign of $d$. Its product with the finite character is the outside factor in (3). The finite polynomial in (3) agrees exactly for $k$ and $2m+1-k$. Formula (3) in particular keeps the units on individual lattice points.

For $1\le s\le2m-1$, on this entire interval the two rows modulo $p^s$ agree with polynomials of degree $<s$ in $k$ whose degree $a$ coefficients are divisible by $p^a$. This applies also to $P_q(k)$ in $T/p^s$. In (3) the coefficient at outside $p$-degree $a$ has degree at most $a$ in $k$. Terms indexed by $v>j$ can be inserted with zero numerator when comparing different $k$, up to the largest $v$ needed modulo $p^s$; their displayed denominators are units there. Truncating the exponential is justified since $s<p-1$. The inner shell vanishes. Interpolation on the first $s$ indices has unit Vandermonde determinant, so the coefficient statements hold in the Fourier lattice itself and survive both traces and block projection. After a fixed generator identifies $S$ with $T$, the normalized references are units and all have the same reduction. Polynomial inversion in the $p$-adically weighted truncation proves the assertion for their quotients. Thus the many readings yield at most four independent polynomial coefficients modulo $p^4$.

### The actual quadratic coefficient

All primitive-to-physical calibration ratios in (1) have the same reduction in the two-color quotient. More precisely one can write $P_q(k)(0)=u_k\mathcal R_q(\rho^{-k})$ with units $u_k$ satisfying $u_k/u_1\equiv1\bmod p$. For the native factor this is the original marked ratio with the same old scalar at every $k$ by the first-orbit identity. For the second factor of (2), in each color take the ratio with its own low elliptic angular value $P_m g_{\bar\alpha}(y_*)$. After removing $t_*^{l'-m}$ the reduction is $(-1)^{k'-1}\binom{l'-1}{k'-1}$, the same in both colors. The angular frame and the divided Cayley scale for each fixed order are common between colors. The old marking phase of each color is the same at the low and high angular values, since both use the same marked old test $\bar\alpha$. These factors cancel in the double ratio. Once the two colors have been combined the ratios are in the unramified coefficient ring, so agreement of the leading residues means congruence modulo $p$. The passive primitive Euler factors have constant reduction by the residual calculation after (2). At the shared bad primes with ramified factors the Dirichlet correction is the same in the two colors. This argument uses the ratios only and assigns no absolute numerical value to a CM Gauss sum.

The known native order at least two now gives
$$
                      P_q(k)(0)\equiv k^2 P_q(1)(0)\pmod {p^3}.         \tag{4}
$$
Indeed the native argument is $(1+T_1)^k-1$ with $v_p(T_1)=1$; the bounded native series has no constant or linear term. Relation (4) remains valid when an actual numerator is zero.

Choose the normalized reference $H_\eta(1)$ as generator and use the primitive scalar $\ell_g$, with any fixed unit choice of its absolute scale. In the coefficient of $p^2 k^2$ in (3) the true outside test is
$$
              {X^{2m}\over\bar X}\left(\frac{L_X^2}{2}
                                  +\frac{n}{(2m-1)NX}\right).          \tag{5}
$$
For $\alpha=\nu$ take the sum with the actual old weights and both traces as above. Modulo $p$ the $\ell_g$-reading of this coefficient equals
$\ell_g(H_\eta(1))P_q(1)(0)/p^2$. This follows by applying (4) in the polynomial modulo $p^3$: the reference is constant modulo $p$, and the original quotient already vanishes modulo $p^2$. The first three indices recover the coefficient with unit Vandermonde determinant.

In fact the rational term $n/NX$ in (5) has zero image in the common residual Hecke block. This requires a separate weight check. Write $\vartheta=q_{\rm exp}\,d/dq_{\rm exp}$. Up to the fixed old theta constants its full Fourier series, before the final old trace, is
$$
              \vartheta\, U_{p^2}
                 \big( (\vartheta^{p-3}s_\nu) E_N\big)\bmod p,\qquad
                         s_\nu=\theta(D^{2m+1}\nu).                    \tag{6}
$$
Indeed the outer residue polynomial after multiplying by $1/NX$ is $X^{2m+1}(NX)^{-2}$, with the stated old finite weight. On good norms the negative square is $(NX)^{p-3}$; on the excluded norms the latter is zero. The last $\vartheta$ multiplies the extracted coefficient by $n$. The harmless old Euler deletions may be imposed on $s_\nu$ at the same fixed tame level throughout.

Before the final $\vartheta$, this Katz form has filtration at most $p+2$ and congruent to $2m-1\bmod p-1$, if nonzero. For instance $s_\nu$ has weight $2m+2$, and after $p-3$ derivatives and the weight-one product the filtration is at most $2m+3+(p-3)(p+1)<p^2$. Apply twice $p w(UF)\le w(F)+p^2-1$, from $VUF=F-\vartheta^{p-1}F$ at a prime-to-$p$ level. Thus its filtration must equal $2m-1$. An eigensystem which the final $\vartheta$ sends to the residual $g$ system would have to be $\bar\rho_g\otimes\bar N^{-1}$ in this small weight. Its tame inertia exponents are $-m$ and $-pm$ modulo $p^2-1$. For an irreducible niveau-two system in weight $2m-1$ the two exponents must be $2m-2$ and $p(2m-2)$ (the small-weight crystalline inertia formula). The unordered pairs differ for every sufficiently large $p$. Hence the required eigensystem is absent, including from generalized eigenspaces. This uses only good eigenvalues and is valid on the full common tame level. The small-weight formula is also the Fontaine–Laffaille rank-two inertial-weight computation, equivalently [Edixhoven, The weight in Serre's conjectures on modular forms](https://websites.math.leidenuniv.nl/edixhoven/public_html_rennes/publications/weight.html).

For precision about the projection, put the reduction of the whole coefficient of (5) and (6) in common larger weight by the Hasse invariant. The two weights are congruent modulo $p-1$, and the good Hecke actions agree on this inclusion. Remove the nonmatching good-eigenvalue factors there. Since (6) has zero matching factor, the resulting projection of the pure $L_X^2/2$ row is the Hasse inclusion of the true lower-weight coefficient. It therefore descends to the original Fourier lattice for the indicated mod-$p$ functional. One should not apply an unrelated characteristic-zero projection in the larger weight.

Consequently the complete projected squared principal logarithm in (5), without its rational correction, gives the quadratic native digit up to the displayed nonzero reference factor. No nonvanishing of this global squared-logarithm sum is assumed. A proof that it is nonzero at infinitely many of the retained primes would rule out extra usual corank there.

# R57.419. Exact square classes across the simultaneous systems of R418

Keep the fields, character and level-32 orientation of R418. Write $d_i$ for the prime discriminants of $D$, $d_I=\prod_{i\in I}d_i$, $\tau_I=\chi_{d_I}|_{G_F}$; in particular $d_\varnothing=1$. For $\tau=\tau_I$ set
$$
 g_\tau=\theta_{\mathrm N_F^k\rho^k\tau},\qquad
 L_\tau=L(f_1\times g_\tau,k+1),\qquad
 F_k=F(\rho^k(\mathfrak a):\mathfrak a\text{ an ideal}),\quad B_k=F_k\cap\mathbf R.
$$
The field $B_k$ is totally real of odd degree: all conjugates of the generating character values have modulus one, so every embedding intertwines complex conjugation. Also $F_k=B_k(\sqrt D)$ and $[F_k:F]\mid H_o$ by R418 §2.

For fixed $D_0$ and sufficiently large admissible last prime, **all** genus twists are nonzero simultaneously for $k=2$, and for the common high weights of R418 (2) after possibly increasing the exponent in $J$. Indeed in R418 §3 the dominant summand is merely multiplied by a sign, and all the odd-order twists used there are still in a single orbit for each fixed genus character. Apply §4 for finitely many characters at once.

Each genus character has exactly two complementary labels (R418 §1). Use the unique one satisfying
$$
                  \chi_{d_I}(32)=\operatorname{sgn}(d_I).                  \tag{1}
$$
Indeed $\chi_D(32)=1$ and $D<0$.

For any positive $k$ with $L_\tau L_{\tau'}\ne0$, take the label (1) of $\tau/\tau'$. We claim
$$
                  L_\tau/L_{\tau'}=|d_I|\,u^2,\qquad u\in B_k^\times.       \tag{2}
$$
This is also the ratio of the two KLZ-normalized values in R418 §4. For the two original rows in that order it is **$30003\,u^2$**, since $-3\cdot73\cdot137=-30003\equiv5\bmod8$. For $2H_o\mid k$, $B_k=\mathbf Q$.

## Proof of the descent

We use M. Bertolini, H. Darmon and K. Prasanna (BDP), [*Generalized Heegner cycles and p-adic Rankin L-series*](https://www.math.mcgill.ca/~darmon/pub/Articles/Research/51.BDP1/duke-publishedversion.pdf), Duke Math. J. 162 (2013), §§1.4, 4.1, 5.1. Take $\chi=\mathrm N_F\rho^k\tau$, raising index $j=k-1$, modular weight 2, and $\lambda_\tau=\chi\mathrm N_F^j$. With a common marking and differential let
$$
 J_\tau=\sum_{[\mathfrak a]\in C}\lambda_\tau(\mathfrak a)^{-1}
       \delta_2^j f_1\big(\mathfrak a*(A_0,t,\omega)\big),\qquad
 R=J_\tau/J_{\tau'}.
$$
All representatives can be taken prime to 32. The weight $2k$ is common, hence $R$ is unchanged by scaling $\omega$. With the analytic differential, Theorems 4.6 and 5.1 give $L_\tau/L_{\tau'}=|R|^2$: the same conductor, type, modular form and field occur and there are no exceptional primes (R418 §3).

With an algebraic differential the individual evaluations are algebraic and equivariant over $F$. Indeed at an oriented CM point the antiholomorphic complement used in the raising operator is the second eigenspace for $F$ in algebraic de Rham cohomology. The Gauss–Manin construction followed by projection along this eigenspace is algebraic and compatible with conjugation fixing $F$ (BDP §1.4 and the proof of Theorem 5.5). The coefficients of $f_1$ are rational.

For $\sigma\in G_{F_k}$ the main theorem of complex multiplication on the Hilbert class field sends the base oriented curve to $\mathfrak b*A_0$, with $[\mathfrak b]$ the reciprocity class of $\sigma|_{F[1]}$ or its inverse according to convention. Here $F[1]$ denotes that class field. The cyclic subgroup cut out by $\mathfrak N$ goes with the orientation; a change of generator has no effect because the diamond character is trivial. The transformed differential differs by a single scalar from the transported one. Since $\sigma$ preserves all ideal labels and the normalized quotient isogenies compose, this scalar is the same for every summand. The character values are fixed. Relabeling $\mathfrak a\mapsto\mathfrak a\mathfrak b$ thus gives
$$
       \sigma(R)/R=(\tau/\tau')(\mathfrak b)=\chi_{d_I}(\sigma).
$$
The last equality uses the unramified genus character, so inversion does not matter. Consequently $R/\sqrt{d_I}\in F_k^\times$.

Returning to the analytic differential, the last display of the proof of BDP Theorem 5.4 and (5.1.6), (5.1.11) give
$$
 \bar R/R=w(f_1,\chi)/w(f_1,\chi')=(\tau/\tau')(\mathfrak b_0)
                 =\chi_{d_I}(32),
 \qquad \mathfrak b_0\bar{\mathfrak N}\text{ principal}.
$$
Here $\chi'$ uses $\tau'$; the last equality evaluates the inverse genus character on $\bar{\mathfrak N}$ of norm 32. Thus (1) makes $R/\sqrt{d_I}$ real. Taking the absolute square proves (2).

The Petersson norms of the normalized $g_\tau$ are identical. At a rational prime unramified in $F$ all ideals of a prescribed prime-power norm have the same genus sign by the norm formula, and at a ramified prime there is just one such ideal. Hence the absolute values of Fourier coefficients agree termwise. Unfold $|g_\tau(z)|^2 y^{2k+1}$ against the weight-zero Eisenstein series at infinity at the common level $|D|$, first for real part large. The same Dirichlet series and gamma integral occur; taking residues at 1, the same nonzero constant residue of the Eisenstein series multiplies each norm. The remaining normalizing factors in R418 §4 are identical as well.

## Consequences over the rationals

Taking norms of (2) from $B_k$ to $\mathbf Q$ gives precisely the rational square class of $|d_I|$, by odd degree. Relative to the trivial genus twist the classes run bijectively over an explicit hyperplane in the square classes supported on the primes of $D$. In fact (1) says that an even number of the chosen primes are $5,7\bmod8$, by checking the four odd residue classes of each prime. There is at least one such prime by the sign of $D$ and its residue modulo 8.

If desired, include 13 and 29 in $D_0$ in R418 before the diagonal choice. All its arguments still hold, since these fixed factors are positive, prime to 10 and outside $S$. Now for each $p\in S$, exactly half the genus twists have odd valuation of the rational norm ratio at $p$, by toggling $p$ alone or together with 13. Indeed **every vector** of valuation parities at $S$ occurs equally often since the coordinate projection is onto. This varies the genus labels. In contrast, between the two specified original rows the norm ratio has even valuation at every prime outside $3,73,137$, and in the rational case this holds for the ratio itself. The parity statement supplies no upper bound on an individual valuation or on the transferred strict groups.
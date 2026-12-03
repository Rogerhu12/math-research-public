# R35 — Nonvanishing of the angular Hodge–Tate Cauchy trace on the actual first-quotient fiber

**Proved intermediate result.** The original Gross–Hopkins primitive in R27 is a separate functional; its infinite-prime nonvanishing is not asserted here.

Fix $(d,b,\ell)=(137,1,137)$ or $(219,3,73)$. Put $I=\mathbf Q(i)$, $J=\mathbf Q(\sqrt{-\ell})$, $N=4\ell^2$. Take all sufficiently large primes $p$ with $(-1/p)=(\ell/p)=-1$ and put $n=p-1$. The source elliptic curve is the Gaussian CM curve $E_b$ of the signed theta section in [R23](R23-fixed-weight-one-theta-section-and-original-signed-central-roots.md). The $p+1$ target curves, including their transported prime-to-$p$ markings, are its actual first cyclic quotients in [R27](R27-inert-signed-central-slope-and-actual-cauchy-period.md). We specify additional full Tate bases at $p$ below.

Use the ordinary weight-one primitive eigensymbol $\Phi^-_{+1}$ of the same theta eigenpacket, normalized by any nonzero common scalar. In the comparison of the two torus characters over $J$ choose $\lambda=\chi^c$, with $\lambda(\mathfrak p)=+1$ and $\lambda(\bar{\mathfrak p})=-1$ as in R28 and [R34](R34-nonzero-specialization-of-the-signed-katz-symbol-period.md). Write $\mu$ for $\Phi^-_{+1}(\{0\}-\{\infty\})$ restricted to $\mathbf Z_p^\times$. On this group put $h_w(x)=(x-w)^{-1}$ and $e_{-1}H(x)=n^{-1}\sum_{\zeta\in\mu_n}\zeta H(\zeta x)$.

For the Hodge–Tate quotient-line coordinates $w_C$ on the target curves in the bases below, put
$$
 M_p=\mu(x^{-1}),\qquad S_p=\sum_{C\subset E_b[p],\,|C|=p}\mu(e_{-1}h_{w_C}).
$$
Then $M_p$ and $S_p$ are nonzero. More precisely, for the fixed unit $U_\ell$ and its chosen embedding $v$ of [R28](R28-alternate-cm-induction-and-fixed-nonzero-katz-value.md),
$$
 v_p\left(S_p/M_p-1\right)
      \ \ge\ p-v_p(\log_v U_\ell)
      \ \ge\ p-O_\ell(p/\log p).                                 \tag{1}
$$
As usual $v_p(0)=+\infty$. The summand with $w_C=pz_0$ below has the same estimate by itself, and each of the others divided by $M_p$ has valuation at least the right side of the first inequality. For the probability average, the comparison is with $M_p/(p+1)$. No auxiliary tame Dirichlet character is present. The individual $\ell$ progressions have density $1/4$, and their common subprogression has density $1/8$ by R28.

### Hodge–Tate coordinates of the algebraic quotients

The rational Tate module $V_pE_b$ is one-dimensional over $I_p=\mathbf Q_{p^2}$. Its integral lattice is free of rank one over $\mathbf Z_{p^2}$, since $E_b$ has the full Gaussian CM order. Choose a generator $e_1$, and put $e_2=i e_1$. The Hodge–Tate quotient in the Hodge–Tate exact sequence is a nonzero $\mathbf C_p$-linear form on $V_pE_b\otimes\mathbf C_p$ up to common scaling. CM equivariance makes it linear for one of the two embeddings of $I_p$. The quotient on $e_1$ is nonzero, since otherwise it vanishes on the basis, and its ratio on $(e_2,e_1)$ is $z_0=i$ or $-i$. The kernel-line convention for the projective Hodge–Tate period is recovered from the row $(1,z_0)$ by taking its kernel. We use the displayed quotient ratio consistently for both the basis change and the Cauchy poles. The Hodge–Tate sequence and functoriality in the Tate module are in [Scholze, Theorem III.3.18](https://www.math.uni-bonn.de/people/scholze/Torsion.pdf) and [Rodríguez Camargo, §3.1, (17) and Theorem 3.1.1](https://doi.org/10.1112/S0010437X23007182).

Use the rational isogeny to identify $V_p(E_b/C)$ with $V_p E_b$, so the target Tate lattice is now an index-$p$ overlattice. Indeed $V_pE_b/T_p E_b\simeq E_b[p^\infty]$ in characteristic zero, and the preimage of $C$ is exactly this lattice. The line represented by $a e_1+e_2$ in the reduction modulo $p$ gives target basis $e_1,(a e_1+e_2)/p$. Here $a$ runs through integer representatives modulo $p$. The remaining line is represented by $e_1$ and gives target basis $e_1/p,e_2$. Isogeny functoriality identifies the quotient forms up to a common scalar on each target. Thus
$$
       w_a=(a+z_0)/p\quad(a\bmod p),\qquad w_\infty=pz_0.          \tag{2}
$$
Each $a+z_0$ is a unit: the reduction of $z_0$ is outside $\mathbf F_p$. All $w_a$ have valuation $-1$, and $w_\infty$ has valuation $1$. These coordinates refer to the indicated full-level markings; the estimates hold for any integer representatives and either CM type. They do not assert independence from an arbitrary new full-level marking at each target.

The stabilizer of $z_0$ in $\mathrm{GL}_2(\mathbf Q_p)$ is the multiplicative torus $\mathbf Q_p(i)^\times$ in this basis, as one sees by equating the coefficients of $1$ and $i$ in the fractional fixed-point equation. Its determinants are norms from the unramified quadratic extension and hence have even valuation. The two base coordinates $i,-i$ are $\mathrm{GL}_2(\mathbf Z_p)$-equivalent. The determinant of each basis change in (2) has odd valuation. Consequently no integral target basis can place any of these Hodge–Tate coordinates at either of the two base coordinates.

### The uniform approximation on the units

For $T=x^n$ a direct finite geometric sum gives
$$
     e_{-1}h_w(x)=x^{-1}\frac{T}{T-w^n}.
$$
For $w=pz_0$ and $x\in\mathbf Z_p^\times$ the fraction equals $1$ modulo $p^n$. For $w=(a+z_0)/p$ the fraction lies in $p^n\mathcal O_{\mathbf C_p}$. These are uniform sup-norm bounds. The angular projection gives the full power $n$, including for the single inside point; merely bounding the unprojected interior Cauchy kernel would give one power of $p$. Define on $G=1+p\mathbf Z_p$ the continuous function
$$
 B_p(s)=\frac{s^n}{s^n-(pz_0)^n}
       +\sum_{a\bmod p}\frac{s^n}{s^n-((a+z_0)/p)^n}.
$$
Since $x^n=\langle x\rangle^n$, the trace is exactly
$S_p=\mu(x^{-1}B_p(\langle x\rangle))$ and $\|B_p-1\|_{\rm sup}\le p^{-n}$. The same statements with the respective bounds apply to the separate fractions. No sum of $p$ errors costs a factor in the nonarchimedean norm.

### Integral Katz normalization and the fixed unit

Let $\mathscr K_p$ on $G$ denote the measure with finite character values
$$
    \mathscr K_p(\rho)=L^{J}_{\mathfrak p,\mathrm{Katz}}
                         \big(\lambda(\rho\circ N_{J/\mathbf Q})\big)
$$
for finite wild $\rho$, including $\rho=1$. Its norm is at most one in the normalization of the finite-character Kronecker formula. We recall the integral input. [De Shalit, *Iwasawa Theory of Elliptic Curves with Complex Multiplication*, II.4.12(i), (ii), Remark (i), II.4.14, II.4.16 (49), and II.5.2](https://djvu.online/file/gQB4wIcHwcVza) constructs the integral measure for a nontrivial finite modulus prime to the distinguished place. Here the fixed prime $\mathfrak l$ of norm $\ell$ is nontrivial. Taking compatible moduli $\mathfrak l\bar{\mathfrak p}^{\,j}$ gives the integral two-variable measure as in II.4.14. De Shalit's inverse character in (49) amounts to pushforward by inversion. The finite-character logarithm formula uses these same measures. In [Ferrara, Theorems 5.3 and 5.5 and Remark 5.4](https://arxiv.org/pdf/1904.10561v2), the period exponent at finite characters is zero. Weighting the measure by the unit-valued $\lambda$, pushing forward by the cyclotomic norm onto principal units, and inverting the character convention where necessary preserve its integral bound. Thus the displayed moments specify an integral measure. Equality is determined over characteristic zero by finite Fourier inversion and density; integrality came from the construction and needs no division by varying wild orders.

The full signed comparison [R34, (4)](R34-nonzero-specialization-of-the-signed-katz-symbol-period.md), at $t=1,s=0$ and $\psi=\omega\rho$ gives
$$
    \mathscr K_p(\rho)
        =k_p\ \mu(y^{-1}\rho^{-1}(y)),\qquad
    k_p=-P_-(1)\langle\sqrt{-|D_J|}\rangle^{-1}\ne0.
$$
The value $\alpha=+1$ and the character on the Katz side is $\lambda=\chi^c$ for this orientation. R34 proves the nonzero common scalar; knowing only ratios of meromorphic weight specializations would not suffice. For every continuous $B$ on $G$ this identity of bounded measures gives
$$
  k_p\,\mu(y^{-1} B(\langle y\rangle))
       =\mathscr K_p\big(B(s^{-1})\big).                           \tag{3}
$$
There is no assertion that $k_p$ is a unit in the valuation ring. It cancels from the ratio in (1). Independently of this eigensymbol comparison, the same proof below establishes the valuation estimate for the canonical Katz measure paired with these true quotient coordinates.

R28 gives $\mathscr K_p(1)=-(2/e_\ell)(1-p^{-1})\log_v U_\ell$, with $U_\ell$ a fixed global nontorsion unit in the quadratic extension $H_\ell/J$ of character $\lambda$. Since $p$ splits in $J$ and $\lambda(\mathfrak p)=+1$, $H_{\ell,v}=J_{\mathfrak p}=\mathbf Q_p$. In particular $U_\ell^{p-1}\in1+p\mathbf Z_p$, and
$$
 \begin{aligned}
  v_p(\log_v U_\ell)
    &=v_p(U_\ell^{p-1}-1)\\
    &\le\frac{\log|N_{H_\ell/\mathbf Q}(U_\ell^{p-1}-1)|}{\log p}\\
    &\le\frac{[H_\ell:\mathbf Q]\log 2+
      (p-1)\sum_{\sigma:H_\ell\hookrightarrow\mathbf C}
                      \log\max(1,|\sigma U_\ell|)}{\log p}.
 \end{aligned}
$$
The logarithm is an isometry on $1+p\mathbf Z_p$ for odd $p$ and $p-1$ is a unit. The norm is a nonzero rational integer, by global nontorsion and integrality. The degree-one place contributes the full displayed valuation to the valuation of the norm. The final estimate follows by bounding the factor for each complex embedding separately. Thus, outside the finite divisors of $2e_\ell$,
$$
 0\le v_p\mathscr K_p(1)=v_p(\log_v U_\ell)-1
      <p-1
$$
for every sufficiently large indicated $p$. This allows $U_\ell$ to have exceptional first logarithmic digits.

By (3) and the integral norm bound,
$$
 v_p\big(k_p(S_p-M_p)\big)\ge n,\qquad
 k_p M_p=\mathscr K_p(1)\ne0.
$$
Subtracting the valuation of the second identity from the first proves (1) and hence nonvanishing. The separated summand bounds follow by applying precisely the same comparison to the corresponding one-term functions.

### Scope of the period comparison

The eigensymbol here belongs to the primitive tame newvector line. [R30](R30-original-theta-real-structure-and-fixed-stark-cusp-period.md) obtains that form from the actual R23 toric section by its finite tame projection, with the Tate-differential factor specified there. The trace above tests this eigensymbol's unit measure, with the same $\{0\}-\{\infty\}$ cuspidal divisor throughout, on the Hodge–Tate positions of the actual targets (2).

In R27 the local trivialization comes from the Gauss–Manin period solutions $tU$ and $B$. In that de Rham frame $B(t_C)=0$ at all the actual quotient nodes, giving $X=tU/B=\infty$ and $\tau_{\rm per}=-i$. R27 then integrates the primitive of $F_\theta(t)\,dt/((1-z)tU(t))$ from the center to these nodes. The full-level Hodge–Tate coordinates in (2) use the rational Tate lattices. On the Lubin–Tate tower the Hodge–Tate map has the standard split-group equivariance and depends on the full Tate marking; its companion crystalline Gross–Hopkins period descends to level zero and uses the framing isocrystal, as in [Scholze, §III.1](https://www.math.uni-bonn.de/people/scholze/Torsion.pdf) and [Scholze, §3](https://arxiv.org/pdf/1506.04022). These constructions explain the two coordinate systems. An identity between the R27 de Rham primitive and the signed Cauchy trace of this theorem would be a further assertion. The bound (1) concerns the Hodge–Tate trace only; it gives no error estimate for the R27 integral.

One can measure the basis dependence with a single simultaneous change. Apply $\left(\begin{smallmatrix}0&-1\\1&0\end{smallmatrix}\right)$ to each of the full target Tate bases and, if desired, to the source basis. It fixes the source quotient ratio $z_0=\pm i$ and sends every target ratio to $w_C'=-1/w_C$. Keep the distribution $\mu$ and its unit coordinate fixed, and put $S_p'=\sum_C\mu(e_{-1}h_{w_C'})$. There are now $p$ inside poles of valuation $1$ and one outside pole of valuation $-1$. Therefore the corresponding function on $G$ differs from the integer $p$ by sup norm at most $p^{-n}$. Equations (1)–(3) give
$$
       v_p(S_p'/M_p-p)\ge p-v_p(\log_v U_\ell).
$$
In particular $S_p'/M_p$ has valuation one for large $p$, while $S_p/M_p$ has valuation zero. The underlying curves, tame markings, and R27 primitive are unaffected by this change of full $p$-level coordinates. The calculation changes the poles while holding the coefficient distribution fixed. A simultaneous equivariant change of coefficient vector or a transformation of Hodge-line factors would require its own formula; the two bare traces alone cannot define one marking-independent period on the curve at level zero.

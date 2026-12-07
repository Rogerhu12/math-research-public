# The split bad-place Yang test and the usual Selmer inequality for the two lines at 37

Let $K=\mathbb Q(\delta)$, $\delta^2=-3$, $\omega=(-1+\delta)/2$, $q=37$ and $B=37^j$, $j=1,3$. Write $\psi_B$ for the CM character of $E_B:y^2=x^3+B$ of positive algebraic type. Let $F_j$ be the monic degree-74 section on $y^2=x^3+1$ from the [norm-13 certificate](2026-12-07-two-rank-two-lines-at-thirty-seven-and-their-common-theta-factor.md). Use the ordinary unit Mellin transform of $F_j(\Omega_{p,1}\log(1+Z))$, in the principal character of $\mathbb Z_p^\times$, and denote it by $G_{j,p}$. For either curve and every $p>13$ split in $K$, $p\ne37$, one has
$$
2+\operatorname{corank}_{\mathbb Z_p}\Sha(E_B/\mathbb Q)[p^\infty]
  \ \le\ 2\operatorname{ord}_{T=0}G_{j,p}.
\tag{1}
$$
In particular, if either of the two first derivatives is nonzero for infinitely many such $p$, the corresponding fixed curve answers the finiteness question. A proof of horizontal nonvanishing of at least one of the two derivatives is still needed.

## The split character and the radial translate

Set $\chi=\psi_B|\cdot|_K^{-1/2}$ in Yang's unitary notation, and $\chi_m=\chi^{2m+1}$ for $6\mid m$. The primitive ideal conductor of $\psi_B$ is $\mathfrak f=(2\delta\cdot37)$. At $2$ and $3$ its local components agree with those of $\psi_1$, since $37$ is a sixth power in $K_2$ and $\mathbb Q_3$. At each of the two primes over $37$ the twist has exact tame conductor one, with inverse components on the two split units. In the split coordinate with $\delta_0\equiv16\bmod37$, its local character $\xi_j$ on $\mathbb F_{37}^{\times}$ is the complex lift of $b\mapsto b^{6j}$ under this embedding of $\mu_6$. This follows either from the tame symbol or from the principal idèle at $\gamma=(7+\delta)/2$: $\gamma/\bar\gamma\equiv18$ generates $\mathbb F_{37}^{\times}$, and $18^6=11=-\omega\bmod37$ is the inverse of the ideal twist value at $(\gamma)$. The infinities and the nonsplit epsilon factors therefore give the positive norm class of the base curve. The split local dichotomy imposes no extra sign. Use the representative $\alpha=37=N(5+2\delta)$ of this class. The conductor at both split primes and the characters on all bad compact groups are constant for $6\mid m$.

Yang's [1997 paper](https://people.math.wisc.edu/~tonghaiyang/thetashort.pdf), Corollaries 2.10(i), 2.13 and 2.14, supplies the split-place test in its **two** polarizations. In the diagonal coordinate $y$ its canonical unit vector is $\sqrt{37}\,\mathbf1_{1+37\mathbb Z_{37}}$. The torus element with first component $37$ at this split place and identity elsewhere acts by $\chi_{m,w}(37)|37|^{1/2}\phi(37y)$. Average the result over the compact unit torus, with Haar mass one. The outcome is
$$
 \frac{\chi_{m,w}(37)}{36}\,\xi_j(37y)^{-1}
            \mathbf1_{v_{37}(y)=-1}.
\tag{2}
$$
The global theta period here has torus character $\eta=1$. Translation by this idèle and subsequent compact averaging leave that period invariant, by its defining integral. Thus we may use the raw shell on the right of (2), with its scalar removed. This multiplies the canonical period by $36/\chi_{m,w}(37)$. Its absolute square is $36^2$ for every $m$. In particular the varying unitary value at a split uniformizer has been retained before taking the norm.

Yang's actual change of polarization (2.28) has kernel
$$
 |c|^{1/2}\psi(cx^2/2)\psi(cxy+cy^2/4),\qquad c=37\delta_0^3.
$$
It sends this raw shell to a function supported on $37^{-1}\mathbb Z_{37}$, constant on $\mathbb Z_{37}$-cosets. With $a=37x\bmod37$ its values are
$$
 f_j(a)=37^{-1/2}e_{37}(\delta_0^3a^2/2)
  \sum_{b\in\mathbb F_{37}^\times}
  \xi_j(b)^{-1}e_{37}(\delta_0^3ab+\delta_0^3b^2/4),
\quad e_{37}(t)=e^{-2\pi i t/37}.
\tag{3}
$$
Indeed write $y=b/37+t$ in each shell coset and integrate in $t\in\mathbb Z_{37}$; the integral cuts out exactly $37x\in\mathbb Z_{37}$. The finite chirped Fourier transform is invertible and $f_j$ is even since $\xi_j(-1)=1$.

## The dyadic sign and the global section

Use the additive character and $\mathbb Q\delta$ polarization of [R290](../results/R290-jzero-original-schwartz-local-weil-and-full-weight-square.md). Put $t=(1+\sqrt3)/\sqrt2$, $e_b=\mathbf1_{b/2+2\mathbb Z_2}$, $f_A=e_0-e_2$ and $f_B=e_1+e_3$. The vector at $2$ for $\alpha=37$ is $f_A-t f_B$. For reproducibility compare the dyadic matrices in R290 §4 with $\alpha=17$. The Hecke splitting character at $2$ is identical. In Yang's [1999 appendix](https://people.math.wisc.edu/~tonghaiyang/rank.pdf), (A1)–(A3), the $\omega$ Weil-index argument has valuation $-2$. The change $\alpha:17\mapsto37$ fixes this index since the odd factor is unchanged mod $4$. On inputs $b/2$ and outputs $a/2$ the raw kernel changes by $(-1)^{a+b}$, from the coefficient $3\alpha/2$ of $u^2-4uv+v^2$. Cancellation on the two nonintegral quarter-cosets uses only oddness of $\alpha$. The resulting matrix is $D M_{\omega,17}D$, where $D e_b=(-1)^b e_b$.

For $g_*=(-11+4\delta)/13$ and $-g_*$ the Weil-index arguments have odd valuations $5$ and $3$. Their odd unit factors change by $4\bmod8$, multiplying each splitting index by $-1$. For the positive generator the nonzero half-coset phases have exponents $\alpha(33a^2+33b^2-78ab)/32$ for $a=2-b\bmod4$; the difference for $37$ and $17$ is a half-integer in all four cases. The same conclusion on the even subspace holds for $-g_*$ by reversing the output variable in the central reflection. Hence the raw and splitting sign changes cancel. The same two compact generators and $-1$ as in R290 fix $f_A-tf_B$. Its norm squared is $3+\sqrt3$. At $3$ Yang 1999 Proposition 1.2 and Corollary 1.4 give $\mathbf1_{3^{-1}\mathbb Z_3}$, norm squared $3$: compared with R290, both $\chi_3(\delta)$ and the residue sign of $\alpha$ have changed sign, so the splitting on the even-conductor lattice is unchanged. All remaining finite places carry the same spherical function as in Yang 1997.

In the global sum the rational arguments are $n/(6q)$ and the finite coefficients are
$$
 a_n=v_2(n)f_j(n/6),\qquad
 (v_2(0),v_2(1),v_2(2),v_2(3))=(1,-t,-1,-t).
$$
They are even and periodic modulo $4q$. A nonzero coefficient exists by the Chinese remainder theorem and (3). Put $\tau=\delta/3$, $s=(1+\tau)/2=(1-\omega)^{-1}$ and $\Lambda=s\mathcal O_K$. The raw Fourier series of these coefficients has nome $e^{\pi i\tau/(4q)}$. Since $v_2(n+2)(-1)^n=-v_2(n)$, its translation by $s$ multiplies it by $e^{-\pi i(2q)s-2\pi i(2q)Z}$. Multiplication by $e^{2q\sqrt3\pi Z^2}$ gives an entire section of $\mathcal O(2qO)$ on $\Lambda$. Invariance of the compact projected finite vector at the global unit $\omega$ and evenness give the trivial $\mu_6$-weight of the resulting Hermite generator. The section is nonzero by uniqueness of Fourier coefficients.

We detail its specification by the previous eigenline certificate. On the degree-$74$ Heisenberg group, the normalized norm-$13$ trace implements the same unit action on marked translations as $\gamma/\bar\gamma$ or its inverse according to pullback convention: this follows by commuting each marked translation through both isogenies on the complete fibers. Irreducibility of the finite Heisenberg representation fixes the implementing operator up to scalar. Compare to the old $H((5+2\delta)z)$, with the same dyadic vector and split unit character trivial relative to the common splitting. Equivalently the two fixed axes for $E[37]$ give the two origin/constant vectors in the diagonal finite Schrödinger model. At $2$, the global unit type forces exactly the $f_A-tf_B$ line in that two-dimensional dyadic space for either axis. Its eigenvalue is $\rho_0=1+2\delta$ by the coprime square of isogenies. The ratio on (3) has exact order $6$ for $j=1$ and $2$ for $j=3$, since $18$ generates the split units. At weight zero Yang's formula below, together with the proved positive rank and the CM rank-zero theorem of Coates–Wiles, forces the origin mass to vanish. The norm-$13$ eigenline must therefore belong to the exact three-dimensional kernel computed in the previous certificate. Its three relative eigenvalues have distinct orders $1,2,6$. This specifies the entire section up to one nonzero complex scalar as $F_j$, independently of the pullback-inverse convention. It also supplies the common real line for *every* Hermite coefficient: after rigidification the coefficients of $F_j$ are rational. No approximation of a theta null is involved.

## From the same square to the complete primary group

Let $u=B^{1/6}>0$, $S_B(z)=u^{-6}F_j(uz)$, and take the differential $dx/(2y)$ on $E_B$. Thus the coefficient $s_6$ of $S_B$ is one. Use $\operatorname{Per}(E_B)=\Omega_B\Lambda$, $\Omega_{\infty,B}=s\Omega_B$, so $u\Omega_B=\Omega_1$ in the same lattice convention. The Hermite generator above is $C S_B(\Omega_B hT)$ for a fixed $C\ne0$, with
$$
\kappa=3q\sqrt3,\qquad h=\sqrt\kappa/(12q\pi i).
$$
This follows by summing the Hermite generating function with arguments $\sqrt\kappa\,n/(6q)$; the Gaussian cancels exactly since $2q\sqrt3\pi h^2=-1/(8\pi)$. Write $b_m$ for its exponential coefficients. For every $6\mid m$, Yang's Theorems 1.11, 2.6 and 2.15 give
$$
L(\psi_B^{2m+1},m+1)=C_0(4\pi)^m\,|b_m|^2/m!
$$
with a single positive $C_0$. In particular it is a constant across all critical weights. In the above raw coordinates the bad-place correction in Theorem 1.11 is $c(0)=(1+1/2)^{-1}37^{-1}(1-1/37)^{-2}=37/1944$. Since $K$ has class number one, norm-one idèles modulo rational elements have representatives with all finite components compact, and the stabilizer is $\mu_6$. Thus the projected global toric period is the single theta value times the fixed quotient volume. The raw shell period contributes the $36^2$ in (2), the raw dyadic and triadic squared norms are $3+\sqrt3$ and $3$, and the archimedean squared norm is $m!/((4\pi)^m\sqrt{2\kappa})$. Equivalently, with the R290 volume convention, $C_0=\pi\sqrt{222\sqrt3}/(666\sqrt3(3+\sqrt3))$.

As $6\mid m$, $h^m$ is real. The norm square uses $|C|^2$ and the square of the *same* coefficient of $S_B$. With $S_B=\sum s_m z^m$, the period calculation of [R295 §§2–4](../results/R295-jzero-original-ordinary-central-square-and-full-selmer-bridge.md) now gives
$$
\frac{(2\pi/\sqrt3)^m L(\psi_B^{2m+1},m+1)}
 {m!\Omega_{\infty,B}^{\,2m+1}}
 = A_B\,74^{-m}s_m^2.
$$
Here $A_B$ is fixed and nonzero, and algebraic by the CM algebraicity at $m=6$ and $s_6=1$. In the same CM period convention the two Katz interpolation factors are both $1-\pi_B^m/\bar\pi_B^{m+1}$, $\pi_B=\psi_B(\mathfrak p)$ in the connected embedding. The finite conductor of $\psi_B^{2m+1}$ is constant. Using $m=m_0+(p-1)p^n$ exactly as in R295 gives the analytic identity on the principal anticyclotomic branch
$$
 \mathcal K_{B,p}(T)=A_B\Omega_{p,B}(1+T)^{-a_{74,p}}G_{B,p}(T)^2,\qquad
 a_{74,p}=\log_p\langle74\rangle/\log_p(1+p).
$$
Here $G_{B,p}$ is the unit Mellin transform of $S_B(\Omega_{p,B}\log(1+Z))$. The formal CM isomorphism for the chosen sixth root, defined over the maximal unramified integers at the indicated good primes, lets one take $\Omega_{p,B}=u^{-1}\Omega_{p,1}$. Consequently $G_{B,p}=u^{-6}G_{j,p}$. The boundedness needed in the limit follows from the odd ordinary sigma of the $j=0$ curve and the fixed denominators of $F_j$, whose prime divisors are at most $13$.

Finally $[K(\mathfrak f):K]=3\cdot2\cdot36^2/6=1296$, coprime to the primes in (1). The positive-sign ordinary CM main-conjecture comparison, [Agboola–Howard Theorem 2.4.17(1)(b),(c)](https://web.math.ucsb.edu/~agboola/papers/bisi_aif_2006.pdf), gives a nonzero characteristic generator for the usual anticyclotomic $\mathfrak p$-primary Selmer dual equal to this branch up to a unit. The auxiliary ideal $(5)$ gives $\psi_B((5))=-5$ by supersingularity and trace zero at this inert prime, so its central smoothing factor is a unit. The connected mod-$p$ inertia action of order $p-1$ gives the base-level Selmer injection over the anticyclotomic pro-$p$ extension as in R295 §5.2. The rational $3$-isogeny $E_B\to E_{-27B}=E_B^{(-3)}$, the quadratic restriction decomposition, and exchange of CM factors by conjugation identify the base $\mathfrak p$-corank over $K$ with the entire rational $p^\infty$-Selmer corank. It is at least $2+\operatorname{corank}\Sha[p^\infty]$ by the independent rational points. The order of the characteristic generator bounds this corank from above. This proves (1), including the criterion with the usual complete primary group.

The fixed arithmetic implications apply to both curves separately; the complex and local constants above give no horizontal nonzero value by themselves.

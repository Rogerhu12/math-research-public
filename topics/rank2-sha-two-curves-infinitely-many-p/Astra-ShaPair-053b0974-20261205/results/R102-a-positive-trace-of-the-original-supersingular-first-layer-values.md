# A real cyclotomic trace for the two original curves at supersingular study primes

Let $E_d:y^2=x^3-d^2x$, $d=137,219$, and fix the real periods of these actual curves. For all sufficiently large $p\equiv3\bmod4$, write $L_d^+(T)\in\mathbb Z_p[[T]]$ for Pollack's cyclotomic function in the normalization of Pollack–Rubin (10), with $\gamma=1+p$, and $a_d=[T^2]L_d^+$. There is a single nonnegative rational trace $H_p$ with a fixed denominator bound, independent of $p$, for which
$$
                 H_p\equiv -(a_{137}^2+a_{219}^2)\pmod p.                 \tag{1}
$$
In particular $p\nmid H_p$ implies that the usual $p$-primary group of at least one of the two original curves vanishes.

Put $\zeta=\zeta_p,\ D=(1-\zeta)(1-\zeta^{-1})$. At the fixed levels of the two newforms use the rational plus modular symbols $[r]^+_d$ normalized by their real periods. There is a common fixed integer $B>0$ with $B[r]^+_d\in\mathbb Z$ for every rational cusp $r$. Indeed the relative homology of each modular curve with its cusps is finitely generated, and the normalized rational plus-symbol homomorphism takes rational values on a fixed finite set of generators. Set
$$
 \theta_d(Z)=\sum_{b\in(\mathbb Z/p^2)^\times}[b/p^2]^+_d Z^{j(b)},
 \qquad (1+p)^{j(b)}\equiv b/\omega(b)\pmod {p^2}.
$$
The order-$p$ characters under consideration are primitive of conductor $p^2$. Birch's modular-symbol integral and Pollack–Rubin (10) give $\theta_d(\zeta)=-L_d^+(\zeta-1)$, since $\omega_1^+=1$. Conjugation gives the same identity at $\zeta^{-1}$. This finite-layer specialization for a single elliptic curve is also written out in Chang–Xiao, Lemma 3.7. Their computed curve is $y^2=x^3+39x$.

Define
$$
 H_p=\operatorname{Tr}_{\mathbb Q(\zeta)/\mathbb Q}
          \frac{\theta_{137}(\zeta)\theta_{137}(\zeta^{-1})
                     +\theta_{219}(\zeta)\theta_{219}(\zeta^{-1})}{D^2}.
                                                                    \tag{2}
$$
Every complex summand is nonnegative. Since $D$ is supported only above $p$, $B^2H_p$ is integral away from $p$. To check the remaining place and the residue, write $t=\zeta-1$. For both $d$, the exact signed main conjecture and ground-level control over $\mathbb Q$ give $L_d^+(T)=T^2A_d(T)$ with $A_d\in\mathbb Z_p[[T]]$: the base rational rank is two, so the dual signed Selmer localized at $(T)$ has at least two cyclic blocks. The ratio in (2) at this place is exactly $\sum_d A_d(t)A_d(\zeta^{-1}-1)$. Therefore it is integral and reduces modulo $t$ to $\sum_d a_d^2$. Every Galois conjugate has the same residue. The rational trace is $(p-1)\sum_d a_d^2\bmod p$, since $(t)\cap\mathbb Z_p=(p)$. This proves (1) and $B^2H_p\in\mathbb Z$.

Here $-1$ is a nonsquare modulo $p$, so the residue detects precisely whether at least one of the signed quadratic coefficients is a unit. For that curve the characteristic ideal of its signed dual $X^+$ is $(T^2)$; the two required augmentation blocks are both simple. Hence $TX^+$ vanishes after localization at every height-one prime and is finite. The no-finite-submodule conclusion in Pollack–Rubin, Theorems 4.3 and 6.3, and their proof of Theorem 8.2 gives $TX^+=0$. The same conclusion excludes any finite $\mathbb Z_p$-torsion of $X^+$, so $X^+\simeq\mathbb Z_p^2$. Their Lemma 8.3 identifies the usual base Selmer dual with $X^+/TX^+$, and the full rational Mordell–Weil subgroup already has corank two. This gives the stated vanishing.

The archimedean sign uses complex conjugation in the same field that is totally ramified at the study prime. Strict positivity would still allow $p\mid B^2H_p$. In the full order-$p^n$ value field, setting $e=\varphi(p^n)$, the different has exponent $ne-p^{n-1}$, and the trace ideal of $(\zeta_{p^n}-1)^k$ has exponent $\lfloor(ne-p^{n-1}+k)/e\rfloor$. This trace-ideal formula follows from the inverse different: the integral trace pairing has dual lattice $\mathfrak D^{-1}$, so the largest rational power of $p$ containing the trace of the indicated fractional ideal is the displayed floor. For $p>11$ the exponents are identical at $k=4$ and $k=8$ for every $n\ge1$. The division in (2) makes the first-layer residue visible. An estimate or congruence that prevents $p\mid B^2H_p$ at infinitely many inert primes is still needed for this approach.

Sources: R. Pollack and K. Rubin, *The main conjecture for CM elliptic curves at supersingular primes*, Annals of Mathematics 159 (2004), §§6–8, (10), Theorem 7.3 and Lemma 8.3, https://annals.math.princeton.edu/2004/159-1/p11 . X. Chang and Y. Xiao, preprint, Lemma 3.7, https://arxiv.org/html/2611.38422v1#S3.SS4 . The computation there has a fixed finite prime range; (1) follows directly from the published interpolation and the trace.

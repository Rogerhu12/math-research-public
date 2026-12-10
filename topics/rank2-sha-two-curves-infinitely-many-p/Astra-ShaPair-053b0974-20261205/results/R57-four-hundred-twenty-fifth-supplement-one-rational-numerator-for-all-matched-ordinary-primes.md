# R57.425. One rational numerator pays for both ordinary groups at all matching primes

Keep $M=KF,\ K=\mathbf Q(i),\ F=\mathbf Q(\sqrt{-30003})$ and the primitive forms and character of R423. Use the same lemniscatic period $\Omega$ of $E_1$ as in R391. For $s=Bx>k=By>0$ define
$$
 C_{s,k}=\frac{2\pi^{2s}(s+k)!(s-k)!}{\sqrt{30003}\,\Omega^{4s+2}}\,
                         L(f_s\times g_k,s+k+1).                     \tag{1}
$$
There is a **fixed finite set** $S_0$ such that $C_{s,k}\in\mathbf Z[S_0^{-1}]$ for all these pairs. For nonzero centers, all sufficiently large $p\equiv1\bmod4$ and all $n\ge1$ satisfying
$$
      (p-1)p^{n-1}\mid s,\qquad(p-\chi_F(p))p^{n-1}\mid k/h,          \tag{2}
$$
we have the exact equality
$$
 v_p(C_{s,k})=\operatorname{length}_{\mathbf Z_p}
                \operatorname{Sel}_{\rm BK}(\mathbf Q,A_{x,y,p}).
                                                                        \tag{3}
$$
In particular the reduced numerator of the **same** nonzero rational number is divisible by
$$
       \prod_p p^{\,4n_p+\sum_{d=137,219}
              \operatorname{length}_{\mathbf Z_p}\mathrm{Sha}(E_d/\mathbf Q)[p^{n_p}]}
                                                                        \tag{4}
$$
for any selection of matching ordinary primes at the indicated depths. This assertion does not depend on common choices of $p$-adic periods as $p$ varies.

## 1. Rationality without a period conjecture

In G. Kings, D. Loeffler and S. Zerbes, [*Rankin–Eisenstein classes and explicit reciprocity laws*](https://arxiv.org/pdf/1503.02888) (2017), Remark 2.7.1 and Theorem 2.7.2 (Shimura), fix the higher form $f_s$ of weight $r=2s+2$. Compare $g_k$ to the auxiliary normalized rational CM form $g^0=\theta_K(\psi^8)$ of weight 9, level 4 and character $\chi_{-4}$. Its inducing character on principal ideals is $z\mapsto z^8$, as the finite unit factor is killed. Both centers are in the closed critical range $[r',r-1]$ for their respective lower weights $r'$; the exponent of $2\pi i$ is $r$ in each case.

The imprimitive convention there gives exactly the primitive tensor in both cases. For the target the levels are coprime. For the reference only 2 needs checking: $a_{2^j}(f_s)=0$ for $j>0$, and both primitive Gaussian summands have trivial Euler factor there since their odd powers keep the dyadic conductor. Indeed by tensor induction the reference center is
$$
        L(\psi^{2(s+4)+1},s+5)\, L(\psi^{2(s-4)+1},s-3).
$$
For the second factor use $\bar\psi^8=\mathrm N_K^8\psi^{-8}$. Each is nonzero by the odd reference integers of R391 at $s+4,s-4$, and the product times $\pi^{2s}/\Omega^{4s+2}$ is rational by R391 (1).

The factors in the two Shimura normalizations cancel except for the Gauss sums of the lower nebentypes, whose ratio is $G(\chi_{-30003})/G(\chi_{-4})=\sqrt{30003}/2$ by the quadratic Gauss sum formula. This proves (1) rational, including its indicated square root.

## 2. Fixed complex and integral period frames

Use the CM type $\Sigma$ induced by the conjugate embedding of $K$ as in R423. The CM abelian surface of lattice $\Sigma(\mathcal O_M)$ is isogenous to $E_1^2$ by a fixed isogeny over a number field. In fact $\mathcal O_K+\sqrt{-30003}\mathcal O_K$ is a full sublattice of $\mathcal O_M$. Its embedding matrix has columns $(1,1)$ and $(\sqrt{-30003},-\sqrt{-30003})$ up to the order of embeddings. Applying this matrix to the square Gaussian product lattice gives the sublattice. The elliptic period lattice for the algebraic differential of $E_1$ differs from the Gaussian lattice by $\Omega$ up to a fixed algebraic multiplier, in the normalization of R389–391. The analytic isogeny is algebraic, with finite torsion kernel over a number field; this also supplies an algebraic CM model by taking the quotient. All endomorphisms and the chosen finite isogenies descend after a fixed finite extension.

Choose algebraic eigenbases of differentials, also on the dual. Integrating after pullback in the displayed Gaussian coordinates shows that every component period on a CM homology generator is $\Omega$ times a fixed nonzero algebraic number. The dual has the same property, using a fixed polarization and conjugating the labelling if needed. After inverting a fixed finite set these bases are integral, the isogenies are étale, and the algebraic multipliers are units at every remaining prime. The same computation applies to a fixed fractional-ideal lattice by commensurability. At ordinary primes the components of the $p$-adic period are units: they compare the integral eigenbasis with the differentials of an Igusa trivialization on the connected formal group. In Gaussian coordinates this is the product of the two ordinary elliptic comparisons, with the fixed isogeny and change-of-basis determinants units.

## 3. The primitive Katz interpolation

Take the Hida–Tilouine normalization of R423, [*Anti-cyclotomic Katz p-adic L-functions and congruence modules*](https://www.numdam.org/article/ASENS_1993_4_26_2_189_0.pdf) (1993), Theorem II pp. 192–193 and (4.4a,b). The idele infinity type has $m_0=1$, $d=(s+k,s-k)$ on the two components of $\Sigma$. In that normalization the gamma arguments give $(s+k)!(s-k)!$, the power of $\pi$ in the numerator is $|d|=2s$, and the powers of the complex and $p$-adic component periods are $1+2d_\sigma$, summing to $4s+2$.

Use the fixed prime-to-$p$ conductor itself. The primitive conductor primes contribute no omitted Euler factor; the $p$-part of the finite conductor is trivial. The different, discriminant, polarizing element, unit index, roots of unity and powers of 2 in Theorem II affect valuations at most on a fixed finite set: the only variable exponents there are on fixed algebraic numbers. Here one fixes a purely imaginary polarizing element with the required signs once, using the fractional polarization ideal attached to it, and excludes its bad primes. Equivalently one may use the modified complex periods incorporating $-\operatorname{Im}\vartheta/\pi$ with the corresponding complex gamma factors. The power of $\pi$ is the one above in the unmodified frame.

For each prime $\mathfrak P\in\Sigma_p$ the two factors use $\lambda(\mathfrak P^c)$ and $\lambda^*(\mathfrak P^c)$ with $\lambda^*(\mathfrak a)=\lambda(\bar{\mathfrak a})^{-1}/\mathrm N\mathfrak a$, hence $\lambda^*=\lambda$ by $ww^c=\mathrm N_M$. If $p$ splits completely, the valuations at $\mathfrak P^c$ of these ideal values are $s+k,s-k$, in some order as $\mathfrak P$ varies. Indeed the Gaussian part has valuation $1+s$ at the nonconjugate embedding, the other angular part contributes $\pm k$ by the principal formula after raising an ideal to $h$, and division by the norm subtracts 1. If $p$ is inert in $F$, the norm to $K$ squares the corresponding prime and the norm to $F$ is $(p)$, giving valuation $2s$. In particular all Euler multipliers are units in the interior. This also specifies which prime appears in the formula.

Thus the normalized primitive value of R424 and (1) differ locally only by units. This proves (3) and then (4) by R423–424 and the usual Kummer exact sequence; the rational torsion has order prime to every sufficiently large $p$.

## 4. The other primes

Apply G. Kings and J. Sprang, [*Eisenstein–Kronecker classes, integrality of critical values of Hecke L-functions and p-adic interpolation*](https://arxiv.org/pdf/1912.03657), Ann. of Math. 202 (2025), Theorem 4.10 in the linked version. Their ideal infinity type is $\beta-\alpha$, here $\alpha=1+d$ on $\Sigma$ and $\beta=d$ on the conjugate type. This is critical. All ideal values lie in the fixed field $M$. The finite conductor $\mathfrak f$ is fixed, nontrivial and dyadic: the angular characters and the genus character are unramified, and $M/K$ is unramified above 2, so the ramified dyadic character of $E_1$ remains ramified. Take the lattice $\mathcal O_M$ and the integral frames of §2, enlarging the fixed field of definition to include the required $\mathfrak f$-torsion section and localizing at a fixed finite set so that all the models, structures and bases extend.

Take the auxiliary ideal $\mathfrak c=(3)$ of norm 81. Here $\lambda(\mathfrak c)=1/9$, since both ideal norms down to the quadratic fields are $(9)$, $\psi((9))=9$, and the angular and genus factors are trivial on these rational ideals. Thus the smoothing multiplier is always $81/9-1=8$. The theorem's factorial is $(s+k)!(s-k)!$, its power of $2\pi i$ is $2s$, and its period denominator has $4s+2$ factors from the surface and its dual. By §2 it follows that (1) is integral over the integers localized at one fixed finite set. Intersect with $\mathbf Q$ to conclude.

Under failure of G1 the exponents in (4) are at least $8n_p$. No estimate on the variable numerator or on the powers of the fixed denominator primes has been used to infer a contradiction.
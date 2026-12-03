# R52. The ordinary signed logarithmic moment is a single holomorphic CM-family tangent at the original marked point

**已证明（中间结论）。** Let $p$ be a sufficiently large prime split in $I=\mathbf Q(i)$. Fix one of the R23 rows and the actual ordinary canonical point $x$ of its fine marked curve, with Igusa basis compatible with its chosen ordinary embedding. Let $K_\theta(T)$ be the signed Mellin series of [R49](R49-ordinary-serre-tate-measure-and-the-original-signed-square.md). There are two explicitly specified $p$-depleted holomorphic CM families, normalized below by a fixed finite tame operator on the R23 newform. At the chosen point one family has zero value identically. The derivative of the other is exactly $K_\theta'(0)$ after one stated Igusa frame factor. In particular only that one derivative is needed for R49's original usual-finiteness criterion. Nonvanishing of the derivative is not assumed.

## From the raw measure to the actual modular circle operator

Take the canonical ST coordinate associated with the Igusa basis and principal polarization. Write the canonical Igusa differential as $\widehat\omega=c(q)\omega_{\rm raw}$. For a prime-to-$p$ Gaussian $[\beta]$ of infinite angular order fixing all the tame data, the target and source Igusa bases give $\phi^*\widehat\omega_{\rm tgt}=\beta\widehat\omega_{\rm src}$. This follows from its action by $\beta$ on the connected multiplicative group, first on the closed fiber and then on its canonical multiplicative lift. The R49 coordinate action is $q\mapsto q^{\beta/\bar\beta}$ and the original multiplier satisfies $\lambda B_{\rm src}=\beta B_{\rm tgt}$. Therefore $(cB)(q^{\beta/\bar\beta})=(cB)(q)$ on the formal disk. Comparison in $\log q$ shows $cB$ is the constant $c_0=c(1)\in W^\times$. In this weight-one convention
$$
               G_\theta(q)=B F_\theta^{\rm raw}=c_0 F_\theta^{\rm Ig}.
                                                               \tag{1}
$$
The same proof works for the reference. For a previous choice of ST parameter that differs by exponentiation by a unit $a$, the slope at zero is unchanged because the extra logarithmic term is a constant times $K_\theta(0)=0$. We use the canonical paired bases in what follows.

Write $\ell_p(x)=\log_p(x)/\log_p(1+p)$ on $\mathbf Z_p^\times$, and $T=(1+p)^s-1$ for the formal weight variable. Let $\mathfrak D_T$ be the Katz modular-function operator with continuous coefficient test $1_{\mathbf Z_p^\times}(x)(1+T)^{\ell_p(x)}$. It exists coefficientwise on the whole ordinary Igusa tower by [Howe, *A unipotent circle action on p-adic modular forms*, Theorem A, Corollaries 6.3.1 and 6.5.1, §7.1](https://www.ams.org/btran/2020-07-06/S2330-0000-2020-00052-1/S2330-0000-2020-00052-1.pdf). On a Tate expansion it multiplies the $n$-th Fourier coefficient by this test at $n$. On the paired ST expansion it multiplies the Amice measure by the same test (the opposite signs of the two circle-coordinate conventions have no effect since the test is even). The same published paper is available as [arXiv:2003.11129v2](https://arxiv.org/pdf/2003.11129v2). This is also the ordinary measure convention of [Castella–Hsieh, §3.1 and Lemma 3.1](https://web.math.ucsb.edu/~castella/HeegnerCycles.pdf). Consequently the **entire** identity at the specified point is
$$
                K_\theta(T)=c_0(\mathfrak D_T F_\theta^{\rm Ig})(x).
                                                               \tag{2}
$$
No equality between the cusp point and $x$ is used.

## The constant tame vector and its two weight lifts

Write $f$ for the primitive algebraic theta newform of $\theta$, normalized by first Tate coefficient one, in its Katz realization. By the actual R23 construction choose a finite tame translate sum $A=\sum_g b_gR_g$ with $Af=F_\theta^{\rm Ig}$. Here $R_g$ denotes the representation on functions for the tame group in Howe's Theorem A. At weight one its normalization differs from the adelic determinant-normalized translate by a nonzero fixed algebraic determinant scalar that is included in $b_g$. All chosen operators have finite support at a fixed set of tame primes, excluded from $p$. The single algebraic scalar specifying the R23 vector is also included. On smooth finite-level forms we can further insert after $A$ the compact-unit torus projector $P$ onto character $\xi_{0,f}^{-1}$ at all tame primes where the translates or R23 section may be nonspherical. This fixes $Af$, by R23 §2. A fixed finite average suffices: choose a common open subgroup of the unit torus in the principal level of every translated vector considered and in the character kernel. The newforms at the varying weights below have the same tame newvector level, since their variable algebraic Gaussian powers have conductor one. The chosen open subgroup can therefore be taken independent of weight. At other tame places the spherical vectors are already invariant under the full integral torus. For torus units $\det_{\rm ur}=1$ and there is no normalization difference between the moduli and unitary automorphic actions. In particular $P$ imposes the character on the actual local vectors including the oriented split prime of R23.

For clarity, use the group representation convention $R_gR_hR_g^{-1}=R_{ghg^{-1}}$ and set $a_g=\det_{\rm ur}(g)=\prod_{\ell\ne p}|\det g_\ell|_\ell$ as in Howe. Theorem A gives conjugation on the circle by exponent $a_g$. Thus pulling the circle past $R_g$ on its left replaces its variable by its $a_g^{-1}$ power. In particular
$$
                 \mathfrak D_T R_g=(1+T)^{-\ell_p(a_g)}R_g\mathfrak D_T .
                                                               \tag{3}
$$
The units test and the weight zero depletion commute with every $R_g$. Define
$$
 A(T)=P\sum_g b_g(1+T)^{-\ell_p(a_g)/2}R_g ,
 \qquad A(0)f=F_\theta^{\rm Ig}.
                                                               \tag{4}
$$
This explicit half-determinant exponent will count twice when the two family derivatives are added.

For every ideal $\mathfrak a=(z)$ prime to $p$ and the conductor of $\theta$ use either generator $z$ up to Gaussian units. The two units $x_+(\mathfrak a),x_-(\mathfrak a)$ in $\mathbf Z_p^\times$ are its two Gaussian embeddings, labeled so that the first has the finite ideal orientation of $\bar\psi_b$ up to a Gaussian unit. Their product is $N\mathfrak a$, and their principal components are independent of the chosen generator. Define the two normalized, $p$-depleted primitive CM families by their Tate series
$$
 f_\pm(T)=
 \sum_{p\nmid N\mathfrak a}
       \theta(\mathfrak a)(1+T)^{\ell_p(x_\pm(\mathfrak a))}
                                 Q^{N\mathfrak a}.                \tag{5}
$$
Here $Q$ is the Tate parameter, and ideals dividing the conductor of $\theta$ are omitted by the usual zero convention. No imprimitive omission at $2b$ has been made. At $T=(1+p)^s-1$ for $s\ge0$ divisible by $8(p-1)$, the unit ambiguities disappear. The two algebraic Hecke characters on all ideals prime to the conductor of $\theta$ are the two powers $z^s,\bar z^s$ times $\theta$. The powers of the generator are primitive conductor-one characters (including at $2b$), because $4\mid s$ and the Gaussian unit ambiguity disappears. Thus (5) is the ordinary CM Hida theta family with all $p$-divisible Fourier indices removed, in each of the two orientations. More explicitly at these weights it is the $p$-depletion of the classical holomorphic Hecke theta form of weight $1+s$, with the conjugate ideal label used to write the other CM type holomorphically. At a split prime these theta forms have an ordinary root, and $p$-depletion of a stabilization is the same as depletion of the primitive form. This remains valid when the two weight-one refinements coincide.

One can obtain the analyticity needed here directly without any étaleness or simple-root hypothesis at weight one. Every coefficient in (5) belongs to $\mathcal O[[T]]$ with a uniform Gauss bound: its integrality is unchanged by summing finitely many ideal contributions. The classical depleted forms at the indicated dense weights converge in the cuspidal $Q$-expansion norm whenever the weights converge. On the primitive connected level the ordinary Katz space is the completion for this norm (Howe, §1.2, §7.1). Coefficientwise derivatives at zero also exist in this completed norm: after truncation to first order the uniform error is bounded by $|T|_p^2$. Equivalently recover higher coefficients successively by differences, taking dense weights tending to zero in the complete module after scalar extension. Evaluation on ordinary Igusa points and the finite tame translations are continuous there. This suffices to form
$$
                       \mathcal G_\pm(T)=A(T)f_\pm(T).
$$

At zero, $f_+(0)=f_-(0)=\mathfrak D_0 f$. In the primitive Tate expansion the logarithmic derivatives in (5) add to $\mathfrak D'_0 f$ since $\ell_p(x_+)+\ell_p(x_-)=\ell_p(N\mathfrak a)$. The ordinary expansion principle gives the equality of the modular functions. Equations (3),(4) then imply, on the actual marked level,
$$
 (\mathfrak D_T F_\theta^{\rm Ig})'_{T=0}
     =\mathcal G_+'(0)+\mathcal G_-'(0).                       \tag{6}
$$
Indeed the two derivatives of the factor in (4) add to the derivative of $(1+T)^{-\ell_p(a_g)}$, multiplying $R_g\mathfrak D_0 f$. This accounts even for the nonunit determinant of a finite translate at a tame place.

## The whole vanishing branch at the original CM point

For classical $s$ as above, use unitary local normalizations. The two primitive dihedral representations are
$$
   \pi_{\pm,s}=\operatorname{AI}_{I/\mathbf Q}(\theta\rho^{\pm s}),
       \qquad \rho=\bar\psi_b/|\bar\psi_b|.
$$
Indeed at all good ideals their Hecke characters are the two generator powers in (5) divided by $(N\mathfrak a)^{s/2}$. Equality of the Hecke characters follows also at ramified places since the finite part of the generator ambiguity has order dividing four. The common toric character for these *unraised holomorphic forms* is
$$
                   \xi_s=\rho^{\,1+s}\theta^{-1}.               \tag{7}
$$
It has rational restriction $\eta=\chi_{-4}$, inverse to the central character of each packet: $\rho|_{\mathbf A_\mathbf Q^\times}=\eta$ and $s$ is even. Its archimedean character is $e^{i(1+s)\varphi}$ on $e^{i\varphi}\in I_\infty^\times$, inverse to the positive holomorphic right type of weight $1+s$ in the original R23 embedding. On every finite unit torus it agrees with $\xi_0$, since $8\mid s$ kills the original tame inertia and the good torus units are unramified. In particular the preceding $P$ is exactly the required finite unit character there. No assertion about the varying *uniformizer* values of $\xi_s$ at exceptional tame primes is necessary for this unit-orbit argument.

Conjugation on the unitary characters satisfies $\rho^c=\rho^{-1}$ and $\theta^c=\theta^{-1}$. Thus, writing $L_a(s')=L(\bar\psi_a^{2s'+1},s'+1)$ in R23's convention, primitive base change gives
$$
 \begin{aligned}
 L(1/2,(\pi_{+,s})_I\otimes\xi_s)
    &=L(1/2,\rho^{1+2s}) L(1/2,\rho\theta^{-2})
      =L_b(s)L(E_d,1)=0,\\
 L(1/2,(\pi_{-,s})_I\otimes\xi_s)
    &=L(1/2,\rho) L(1/2,\rho^{1+2s}\theta^{-2})
      =L(E_b,1)L_d(s).
 \end{aligned}                                                   \tag{8}
$$
Both central equalities are for the unitarized characters: $\theta^{-2}=\chi_\ell\circ N$, and the Gaussian finite characters of the twists are the original ones in the odd powers. The fixed factor in the first line vanishes for each of the two actual positive-rank twists by the R23 input. The fixed reference in the second line is nonzero.

To pass from the first vanishing in (8) to a value of the **given family**, first remove the $p$-depletion in (5) at a classical weight. The vector obtained by applying (4) to the undepleted form lies in the stated cuspidal representation, is spherical at $p$, and by construction has inverse character $\xi_s^{-1}$ on every finite integral torus; scalar coefficients depending on the finitely many translates in (4) do not affect this after the projector. At infinity the product with (7) is invariant. The R23 class-number-one argument now applies verbatim to those data: the integrand is invariant under $\widehat{\mathcal O}_I^\times I_\infty^\times$ on the right and under $I^\times$ on the left, so its complete toric period is a nonzero fixed quotient volume times the value at the specified square CM point. A vanishing central Rankin value annihilates the entire toric period functional on the packet by the Waldspurger period formula, in the same bilinear form cited and applied in R23 §3 (one may pair a vector with its conjugate in the dual to read the absolute square). Thus the indicated evaluation is zero. This reasoning uses zero of the primitive central value, so it needs no supposition that a varying local test factor is a unit.

The same unrefined CM value is zero at each of its Gaussian torus translates: the integrand above is constant on the full class-number-one torus quotient. The classical $p$-depletion is $1-a_p V_p+\eta(p)p^{s}V_p^2$, since the primitive weight is $1+s$. On the ordinary Igusa component $V_p$ is quotient by the canonical connected group with its induced level and differential. Its first and second quotients of the canonical CM lift are again Gaussian CM torus translates, with the transported tame labels. One can choose the complementary étale lift at this canonical point along the other CM eigenline, in which the $p$-matrices are diagonal elements of the split torus. Thus the three zero evaluations for this undepleted true vector imply the zero for the depleted family. The finite tame translates commute with the canonical $p$-quotient (and with $V_p$) by their prime-to-$p$ isogeny squares, so the order used here agrees with (4),(5).

On the full Gaussian ray the Euler multiplier can alternatively be seen explicitly. Use $\pi,\bar\pi$ from R50. After identifying the canonical connected quotient by $[\pi]$, its induced Igusa basis is $(\pi/p)$ times the source basis, because the quotient of $\mu_{p^\infty}$ by $\mu_p$ is identified by $[p]$. Its canonical differential is therefore $\bar\pi$ times the source differential. For a weight $1+s$ form the $V_p$ evaluation is multiplied by $\bar\pi^{-(1+s)}$. The two roots of the primitive Hecke polynomial on that ray are $\pi^s,\bar\pi^s$ in either orientation (with the two labels interchanged). Thus the exact multiplier is
$$
              (1-1/\bar\pi)
                 \left(1-(\pi/\bar\pi)^s/\bar\pi\right).
$$
This finite-weight computation also displays why one cannot simply interpolate the nonunit $\pi^s$ to $s=0$. On other split rays the preceding torus-translate argument preserves the individual Euler translates and uses only their zero in the vanishing branch. No ratio of complex periods of the two families has been used: these are evaluations of integral modular functions in the common Igusa frame, and the Waldspurger formula is used solely to prove a zero.

We have shown $\mathcal G_+(T)(x)=0$ at every indicated classical weight. The weights approach zero through nonzero values, so analyticity gives zero identically. Equations (2) and (6) prove the announced exact original identity
$$
                   \boxed{\quad K_\theta'(0)=c_0\,\mathcal G_-'(0)(x).\quad}
$$
The branch on the right is defined by (4),(5), including the finite conductor, all translated tame local vectors, normalized every-weight depletion and the determinant correction. Its value at zero at $x$ also vanishes by R49. A different valid fixed tame realization in (4) can alter the off-center family but gives the same displayed derivative at this point, by (2),(6) and the vanishing of its other branch. Equation (8) does not identify the active derivative with a fixed algebraic logarithm or a Mordell–Weil height, and no order assertion about it beyond R49 is required.

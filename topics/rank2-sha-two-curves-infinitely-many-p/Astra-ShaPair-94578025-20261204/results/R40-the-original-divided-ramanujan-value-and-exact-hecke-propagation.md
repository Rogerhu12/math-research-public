# R40 — The original divided Ramanujan value and its exact Hecke propagation

**已证明（中间结果）。** The original marked usual-primary nonvanishing and the main objective remain unproved.

Work on the same fixed, sufficiently fine tame modular cover and its marked component as [R20](R20-both-original-digits-in-one-explicit-genus-three-cartier-matrix.md). We can pass to full tame level. At every occurrence of a change of level retain the two actual toric vectors, translated to the common chart. Let $f_d$ denote the weight-two section corresponding by Kodaira–Spencer to $\omega_d=P_d^*(dx/(2y))$ with its original based conductor-800 map. Both sections have the conductor-800 eigenvalues at primes outside the fixed tame set. Let $p>5$ be a sufficiently large inert good prime. Write $M=p+1$, $j_{d,m}=[X^m]J_d$, $D_{p,d}$ for the first row of R20. A nonzero $D_{p,d}$ is sufficient at that $p$.

On the fixed space of frames $(\omega,\eta)$ with $\langle\omega,\eta\rangle=1$ use the geometric Ramanujan vector $R$ defined by $\nabla_R\omega=\eta,\ \nabla_R\eta=0$. Take the pairing and Kodaira–Spencer sign for which ${\rm KS}(\omega^2)=\langle\omega,\nabla\omega\rangle$ and the normalized Tate curve satisfies $R=q\,d/dq$ along its standard solution. These normalizations agree, as is also seen from the Tate period $dq/q$. The vector and the integral Tate solution are constructed in Tiago J. Fonseca, *Higher Ramanujan equations and periods of abelian varieties*, [arXiv:1807.11044v2](https://arxiv.org/pdf/1807.11044), Propositions 0.4/5.17 and Theorems 0.5/6.4. The genus-one integral vector field and Tate solution are also displayed in (0.1) and Section 8. Published as *Memoirs of the American Mathematical Society* **281** (2023), no. 1391, [DOI 10.1090/memo/1391](https://doi.org/10.1090/memo/1391), also listed on the [author's publications page](https://tjfonseca.github.io/publications/). The indicated theorem numbers refer to the full author version checked here. Only primes of good tame level and of the fixed geometric normalization occur here.

## The two actual finite vectors and their levels

For $d=137,219$ the triples $(b_d,r_d,d)$ are respectively $(1,137,137)$ and $(3,73,219)$. Both numerator tensors lie in the **same** rational modular-parametrization representation of $A$, whose unitary automorphic representation is $\pi_A={\rm AI}_{\mathbf Q(i)}^{\mathbf Q}(\rho\theta_5)$ and whose elliptic conductor is $800$. Their actual finite toric characters are $\chi_d\theta_5^{-1}$ at angular weight zero. Following [R67's common-target construction, “Fixed tame test lines” and “The genuinely contracted elliptic map”](../../Astra-TwoSha-421b40c0-20261203/results/R67-supplement-both-original-secondary-periods-on-the-curve-of-conductor-800.md), use the whole inverse torus-character line at $2$ and at $3$ for $d=219$, the chosen full local zeta vector at $5$, and at $r_d$ the actual quadratic Gauss vector $\sum_{a\bmod r_d}(\frac{a}{r_d})\pi(n(a/r_d))v^\circ$ in the specified diagonal torus chart. At all remaining finite places the vector is spherical. The tensor $v_{d,1}+iv_{d,2}$ is contracted as the honest elliptic map $F_d=v_{d,1}+[i]v_{d,2}$. Pulling back the target differential by this contraction gives the original holomorphic vector because $[i]^*(dx/(2y))=i\,dx/(2y)$. Rank and reference assertions on the different curves $E_d,A'_d$ are not used to identify its finite representation.

More explicitly, use the fixed transported level embeddings of R6. Set $S=\{2,3,5,73,137\}$ and, for each $v\in S$, choose the least positive $m_v$ such that $K_v(v^{m_v})=\ker({\rm GL}_2(\mathbf Z_v)\to{\rm GL}_2(\mathbf Z/v^{m_v}))$ fixes both transported local test vectors and the desired fixed tame markings. Enlarge at a fixed place if needed for fineness. Smoothness and the fixed finite level of the markings guarantee that these integers exist. On the remaining places take $K_v={\rm GL}_2(\mathbf Z_v)$, or shrink at any additional fixed marking places. Thus one precise choice is the full-level adelic modular curve for $K(N)$, with $N=\prod_{v}v^{m_v}$, through the common specified marks. On a connected complex component this is a conjugate of $\Gamma(N)$, and all determinant components needed by a Hecke correspondence are retained. R67 does not specify a numeric minimal $N$. The newform conductor $800$ alone is not the test-vector level. At $r_d$ even the Gauss vector already requires a smaller subgroup than the full spherical compact. This choice of $N$ depends only on the original fixed data, never on the research prime or auxiliary under consideration.

For every rational $v\nmid N\cdot800$, the full unramified Hecke correspondence on either actual vector acts by $a_v(A)=v+1-\#A(\mathbf F_v)$. Indeed a spherical local factor is a common one-dimensional eigenline, and all the specified other local operators, external contraction and pullback of the invariant differential commute with that unramified Hecke operator. For inert $p$, $a_p(A)=0$ identically, either by CM induction or by pairing the $x,-x$ in the point count. This is vanishing of $T_p f_d$ as the whole adelic form. At a marked component the correspondence uses its actual opposite source and all outgoing branches. After [R6's chart transport, final paragraph](R6-single-original-secondary-reading-with-minimum-valuation.md), the second family's coordinates are pulled back by $(x,y,t)\mapsto(3x,3^{3/2}y,3^3t)$, hence $X_3=3^3X_1$; equations below use the transported $X=X_1$ and actual $dJ_d=F_d^*(dx/(2y))$ for both rows.

## The original marked scalar without a moving input polynomial

On the actual period leaf write the algebraic Hodge differential as $B e_1+T e_2$ using the horizontal frame of the original Picard–Fuchs equation, $X=T/B$, with $B(0)=T'(0)=1,\ B'(0)=T(0)=0$. In particular $e_1,e_2$ at zero are algebraic, determined by the Hodge differential and its first Gauss–Manin derivative. The fixed constant $\kappa=\langle e_1,e_2\rangle$ is nonzero by the Wronskian. The genuine marked frame is the value at zero of
$$
         \omega=e_1+X e_2,\qquad \eta=e_2/\kappa .
$$
The eigenspaces here are those determined by the even and odd original periods at the elliptic CM point. Put $u=\kappa X$. Then $\nabla_{\partial_u}\omega=\eta,\ \nabla_{\partial_u}\eta=0$, and ${\rm KS}(\omega^2)=du$. Consequently $dJ_d=f_d\,du$ on this leaf. In particular at the indicated algebraic enhanced point $x_0$
$$
        (p+1)!\,j_{d,p+1}=\kappa^{p+1}(R^p f_d)(x_0).                    \tag{1}
$$
Replacing a common fixed algebraic scale of a numerator has the same effect on both sides.

Put $A=E_{p-1}$, normalized with constant coefficient one. It is $p$-integral, reduces to the Hasse invariant, and is a classical section on the fixed level-one curve. There is a globally $p$-integral function on the enhanced tame moduli space
$$
           G_{p,d}=\big(R^{p-1}f_d-A^2 f_d\big)/p.                        \tag{2}
$$
Indeed for a weight $k$ form the exact change under $\eta\mapsto\eta+b\omega$ at fixed $\omega$ is
$$
  (R^n f)_{\eta+b\omega}=
  \sum_{j=0}^n {n\choose j}(-b)^{n-j}
       (k+j)_{n-j}(R^j f)_\eta,\qquad
  (h)_m=h(h+1)\cdots(h+m-1).                                             \tag{3}
$$
For proof, the new $u$-leaf has Hodge vector
$(1+bu)(\omega+u\eta/(1+bu))$. Evaluating $f$ multiplies its old leaf value at $u/(1+bu)$ by $(1+bu)^{-k}$. Extract the coefficient of $u^n$ and multiply by $n!$. At $k=2,n=p-1$, for $j<p-1$ the rising factorial has final factor $p$. Thus $R^{p-1}f_d\bmod p$ descends along splitting translations to an ordinary weight-$2p$ section.

At a Tate cusp of width $h$ prime to $p$, $q=Q^h$, so $R=h^{-1}Q\,d/dQ$. All tame translates of $f_d$ still have $T_p f_d=0$. The full-level Fourier recursion gives vanishing mod $p$ of the coefficients at indices divisible by $p$: the conjugate tame diamond/marking in the second term is multiplied by $p$. Equivalently the usual coefficient formula is $a_{pn}(f)+p\,a_{n/p}(\langle p\rangle f)=0$ in width-normalized markings; a change of components or of width permutes the tame marks by units and preserves this vanishing. This also follows by expressing the fixed tame translates using matrices prime to $p$ and the CM eigenform's $p$-depleted Fourier expansion modulo $p$. Hence the Tate expansion of $R^{p-1}f_d$ reduces to that of $f_d$, since $(n/h)^{p-1}=1\bmod p$ for $p\nmid n$. On the other hand $A^2 f_d$ has the same Tate expansion and the same weight $2p$. The modular $q$-expansion principle on each component proves equality of the reduced sections. This application of that principle is after the splitting descent in (3). Dividing the difference on the smooth integral framed model gives (2).

Since $p-1\equiv2\bmod4$, the level-one evaluation $A(x_0)=0$ holds exactly in characteristic zero by the automorphism $i$ of the underlying CM elliptic curve. In particular $R(A^2 f_d)(x_0)=0$. By (1), rank-two divisibility of $j_{d,p+1}$, Wilson's congruence, and the last subsection of the [Hasse reconstruction](R20-supplement-hasse-reconstruction-and-fixed-cusp-transfer.md), one obtains the integral evaluation and its exact reduction
$$
 \begin{split}
    (RG_{p,d})(x_0)&\in pW,\\
    D_{p,d}
      &=-\,\bar\lambda\,\bar\kappa^{p+1}\,
               \overline{(RG_{p,d})(x_0)/p}.
 \end{split}                                                               \tag{4}
$$
Here $\lambda$ is R20's actual signed normalized central relative Frobenius unit. In particular it is the **derivative** of (2), divided once more at the specified point, that represents the first row.

## The Hecke identity and the effect of the enhanced fibre

For a fixed good prime $\ell\ne p$, write $T_\ell$ as the $\ell^{-1}$-normalized trace over cyclic isogenies $\phi:E\to E'$. Transport a symplectic frame by $\phi^*\omega'=\omega,\ \phi^*\eta'=\ell\eta$, with the actual tame structures transported accordingly. Then $T_\ell R=\ell R T_\ell$: differentiation of the two transported vectors along source $R$ is differentiation along target $R/\ell$. Write $a_\ell$ for the original eigenvalue and put $\epsilon_\ell=(A'-A)/p$ on this correspondence. This is integral since the Hasse invariant commutes with prime-to-$p$ isogenies in the transported invariant differential. In the following identity $T_\ell(\epsilon_\ell^j f_d)$ denotes the same normalized trace of $\epsilon_\ell^j f_d'$ on the correspondence. Direct expansion gives the equality
$$
 (T_\ell-\ell^{p-1}a_\ell)G_{p,d}
   = \frac{\ell^{p-1}-1}{p}\,a_\ell A^2 f_d
        -2A\,T_\ell(\epsilon_\ell f_d)
        -p\,T_\ell(\epsilon_\ell^2 f_d).                                   \tag{5}
$$
Thus on the *entire supersingular enhanced locus* the reduction of (2) has the original good Hecke eigenvalues. The claim includes both original vectors. For the derivative the surviving term on that locus is explicit:
$$
 (T_\ell-\ell^p a_\ell)RG_{p,d}
  \equiv -2\ell (RA)\,T_\ell(\epsilon_\ell f_d)\pmod{(p,A)}.              \tag{6}
$$
Differentiation of (5), followed by restriction, proves (6). The factor $RA$ does not generally vanish on the supersingular divisor. A single eigenfunction assertion for $G_{p,d}$ does not extend formally to $RG_{p,d}$.

After dividing by $p$, (3) gives an explicit fibre polynomial
$$
 (G_{p,d})_{\eta+b\omega}-(G_{p,d})_{\eta}
   \equiv-\sum_{m=1}^{p-1}(m-1)!(-b)^m
                (R^{p-1-m}f_d)_\eta\pmod p .                             \tag{7}
$$
Indeed ${p-1\choose m}\equiv(-1)^m$ and
$p^{-1}p!/(p-m)!\equiv(-1)^{m-1}(m-1)!$. At the actual original mark $f_d$ has order three in the $u$-leaf. Hence (7) has degree exactly $p-4$ with nonzero top coefficient at all sufficiently large inert primes. The enhanced fibre is genuinely needed even there.

The shift of the digit itself can be checked with no modular-operator sign assumptions. Write $c_j=[u^j]J_d=\kappa^{-j}j_{d,j}$. In the shifted complement the primitive is $J_d(u/(1+bu))$ in this normalized variable. For $p>5$, $c_j$ is integral at good $p$ for $j\le p$ with $4\mid j$: this follows from the original integral differential, the Picard–Fuchs recurrence with unit denominators in degrees $<p$, and $j\ne p$. The other coefficients here vanish by fourth symmetry. Therefore
$$
 \frac{[u^{p+1}]J_d(u/(1+bu))-c_{p+1}}p
      \equiv\sum_{\substack{4\mid j\\4\le j\le p}}
        \frac{c_j}{j-1}b^{p+1-j}\pmod p .                                \tag{8}
$$
In fact the coefficient before division is the sum of
${p\choose j-1}c_j(-b)^{p+1-j}$. The highest term in (8) is the fixed nonzero $c_4 b^{p-3}/3$. Formula (8) concerns shifted Taylor inputs. The value in (4) is at $b=0$, the original CM splitting, and Hecke-equivariance in (5) holds for the full polynomial. Neither formula proves propagation of a zero at that one splitting or a nonzero first row at infinitely many primes.


The [fixed-torsion supplement](R40-supplement-fixed-torsion-sums-in-the-original-hecke-error.md) expresses the actual error (6) using fixed algebraic torsion values. The [rotation supplement](R40-supplement-simultaneous-nonzero-original-propagation-errors.md) proves that both errors are nonzero at a common positive-density set of inert primes, with one fixed auxiliary for each form. These conclusions concern the Hecke trace on neighbouring marked points; they do not establish nonvanishing of the original value in (4).

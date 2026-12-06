# R1207 — The original ordinary scalar through two fully depleted weight-one theta factors

Use [R1205](R1205-the-full-original-mellin-derivative-on-the-fixed-e289-line.md) for the full original scalar and uniform coefficient limit, and [R1201](R1201-the-actual-e289-jacquet-langlands-tree-and-antisymmetric-slopes.md) for its actual old $\eta$ representation. All statements below are intermediate identities; the infinitude of nonzero original scalars remains to be proved.

Keep $Q_p$, $\alpha,\beta,D$, and the fixed residue selector $f$ of the full weight-two derivative identity, so $D=G_H(0)G'_S(0)$. Write $R h(w)=h(w\bar\pi)$ on functions modulo $M$. Fix a common multiple $b$ of the orders of the units in $(\mathcal O_K/M)^\times$ once for all study primes. Define the formal coefficient series
$$
 \begin{split}
 C(h)&=\sum_{\pi\nmid uv}h(u+Jv)(\ell(u)-\ell(v))q^{Nu+Nv},\\
 B(h)&=\sum_{p\nmid NuNv}h(u+Jv)(\ell(u)-\ell(v))q^{Nu+Nv}.
 \end{split}
$$
Thus the second sum retains only units at both conjugate primes in both coordinates. All terms have nonzero arguments. The operator $U$ acts on series, and $R$ on the input $h$; they commute. In this notation $k_h=U C(h)$ and $Q_p=(U-\beta)U(U+R)C(f)$.

On a shell $Nu+Nv=pn$ with $\pi\nmid uv$, either both conjugate coordinates are units at $\pi$, or both are nonunits. In the latter case $w=(u'+Jv')\bar\pi$ and $Nu'+Nv'=n$. The log ratio is unchanged, and both first coordinates are still units. This proves the exact identity of all coefficients
$$
                         (U-R)C(h)=U B(h).
$$
Put $S_b(U,R)=\sum_{i=0}^{b-1}U^{b-1-i}R^i$. Consequently
$$
     (U^b-1)Q_p=(U-\beta)U^2(U+R)S_b(U,R)B(f).                   \tag{1}
$$
The old right translates of $f$ range over a fixed finite set. By the full original-derivative limit, the normalized $U$-iterates of the fixed tame depletion of the right side of (1) converge uniformly to
$$
           12\alpha^3(\alpha^b-1)D\,\mathcal D_M f_{289,\alpha}.
                                                                    \tag{2}
$$
The factor $\alpha^b-1$ is nonzero since the complex absolute value of $\alpha$ is $\sqrt p$. No restriction on the Frobenius class modulo $M$ is needed.

Here the unfiltered test $B(h)$ is itself an explicit equal-weight derivative made from two fully $p$-depleted binary theta functions. Decompose $h(u+Jv)$ into a finite sum of products $\phi(u)\xi(v)$ of residue selectors, such as the single residue class indicators at the fixed tame modulus. For $s\in\mathbf Z_p$ put
$$
 \Xi_{\phi,\xi}(s)=
 \left(\sum_{p\nmid Nu}\phi(u)\langle u\rangle^{-s}q^{Nu}\right)
 \left(\sum_{p\nmid Nv}\xi(v)\langle v\rangle^{s}q^{Nv}\right).
                                                                    \tag{3}
$$
The series is analytic in $s$ in the uniform Fourier-coefficient norm; this follows from the uniformly convergent exponential in $s\log_p\langle u\rangle$ on all units. Exactly
$$
             B(h)=-\frac1{\log_p(1+p)}
                        \sum_{\phi,\xi} \Xi'_{\phi,\xi}(0).         \tag{4}
$$
At a positive integer $s$ divisible by $p-1$, the first factor in (3) is $(q\,d/dq)^{-s}$ applied to the $p$-depleted weight-$s+1$ binary theta series with test $\phi(u)\bar u^s$: on its index $Nu$ this changes $\bar u^s$ to $u^{-s}$. The other factor uses the test $\xi(v)v^s$ at the same weight. Negative powers of $q\,d/dq$ on supported unit Fourier indices are well-defined continuously, for instance by approximating the exponent with positive powers congruent to it modulo $\varphi(p^m)$. The classical binary harmonic theta transformations, the finite residue cosets and the ordinary Euler deletions give tame level bounded independently of $s$. The first coordinate uses the conjugate CM direction and the second uses the direct direction. This is the fixed-total-weight construction $d^{1-k}g_k^{[p]}h_k^{[p]}$, $k=1+s$, with both norm indices units. Its derivative is evaluated at weight one along equal weights. Formula (4) is a coefficient identity and does not require an identification among different dominant branches of a triple product $p$-adic $L$-function.

One can also remove the norm-log part of $B$. Replace its logarithm by $\big(\ell(u/\bar u)-\ell(v/\bar v)\big)/2$. The difference is $\ell(Nu/Nv)/2$. Whenever $Nu+Nv$ is divisible by $p^j$, both norms being units, $Nu/Nv\equiv-1\bmod p^j$, so this difference lies in $p^{j-1}\mathbf Z_p$. Its normalized $U$-iterates tend uniformly to zero; the same holds after the fixed polynomial operators in (1). The result (2) is therefore unchanged.

Darmon and Lauder construct a de Rham family of this fixed-total-weight shape in *Stark points on elliptic curves and Perrin-Riou's philosophy*, §1; their setup specifies eigenforms, inverse nebentypes and choices of test vector. Their Theorem 3.1 concerns the value of the family and its classical central $L$-value. Conjecture 3.2 concerns the derivative paired in de Rham cohomology after applying the two-Frobenius Euler operator. Neither statement gives unconditional nonvanishing of the single ordinary scalar in (2). The present proof uses only the coefficient and lattice identities above. [Authors' paper](https://www.math.mcgill.ca/darmon/pub/Articles/Research/74.DL-PR/DL1.pdf)


## Appendix: the exact two old CM point columns


Let $K=\mathbf Q(\sqrt{-3})$, $\delta=\sqrt{-3}$, $E_1:y^2=x^3+17$, $E_2:y^2=x^3+17^2$ and $E_3:y^2=x^3+17^3$. Put $t=17^{1/6}>0$ and $L=K(t)$. The Galois action on $t$ is by the sextic character $\kappa(\gamma)=\gamma(t)/t$ on $G_K$. Its conjugate is its inverse. Up to interchanging the two names for the CM embeddings, the two characters in the restriction of the old two-dimensional representation $\mathrm{Ind}_K^{\mathbf Q}\eta$ are $\kappa,\kappa^{-1}$; the order and both lines are unaffected by this interchange.

Consider the two independent rational non-torsion points $P_1,P_2$ on $E_1$ and their images
$$
                  P'_i=(t^2 x(P_i),t^3 y(P_i))\in E_2(L).
$$
For $z\in\mu_6$ write $c_z(x,y)=(z^2x,z^3y)$. This is a CM unit whose differential is $z^{-1}$. Then
$$
       \gamma P'_i=c_{\kappa(\gamma)}P'_i\quad(\gamma\in G_K),
       \qquad cP'_i=P'_i
$$
for complex conjugation $c$ in the chosen complex realization. The $K$-multiples of each $P'_i$ form a two-dimensional rational $G_{\mathbf Q}$-space of type $\mathrm{Ind}\,\eta$. Indeed the order-six action is by CM multiplication, and complex conjugation exchanges its two characters. The two copies are independent: a $K$-linear relation between rational $P_1,P_2$ on $E_1$, after clearing denominators, and its complex conjugate would give rational relations between them, by separating $1,\delta$. The real isomorphism to $E_2$ preserves this. The other sextic direction is furnished by the real isomorphism from $E_3$ to $E_2$ with scaling $t^{-1}$ and has zero rational Mordell–Weil rank.

Here one can also check the full multiplicity on this old summand algebraically. On the $K$-vector space $E_2(L)\otimes_{\mathbf Z}\mathbf Q$ take the two isotypic spaces for the $K$-linear action of $\operatorname{Gal}(L/K)$ by the two CM scalars $c_{\kappa(\gamma)}$ and $c_{\kappa(\gamma)}^{-1}$. The curve isomorphisms with scalings $t,t^{-1}$ identify these spaces with $E_1(K)\otimes\mathbf Q$ and $E_3(K)\otimes\mathbf Q$ respectively. This is just invariant descent after the corresponding scalar twist, with the finite group average valid over $\mathbf Q$. For either rational CM curve, $E_i(K)\otimes\mathbf Q=K\,(E_i(\mathbf Q)\otimes\mathbf Q)$: complex conjugation splits the rational points-over-$K$ vector space into its two eigenspaces, and $[\delta]$ interchanges them isomorphically. Consequently the first two copies above account for the full old multiplicity.

Choose the endomorphism $[\delta]$ to act by $\delta$ on the chosen invariant differential. At a split prime fix the same embedding $\iota:K\to\mathbf Q_p$ used for the local formal logarithm. Extend $\log_{E_2,p}$ linearly to $E_2(L)\otimes K$ using this embedding of scalars. In the $i$th copy the two $G_K$-character columns have generators
$$
       v_i^+=\frac12\left(P'_i+[\delta]P'_i\otimes\delta^{-1}\right),
       \qquad
       v_i^-=\frac12\left(P'_i-[\delta]P'_i\otimes\delta^{-1}\right).
$$
They are the orthogonal idempotent columns for the CM action on the geometric point factor. Functoriality of the elliptic logarithm under $[\delta]$ gives exactly
$$
                    \log_{E_2,p}v_i^+=\log_{E_2,p}P'_i,\qquad
                    \log_{E_2,p}v_i^-=0,\quad i=1,2 .
$$
If one instead fixes the conjugate prime and interchanges the two coefficient-field identifications, the other named column is the killed one. In each local realization the same column vanishes simultaneously for both independent point rows. In particular the determinant of the $2$ by $2$ matrix of local elliptic point logarithms for the full $\mathrm{Ind}\,\eta$ summand is zero, even though the two nonzero point-log entries individually are nonzero. This is specific to the real points from one sextic twist and the zero rank from its opposite twist.

In Darmon–Lauder, *Stark points on elliptic curves and Perrin-Riou's philosophy*, the regulator in Definition 2.1 is such a determinant for the specified two-dimensional deformation subspace. The conclusion above applies when that subspace is the old $\mathrm{Ind}\,\eta$ and the other tensor constituent contributes no additional point rows. Their Conjecture 3.2 pairs a derivative class after an explicit operator in crystalline Frobenius; see also the two coefficients on p. 11. A zero point-log column therefore supplies no nonvanishing statement for the one ordinary coefficient from the two source tree. [Authors' paper](https://www.math.mcgill.ca/darmon/pub/Articles/Research/74.DL-PR/DL1.pdf)

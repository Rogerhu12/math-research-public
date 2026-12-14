# R3646 — Eight cubic-twist Selmer groups vanish at the varying inert prime and the same physical Fermat angle has a unit constant

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-eight-cubic-twist-selmer-groups-vanish-at-the-varying-inert-prime-and-the-same-physical-fermat-angle-has-a-unit-constant.md)。以下保留全部证明正文。

# Eight cubic-twist Selmer groups vanish at the varying inert prime and the same physical Fermat angle has a unit constant

Let $F_d:x^3+y^3=d$, $K=\mathbf Q(\omega)$, and let $p$ range over rational primes satisfying
$$
 p\equiv2,5\bmod9,\qquad
      p\text{ is a noncube both in }\mathbf F_{19}^{\times}
                        \text{ and in }\mathbf F_{37}^{\times}.             \tag{1}
$$
This set has natural density $4/27$ in all rational primes, by the prime number theorem in arithmetic progressions and CRT. For every sufficiently large $p$ in this set and every $q\in\{19,37\}$, $a,b\in\{1,2\}$, one has
$$
 \operatorname{Sel}_{p^\infty}(F_{q^a p^b}/\mathbf Q)=0,\qquad
        L(F_{q^a p^b},1)/\Omega_{q^a p^b}\in\mathbf Z_p^\times .        \tag{2}
$$
Here $\Omega_d=\Omega_1d^{-1/3}$ is the real period in the fixed Fermat model. These assertions hold throughout (1), with no exceptional set of density zero left over. In particular if $M_p=K(\sqrt[3]p)$, restriction gives
$$
 \operatorname{Sel}_{p^\infty}(F_q/K)
       \ \xrightarrow{\sim}\ \operatorname{Sel}_{p^\infty}(F_q/M_p).
                                                                         \tag{3}
$$
The same holds over $\mathbf Q\subset\mathbf Q(\sqrt[3]p)$ and for the respective usual primary Tate--Shafarevich groups. These are the original fixed rank-two curves in (3).

There is a simultaneous consequence for the [genuine higher derivatives on the first inert CM orbit](../notes/2026-12-14-every-negative-rubin-weight-on-one-inert-cm-orbit-and-the-first-wrapped-carry-in-its-genuine-high-toric-derivatives.md). Select the unique $i\in\{1,2\}$ for which $k=i(p+1)/3\equiv1\bmod3$. At this **same** cubic angle $k$ the zeroth derivative for both the original row and its companion has the least possible valuation $i/3$, at the marked physical place. At derivative order $k-1$ the companion again has valuation $i/3$, and the extra valuation of the original row is precisely that of its original Rubin function at $\rho^{-k}$. In particular the four fixed Fermat Taylor rows have the actual congruence
$$
     v_p\bigl(D_{\alpha}((k-1)/3)\bigr)=0
       \qquad(\alpha=\nu_{19},\bar\nu_{19},\nu_{37},\bar\nu_{37}).      \tag{4}
$$
The primitive zero-order units in (2) do not require the usual primary group of $F_q$ itself to be finite. The [earlier order-three tame twists](../notes/2026-12-10-the-two-cubic-tame-characters-and-their-prime-twist-cassels-tate-pairings.md) gave a three-descent and nonvanishing on the split angular torus of $y^2=x^3+225$. Here the study primes are inert, the moving cubic twists lose their **entire study-prime** Selmer groups, and their zeroth and higher derivatives sit on one and the same marked first-orbit angle.

## Simultaneous analytic rank zero in the exact cubic families

Put $d=q^a p^b$ and $n=4d$. The curve $C_n:y^2=x^3+n^2$ has the point $(0,n)$ of order three and is $\mathbf Q$-isogenous to $F_d$. Indeed it is isomorphic by $x=4X,y=8Y$ to $Y^2=X^3+d^2/4$, and the standard three-isogeny from a rational point of order three gives the Fermat model after a rational scaling. The cubefree part of $2n=8q^a p^b$ is $q^a p^b$.

Apply [Chan, §§2.2–2.3, equation (2.2) and the kernel of the transpose](https://arxiv.org/pdf/2211.06062). Choose a primary $\varpi$ over $q$ and define $\omega^u=(p/\varpi)_3$. Thus $u\ne0$ in $\mathbf F_3$. Write $v=(p^2-1)/3\bmod3$; it is nonzero when $p\equiv2,5\bmod9$. In Chan's transpose, the rows are $q,p$ and the columns are $\omega,\varpi$. The matrix is
$$
                    R^{\mathrm t}=
                       \begin{pmatrix}0&2bu\\ bv&bu\end{pmatrix}
                             \quad\text{over }\mathbf F_3.               \tag{5}
$$
For the first entry the two primes over $q$ both have $q\equiv1\bmod9$, so the cubic symbol of $\omega$ is one. At the inert prime it is $\omega^{bv}$ by the residue field of size $p^2$. The diagonal $q$ entry in the $\varpi$ column is the symbol of $2n/q^a=8p^b$ squared; the other entry is the symbol of $p^b$ over $\varpi$. The factor $8$ is a rational cube. This gives (5) for both exponents $a$, with nonzero determinant $-2b^2uv$. The distinct use of $p\equiv8\bmod9$, $q\equiv4\bmod9$ in [Burungale--Tian, Lemma 3.1 and Proposition 3.2](https://arxiv.org/pdf/2609.14893) gives a different first column.

Thus $\operatorname{Sel}_{\phi}(C_n)=0$. As $2n\not\equiv\pm1\bmod9$ and is prime to $3$, Chan's (2.2) identifies the zero kernel of $R$ with the dual-isogeny Selmer group modulo the rational subgroup $C_n(\mathbf Q)[3]$. That subgroup has order three: at $5$ the curve has good reduction for $p>5$ and $x\mapsto x^3$ permutes $\mathbf F_5$, giving $\#C_n(\mathbf F_5)=6$. The same reduction shows that $(0,n)$ is not three-divisible over $\mathbf Q$. The standard full three-Selmer exact sequence now gives $\dim\operatorname{Sel}_3(C_n)=1$, entirely accounted for by the rational torsion. In particular its three-power Selmer corank is zero, which passes across the three-isogeny.

The [Burungale--Tian rank-zero converse, Theorem 1.1](https://annals.math.princeton.edu/2026/203-1/p01) applies to a rational CM elliptic curve at every prime, including the bad ramified prime $3$ here. Hence $L(F_d,1)\ne0$ for all eight choices. This application needs only the corank at $3$. No good-reduction $3$-converse or estimate on an average over twists enters it.

## A square-order bound at the bad study prime

For $d$ prime to six, [Rosu, Theorem 3, p. 1329](https://pure.mpg.de/rest/items/item_3252557_3/component/file_3263027/content) gives
$$
                Z_d=3L(F_d,1)/\Omega_d\in\mathbf Z,\qquad
                         \Omega_d=\Omega_1 d^{-1/3}.
$$
In the paper's notation $Z_d=3c_{3d}S_d$. This uses the complete primitive $L$-value and includes the old places; no division by a variable Tamagawa number is implicit. The square formula in Rosu's Theorems 1–2 requires a product of split primes and is not used here.

The conductor is $\ll_q p^2$, since $F_d$ has potentially good additive reduction at $p>3$, with discriminant exponent $4$ or $8$ there and tame conductor exponent two. Away from $p$ its conductor is bounded: the good places outside $3q$ stay good and there are finitely many local cube classes at $3q$. The usual central convexity estimate gives $|L(F_d,1)|\ll_{q,\varepsilon}p^{1/2+\varepsilon}$. It also follows directly from the symmetric approximate functional equation for the CM theta series: the ideal series terms at the center have absolute value $1/\sqrt{N\mathfrak a}$, the length is $\ll_q p$ up to an exponential tail, and the number of ideals up to $T$ is $O(T)$. Thus
$$
                   0<|Z_d|\ll_{q,\varepsilon}
                            p^{\,1/2+b/3+\varepsilon}.                  \tag{6}
$$
For $b=1$ this is already less than $p$ for all large $p$. For $b=2$ it is less than $p^2$. To use this second bound we need the parity of the valuation at the actual bad prime. By [Burungale--Flach, Corollary 2, pp. 4–5](https://arxiv.org/pdf/2206.09874), the full rank-zero BSD formula holds for every rational CM elliptic curve with the indicated nonzero central value and maximal CM order. In this application the torsion field over $K$ is abelian because all endomorphisms are defined there and the Tate modules have CM rank one. Their proof descends the full formula to $\mathbf Q$, including the primes of additive reduction.

For clarity, in the Weierstrass curve $y^2=x^3-432d^2$ the differential used to define $\Omega_d$ is a fixed scalar multiple of the one at $d=1$ transported through cubic twisting. It is minimal at $p>3$ since the discriminant exponent is $4b<12$; the scalar of the fixed model at $1$ costs no large $p$. Minimalization elsewhere changes this period by a factor supported on $2,3,q$ (only places of fixed residue characteristic, prime to $p$). One may also use the diagonal cubic's standard real period as in Rosu. All finite Tamagawa numbers are prime to large $p$: the multiplicative case does not occur because $j=0$, and the component orders in additive potentially good reduction are at most four. The rational torsion orders are uniformly bounded, or can here be checked on the isogenous model at $5$. The finite Tate--Shafarevich group of $F_d$ has square order by the alternating Cassels--Tate pairing. Consequently
$$
       v_p Z_d=v_p\#\Sha(F_d/\mathbf Q)\in2\mathbf Z_{\ge0}.
$$
Combining with (6) proves (2), including the vanishing of the whole usual $p$-primary group and hence of the whole $p^\infty$-Selmer group, because the Mordell--Weil rank is zero. In particular the two exponents of the moving prime can be used simultaneously without excluding exceptional primes in (1).

## Which part descends to the fixed Fermat cubic

Let $G=\operatorname{Gal}(M_p/K)$, of order three. For any $F_d$ above, $\operatorname{Sel}_{p^\infty}(F_d/K)=0$: its two quadratic eigenspaces are the rational Selmer groups of $F_d$ and its $(-3)$-twist, which is three-isogenous to it. The same statement holds for finite $p^m$-Selmer groups. There is no large rational $p$-torsion on these isogenous rational curves, hence none over $K$ by the two quadratic eigenspaces.

Over $K$ use the CM scalar action by $\mathcal O_{K,p}$; its units contain $\mu_3$. The three integral character idempotents for $G$ sum to one because $p\ne3$. The trivial eigenspace on the right of (3) comes from the whole Selmer group on the left: restriction and corestriction give descent both globally and with each local Kummer condition. More explicitly, from the Kummer sequence the invariants of the local image are the local Kummer image over the base, since the group has order prime to $p$. Twisting the $G$-action by its two nontrivial characters identifies the other two eigenspaces with the Selmer groups over $K$ of $F_{qp}$ and $F_{qp^2}$. They vanish by (2). The same argument works with $q^2$ in place of $q$ and at every finite $p^m$-level. It applies also to Mordell--Weil Kummer images and their usual Sha quotients. Finally $M_p/\mathbf Q(\sqrt[3]p)$ is quadratic, with involution acting on the previously descended trivial eigenspace by complex conjugation. Taking its invariants gives the assertion over the non-Galois real cubic field. In particular (3) removes all additional components but allows the original usual primary group to survive intact.

## The physical low angle and the two high angles

Write $D$ for the conductor-$27$ Hecke character, $\kappa_h(\mathfrak a)=(h/\mathfrak a)_3$, and $\epsilon(\lambda)\lambda$ for the primary generator of $(\lambda)$. In this convention $F_d$ has character $D\bar\kappa_d$, as in [Rosu, §§2.1–2.2](https://arxiv.org/pdf/1711.03200). For **each** $i=1,2$ put $k=i(p+1)/3$. On arbitrary generators away from $3p$, cubic reciprocity gives
$$
               \epsilon(\lambda)^{2k}\theta_p(\lambda)^k
                     =\kappa_p((\lambda))^{-i}.                        \tag{7}
$$
On a primary generator this follows from $\theta_p(\lambda)^k$ reducing to $\lambda^{-i(p^2-1)/3}$ and reciprocity with the primary associate of $p$; changing its sign has no effect on a cubic symbol. For any other generator the old $\epsilon$-power precisely cancels the factor $u^{2k}$ of a sixth root of unity. Thus for **all** inert $p$, including the two classes in (1), the physical higher character of (1) in the reverse-orbit comparison is
$$
                      \bar D^{\,2k-1}\alpha\,\bar\kappa_p^{\,i}.        \tag{8}
$$
At $3$, the extra finite character on local units is the $\epsilon^{2k}$ in (7) in the ideal-generator convention. The total old restriction is therefore $\bar\epsilon^{\,2k-1}\epsilon^{2k}=\epsilon$. The cubic character is trivial on a local uniformizer $\sqrt{-3}$: conjugation sends this uniformizer to its negative, the character is anticyclotomic and is trivial at $-1$. This explains the necessary ramified correction when $p\not\equiv8\bmod9$.

For the unique $i$ with $k\equiv1\bmod3$, one has $\epsilon^{2k}=\epsilon^2$. The original zeroth-derivative lattice summation with angle $\theta_p^k$ therefore gives the weight-two character $\bar D\alpha\,\bar\kappa_p^i$. Conjugating its ideals leaves the same primitive $L$-function and gives $D\bar\alpha\,\kappa_p^i$. For $\alpha=\nu_q,\bar\nu_q$ this is a Fermat twist $F_{q^a p^{3-i}}$ for one of the two exponents $a$. The unit statement holds for both by (2). At the passive old prime $(\lambda)$ the Euler factor is a unit for all large $p$ except possibly if its reduction is one. Here its reciprocal root is a root of unity of order dividing six times $1/\lambda$ or $1/\bar\lambda$, since the cubic character has only three values. Its complex absolute value is strictly less than one. Thus the exceptional primes divide a fixed finite list of nonzero algebraic numbers. There is no Euler factor at the moving ramified prime or at the original conductor.

In the [first-orbit integral differential](../notes/2026-12-14-the-integral-galois-norm-of-the-first-cm-orbit-bounds-the-marked-inverse-rubin-valuation-by-one-quarter-of-the-totient.md) the physical angular sum equals $pL_{Np}(\bar D\alpha\bar\kappa_p^i,1)/\Omega_0$ up to old and local normalization units. That comparison between the individual lattice entries and $g_\alpha(y_t)$ is independent of which angle one takes. Since $\Omega_{q^a p^{3-i}}/\Omega_0$ is a fixed algebraic scalar times $(q^a p^{3-i})^{-1/3}$, (2) shows
$$
          v_p(P_k g_\alpha(y_*))=1-(3-i)/3=i/3=k/(p+1).
$$
The [original low-coefficient identity](../notes/2026-12-14-only-doubly-logarithmically-many-exactly-zero-marked-first-orbit-fermat-values-on-each-logarithmic-scale.md) now proves (4). The chosen $i$ is $1$ when $p\equiv2\bmod9$ and $2$ when $p\equiv5\bmod9$. For the other $i$ the zeroth-derivative angular sum vanishes by the sixth-root symmetry; its genuine derivative of order $k-1$ still has the reference valuation of the reverse-orbit theorem.

For comparison, at $k=2(p+1)/3$ the residual Galois character of the CM theta series of $D^k$, after the half Tate shift, is an actual cubic Artin character:
$$
          D((\lambda))^k (N\lambda)^{-k/2}
          \equiv (\epsilon(\lambda)^2\theta_p(\lambda))^{(p+1)/3}
          =\bar\kappa_p((\lambda))\pmod p .
$$
The congruence holds on all ideals prime to $3p$ and gives the semisimplified isomorphism by induction and Chebotarev. The induction to $\mathbf Q$ is the two-dimensional representation of $\operatorname{Gal}(K(\sqrt[3]p)/\mathbf Q)=S_3$. In contrast the compensated high character (8) reduces, after its own Tate shift, to $D\alpha$. Thus a residual comparison of the base theta representation alone does not identify the high marked central ratio with its low unit. The unresolved valuation is that of the fixed original Rubin function at the marked high derivative.

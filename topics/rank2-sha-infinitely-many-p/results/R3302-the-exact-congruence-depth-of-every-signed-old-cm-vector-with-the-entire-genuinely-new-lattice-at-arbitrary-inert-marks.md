# R3302 — The exact congruence depth of every signed old CM vector with the entire genuinely new lattice at arbitrary inert marks

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-the-exact-congruence-depth-of-every-signed-old-cm-vector-with-the-entire-genuinely-new-lattice-at-arbitrary-inert-marks.md)。以下保留全部证明正文。

# The exact congruence depth of every signed old CM vector with the entire genuinely new lattice at arbitrary inert marks

Let $f=f_E$ for $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, $N=24300$ and $\kappa=\chi_K$. Let $p>5$ be a large split prime such that $a_p(f)\not\equiv\pm1\bmod p$. All but $O(\sqrt X)$ of the split primes up to $X$ satisfy this last condition. Let $Q$ be any finite nonempty set of distinct good $K$-inert primes, $p\notin Q$, and $D=\prod_{q\in Q}q$. Fix any signs $\epsilon_q=\pm1$ and write $V_dh(z)=h(dz)$. At the actual classical level $ND$ put
$$
 f^0_\epsilon=\prod_{q\in Q}(1-\epsilon_q qV_q)f,\qquad
 b=\min_{q\in Q}v_p(q+1).
$$
This is the old vector with Atkin–Lehner signs $W_q=-\epsilon_q$ and first coefficient one. Let $\mathcal S_\epsilon$ be the saturated $\mathbf Z_p$ lattice of weight-two cusp forms of level $\Gamma_0(ND)$ genuinely new at **every** $q\in Q$, of trivial character and $U_q=\epsilon_q$. Use the lattice defined by all Fourier coefficients at infinity.

**Theorem.** The largest $a\ge0$ for which $f^0_\epsilon$ is congruent coefficientwise modulo $p^a$ to an element of $\mathcal S_\epsilon$ is precisely $b$. The construction uses the same two weight-one forms with coefficients in a cyclic group algebra for all $2^{|Q|}$ signs at once. It does not require an auxiliary Selmer menu or place any conditions on the new primes beyond inertness and the displayed divisibility. At any of the [native menus with a unique characteristic-zero original residual branch](../notes/2026-12-13-the-first-two-full-congruence-depths-on-the-entire-steinberg-sign-cube-and-separation-of-its-true-branches-by-preassigned-good-inert-primes.md), the signed form in the theorem is a primitive comparator for the true native eigenline. For general $Q$ the integral vector is a cusp form, possibly a combination of eigenforms. Its comparison character on the new Hecke algebra modulo $p^a$ is obtained by the common old eigenvalues away from $pND$ and by the chosen $U_q$.

In particular, for any four marks in the [signed definite norm calculation](../notes/2026-12-13-the-explicit-definite-quaternion-order-all-signed-norm-theta-series-and-a-128-cusp-test-for-the-four-inert-native-central-values.md), the same classical all-new signed space contains an explicitly constructed vector whose reduction lies entirely in the original residual eigensystem and has first Fourier coefficient one. The norm series in that calculation recovers the **trivial** $K$ torus period. The comparator constructed here uses the arithmetic CM character at $p$.

## The arithmetic specialization on a finite group algebra

Suppose $a=b\ge1$. Put $P=(1+p\mathbf Z_p)/(1+p^a\mathbf Z_p)$, $A=\mathbf Z_p[P]$, and denote the Teichmüller lift on $\mathbf Z_p^\times$ by $\omega$. Use
$$
 \lambda(t)=\omega(t)[t/\omega(t)]\in A^\times,\qquad
 \operatorname{ev}_a:A\longrightarrow\mathbf Z/p^a,\quad
                          [u]\longmapsto u\bmod p^a.
 \tag{1}
$$
Thus $\operatorname{ev}_a\lambda(t)=t\bmod p^a$. Inverses of $\lambda$ in divisor sums below are set to zero at integers divisible by $p$.

Let $\psi$ be the arithmetic Hecke character of type $(1,0)$ inducing $f$ and fix a $p$-adic embedding of $K$. Choose the prime $\mathfrak p$ where $\psi(\mathfrak p)=\beta$ is the nonunit root of $X^2-a_p(f)X+p$; the other prime has unit root $\alpha$, with $\alpha\beta=p$. For ideals prime to the old conductor and to $\mathfrak p$, the values $\psi(\mathfrak a)$ are $p$-adic units. Define
$$
 \mathcal F(z)=\sum_{\mathfrak a}
      \lambda\big(\psi(\mathfrak a)\big)\,
                        e^{2\pi i\,N_K(\mathfrak a)z},
 \tag{2}
$$
where $\mathfrak a$ runs through integral ideals prime to those indicated conductors. Its coefficients lie in $A$ and its first coefficient is one. At each characteristic-zero specialization of $A$ (a finite character of $P$) this is a true weight-one Artin theta series. The finite character on ideals factors modulo the old Hecke conductor times $\mathfrak p^a$: for a generator congruent to one at that modulus, $\psi$ is the generator itself and (1) is one. At $\mathfrak p$ it contains the nontrivial tame Teichmüller character, and at the conjugate prime it is unramified. Thus the character is not conjugation invariant and its theta is cuspidal. Its nebentypus is the specialization of $\lambda$ since $\psi((t))=\kappa(t)t$ on positive rational integers prime to the conductors, and the Artin theta nebentypus includes a second $\kappa$. Its level divides $Np^a$. The old finite character has order prime to $p$ and is preserved on applying $\lambda$. This uses the usual CM theta construction, including the level and rational character formula. [Stubley, Classical forms of weight one in ordinary families, §2.3](https://jtnb.centre-mersenne.org/item/10.5802/jtnb.1242.pdf)

As an equality on *all* Fourier coefficients,
$$
       \operatorname{ev}_a\mathcal F=f^\alpha=f-\beta V_p f\bmod p^a .
 \tag{3}
$$
Removing the nonunit prime ideals deletes precisely the Euler root $\beta$. This distinction matters already on $p$-multiple coefficients for $a>1$.

For the second weight-one form use the universal inverse character. Its unnormalized constant and its other Fourier coefficients are
$$
 B=-\frac1{2p^a}\sum_{\substack{1\le t\le p^a\\p\nmid t}}
                       t\lambda(t)^{-1}\in\mathbf Q_p[P],
 \qquad e_n=\sum_{\substack{d\mid n\\p\nmid d}}\lambda(d)^{-1}\in A.
 \tag{4}
$$
The character is odd and ramified at $p$ at all specializations. The Bernoulli formula in (4) gives the same constant when a character has smaller actual $p$-power conductor: summing over all lifts adds a multiple of a zero character sum. Thus $B+\sum e_ne^{2\pi inz}$ specializes to the actual weight-one Eisenstein series of constant $L(0,\lambda^{-1})/2$. For the classical coefficient formula and the depth-one normalization see [Diamond–Im, Modular forms and modular curves, Example 2.2.4 and Remark 2.2.5](https://wstein.org/msri06/stein/Diamond-Im-Modular_forms_and_modular_curves.pdf).

There is an integral normalization with exact specialization at depth $a$. Take $c=1+p$. Multiplication by $c$ permutes the invertible residues modulo $p^a$, so
$$
 U=(1-c\lambda(c)^{-1})B\in A.
$$
Indeed the differences between $ct$ and their least positive representatives are multiples of $p^a$, with exactly the same $\lambda$-values. Under augmentation on $P$, $B$ becomes $-(2p)^{-1}\sum_{t=1}^{p-1}t\omega(t)^{-1}$, of valuation $-1$ since the sum reduces to $p-1$ modulo $p$. The factor $1-c$ has valuation one. Hence $U$ is a unit of the local ring $A$, whose maximal ideal is generated by $p$ and the augmentation ideal. The element $1-c\lambda(c)^{-1}$ is invertible over $\mathbf Q_p[P]$ since no characteristic-zero character value $\lambda(c)$ is the positive integer $c>1$. It follows in particular that
$$
 B^{-1}=(1-c\lambda(c)^{-1})U^{-1}\in A,\qquad
                   \operatorname{ev}_a(B^{-1})=0.
$$
The normalized form
$$
       \mathcal H(z)=1+B^{-1}\sum_{n\ge1}e_n e^{2\pi inz}
 \tag{5}
$$
therefore has coefficients in $A$, has the inverse nebentypus at every specialization, and is exactly the constant one modulo (1), to the entire prescribed depth.

## All true signs and all the new places

For $S\subset Q$ write $d_S=\prod_{q\in S}q$, $\epsilon_S=\prod_{q\in S}\epsilon_q$. Form the classical weight-two combination
$$
 G_\epsilon=\sum_{S\subset Q}\epsilon_S\,\mathcal F(d_S z)
                                       \mathcal H((D/d_S)z).
 \tag{6}
$$
At every characteristic-zero specialization its character is trivial and its level divides $Np^aD$. It is cuspidal. All its coefficients are in $A$.

At $q\in Q$, $\lambda(q)=-1$ exactly. For the ideal theta, inertness and $\lambda(\psi((q)))=\lambda(-q)=1$ show that its coefficients vanish at odd $q$-valuation and that $a_{q^2n}(\mathcal F)=a_n(\mathcal F)$. For the Eisenstein series these same properties follow from the finite sum $1+(-1)+\cdots+(-1)^j$ and (4); its constant coefficient is preserved. Consequently $U_q$ interchanges the two summands indexed by $S$ and $S\triangle\{q\}$, before their signs are applied. Indeed if the second scale is a multiple of $q$, a term contributing to a $q$-multiple exponent forces the index in the first series to be a multiple of $q^2$ whenever its coefficient is nonzero. Removing $q$ moves it to the first scale; the proof with the two series interchanged is identical. Thus $U_q G_\epsilon=\epsilon_q G_\epsilon$ identically.

All cuspidal constituents of (6) in characteristic zero are genuinely new at every $q$. If one were old there, its stabilizing roots would solve $X^2-a_q(h)X+q=0$ for a primitive lower-level weight-two form. A root $\epsilon_q$ would give $|a_q(h)|=q+1>2\sqrt q$. Finally (3) and (5) imply
$$
 \operatorname{ev}_aG_\epsilon
   = \sum_{S\subset Q}\epsilon_S V_{d_S}f^\alpha
   = (f^0_\epsilon)^\alpha\bmod p^a.
 \tag{7}
$$
Here $-q\equiv1\bmod p^a$, and the stabilizing operation $h\mapsto h-\beta V_p h$ commutes with these tame degeneracies. This vector has first coefficient one.

To pass from (6) to a single $\mathbf Z_p$ coefficient form, choose the $\mathbf Z_p$-linear functional $l:A\to\mathbf Z_p$ sending each $[u]$ to any representative of its image in (1). It lifts $\operatorname{ev}_a$ as a module map. The resulting form $l(G_\epsilon)$ is classical at $Np^aD$, as is seen by diagonalizing the finite group algebra in characteristic zero and applying descent. Its Fourier series is integral, it remains genuinely new with the stated signs, and it satisfies (7). Different choices of representatives give the same congruence. A characteristic-zero multiplicative specialization of $A$ is not needed here.

## Removing every auxiliary level at the study prime

Project integrally at level $Np^aD$ to the generalized residual $U_p$ eigenvalue $\bar\alpha$. This idempotent exists in the finite $\mathbf Z_p$ algebra of $U_p$ by the decomposition into its local factors. The operator is invertible on this summand; this includes the ordinary projection. The right side of (7) is an actual $U_p$ eigenvector with eigenvalue $\alpha$ over $\mathbf Z_p$. Thus (7) persists to the full depth after the projection. This argument works before or after applying $l$.

Every characteristic-zero constituent of the retained summand is old at $p$ from level $ND$. Indeed a weight-two primitive form of trivial character has $U_p=0$ at conductor exponent at least two, and $U_p=\pm1$ at conductor exponent one. At higher $p$-old levels its extra degeneracies have only zero as extra eigenvalue. These eigenvalues are excluded by $\bar\alpha\ne0,\pm1$. A primitive form $h$ good at $p$ occurring in the retained summand is ordinary and occurs there exactly on the line of $h^{\alpha_h}=h-(p/\alpha_h)V_ph$, where $\alpha_h$ is its unit root. The same statement with multiplicities holds for its other old translates away from $p$. These assertions follow directly from the $U_p$ matrix on $h,V_p h,\ldots,V_{p^j}h$ and the primitive local Euler factors.

The inverse on this entire summand preserves the integral Fourier lattice. For a series $w$ in it, define
$$
 \mathcal D(w)=\sum_{j\ge0}p^j V_{p^j}U_p^{-j}w.
 \tag{8}
$$
Apply $U_p^{-j}$ on the original ordinary summand *before* the indicated translate. For each positive coefficient the sum is finite, and all terms are integral if $w$ is. On $h^{\alpha_h}$ the sum telescopes to $h$. Spectral decomposition in characteristic zero shows that (8) is a classical cusp form of level $ND$, with all the prescribed new signs. The same formula on the eigenvector on the right of (7) telescopes to $f^0_\epsilon$. The operator $U_p^{-1}$ on the localized summand is integral and is a polynomial in $U_p$ there, so every step in (8) respects the congruence. This produces the desired form at its original level. The first coefficient is a unit and may be rescaled to one without changing the congruence.

For the upper bound at any $q\in Q$, since $a_q(f)=0$ one has
$$
 (U_q-\epsilon_q)f^0_\epsilon
  =-\epsilon_q(q+1)\prod_{r\in Q,\ r\ne q}(1-\epsilon_r rV_r)f .
 \tag{9}
$$
The first coefficient on the right has valuation $v_p(q+1)$. Every true signed new vector is annihilated by the same operator. This proves the claimed bound, including $b=0$. The old Atkin–Lehner signs follow from $W_q$ interchanging $h$ and $qV_qh$ for the lower-level trivial character. For the assertion on the exceptional primes, Hasse gives $|a_p(f)|\le2\sqrt p$, so for large $p$ the exceptions have $a_p(f)=\pm1$. CM Frobenius is an algebraic integer of $K$ of trace $a_p$ and norm $p$. Thus $4p=1+3v^2$ for an integer $v$, giving the stated bound by counting $v$.

There is a useful partial statement even at such an exceptional $p$. For $b\ge2$, apply the full ordinary projector and then $U_p^2-1$ to $l(G_\epsilon)$ at level $Np^bD$. This kills all conductor-one primitives at $p$ and the remaining nonordinary primitives have already been removed. Its congruence is $(\alpha^2-1)(f^0_\epsilon)^\alpha\bmod p^b$. Since $a_p(f)=\pm1$ and $\alpha^2-a_p(f)\alpha+p=0$, one has $v_p(\alpha^2-1)=1$: reducing $\alpha$ near $s=a_p(f)$ gives $(\alpha-s)\alpha=-p$ and $\alpha+s$ is a unit. All Fourier coefficients of the projected form are therefore divisible by $p$. Divide by $\alpha^2-1$, apply (8) and obtain a true signed form at level $ND$ congruent to $f^0_\epsilon$ at least modulo $p^{b-1}$.

## A native ordinary unit and actual Rankin centers for every character

Return to the nonexceptional split primes and a signed menu where the original residual block has its unique native system $g_\epsilon$ at tame level $ND$ and coefficient completion $\mathbf Q_p$. Work with (6) over $A$ itself. Apply both the integral good Hecke idempotent $e_E$ for the original residual system and the integral $U_p$ idempotent just used. They commute. The result in characteristic zero is a multiple of the single normalized ordinary line, since the original residual conductor excludes drops at the fixed old primes, the true $U_q$ excluded every mark-old constituent, and the $p$-part has been checked above. Its first coefficient gives the exact scalar
$$
 e_E e_{\bar\alpha}G_\epsilon=C_\epsilon g_\epsilon^{\alpha_g},
       \qquad C_\epsilon\in A^\times,\qquad
                    \operatorname{ev}_a(C_\epsilon)=1.
 \tag{10}
$$
Indeed $e_E$ preserves (7) because the visible old vector already has exactly the original good eigenvalues. Thus its first coefficient after arithmetic evaluation is one. In particular the scalar is a unit in the local group ring. The first equality is integral since the normalized primitive eigenvector has first coefficient one.

For every characteristic-zero character $\nu:P\to\overline{\mathbf Q}_p^\times$, including every character of lower conductor, this gives a nonzero ordinary projection with a $p$-adic unit coefficient. In particular put $\eta_\nu(\mathfrak a)=\nu(\lambda(\psi(\mathfrak a)))$, writing $\nu$ also for the coefficient specialization of $A$. Then in classical normalization
$$
                L\big(g_\epsilon\times\theta_{\eta_\nu},1\big)\ne0 .
 \tag{11}
$$
To justify this consequence, nonzero projection in (10) implies that some Petersson pairing of a $p$-old test vector of $g_\epsilon$ against one of the products in (6) at $\nu$ is nonzero. Good Hecke decomposition is orthogonal for the isotypic subspaces, and the $U_p$ idempotent preserves each of them. In that product the cusp factor is an old translate of the weight-one theta series, and the other factor an old translate of the actual holomorphic weight-one Eisenstein series of character $(\nu\lambda)^{-1}$. Unfolding its Eisenstein family gives the usual $\mathrm{GL}_2\times\mathrm{GL}_2$ Rankin integral at the middle point for the weight-two form and weight-one theta. All finite translates only change the local test functions. The local zeta integrals are polynomial multiples of their local $L$-factors, and the normalization of the Eisenstein section is regular here, with the possible global Dirichlet normalizing value at $1$ of a nontrivial character. The archimedean gamma factors at this critical value are finite. Thus vanishing of the primitive Rankin value would force every one of these integrals to vanish. With the opposite Petersson convention one obtains the complex conjugate, which has the same vanishing since the weight-two form has real Hecke eigenvalues. This proves (11). The weight-one section at imprimitive length can equivalently be taken at its actual conductor and translated to the stated level. [Jacquet–Piatetski-Shapiro–Shalika, Rankin–Selberg convolutions, American Journal of Mathematics 105 (1983)](https://www.math.columbia.edu/~hj/Rankin%20Selberg%20convolutions.pdf)

The full unit assertion in (10) concerns the ordinary *spectral coefficient with these test vectors*. The Artin factor in (11) carries the nontrivial Teichmüller character at one study-prime place. This supplies an unconditional nonvanishing companion even for native signs with a forced zero of the untwisted central value. A unit of the trivial toric projection of the definite principal class would give the original usual-Sha conclusion by the four-mark result, and its nonvanishing at infinitely many $p$ remains open.

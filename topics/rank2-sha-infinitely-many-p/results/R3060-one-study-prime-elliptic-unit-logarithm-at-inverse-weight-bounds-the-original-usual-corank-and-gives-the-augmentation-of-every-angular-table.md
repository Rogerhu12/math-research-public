# R3060 — One study-prime elliptic-unit logarithm at inverse weight bounds the original usual corank and gives the augmentation of every angular table

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-one-study-prime-elliptic-unit-logarithm-at-inverse-weight-bounds-the-original-usual-corank-and-gives-the-augmentation-of-every-angular-table.md)。以下保留全部证明正文。

# One study-prime elliptic-unit logarithm at inverse weight bounds the original usual corank and gives the augmentation of every angular table

Take $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, $f=90$, and the [two normalized functions whose logarithmic derivatives give the original fixed $G$](../notes/2026-12-13-the-full-character-module-of-the-elliptic-units-whose-common-translation-derivative-recovers-the-original-one-sided-period.md). Thus
$$
 d\log F_1+\omega\,d\log F_2=f^2G\,dz,\qquad F_j(O)=1.
$$
In fact $F_j\in K(E)$: residues of the $K$-rational differential $G\,dz$ give the $\mu_6$-valued marks $t(d)/f$, in $K$. Each integral coordinate divisor of these residues is therefore $K$-rational, and normalization at $O$ gives descent. Write $A(Y)=\log_p F_1(Y)+\omega\log_p F_2(Y)$.

Let $p$ be a sufficiently large good study prime. If it splits, mark $\mathfrak p\mid p$ and use the connected line $E[\mathfrak p]$ at this place. If it is inert, use the full connected $E[p]$. Let $T$ generate this module and put $P=p$ and $h=1$ in the ordinary case, $P=p^2$ and $h=2$ at an inert prime. Its group of scalars is $D=\mathbf F_P^\times$ acting through inertia. Let $\theta:D\to\mu_{P-1}$ be the Teichmüller lift in the marked local field, put
$$
 e_\theta=\frac1{P-1}\sum_{a\in D}\theta(a)^{-1}[a],
 \qquad z_0(Y)=-x(Y)/y(Y),\qquad w=e_\theta z_0(T).
$$
Here $[a]$ on a table evaluates its argument at $aT$, leaving coefficients fixed. Define
$$
             L_p=\frac{p^{h-1}}{w}\,e_\theta A(T).                         \tag{1}
$$
This number belongs to $K_{\mathfrak p}$, is integral and nonzero, and is transcendental over the algebraic numbers in this embedding. It is independent of the generating point $T$.

At an ordinary prime let $C_p(X)$ be the multiplicative measure of the original one-sided $G$, with $[1+p]=1+X$, as specified below. Then
$$
 v_p(L_p)=v_p\big(C_p((1+p)^{-1}-1)\big)
 \ \ge\ 2+\operatorname{corank}_{\mathbf Z_p}\Sha(E/\mathbf Q)[p^\infty].
                                                                            \tag{2}
$$
Thus $v_p(L_p)\le3$ suffices for finiteness of the entire usual primary. If $v_p(L_p)=2$, the primary is zero. We give a test using only **one global algebraic unit** modulo an explicit power of the unique prime over the marked $\mathfrak p$ in $K(E[\mathfrak p])$.

For either splitting type let $q=(\lambda)(\bar\lambda)$ be another sufficiently large split prime, with $\lambda$ an integral generator. For any cyclic quotient $\Gamma$ of $(\mathcal O_K/\lambda)^\times$ killing $\mu_6$, write $\mathcal C_i$ for the $i$th fiber in the nonzero $\lambda$-torsion. Put
$$
 A_i(T)=\sum_{Q\in\mathcal C_i}\{\log_p F_1(T+Q)+\omega\log_p F_2(T+Q)\},
 \quad L_{q,i}=\frac{p^{h-1}}w\,e_\theta A_i(T),\qquad
 d_i=\sum_{Q\in\mathcal C_i}G(Q).
$$
These are integral $L_{q,i}$ in the unramified angular algebra at $p$. Their exact characteristic-zero augmentation is
$$
       \sum_iL_{q,i}=\big(t(\lambda)^{-1}\theta(\lambda)-1\big)L_p .       \tag{3}
$$
The fixed Euler factor is a unit at $p$ whenever the marked residual CM root $\lambda t(\lambda)^{-1}$ differs from one. This includes the regular prime-order short conductors. The angular differences span the full nontrivial angular representation with the following exact linear independence: after choosing one basis per rational difference block their logarithms, projected as here to the indicated study character, are linearly independent over $\overline{\mathbf Q}$. Equivalently for each $q$ the only relation on the cyclic differences $L_{q,i}-L_{q,i+1}$ is their sum. Blocks for distinct $q$ are independent from one another, from $L_p$, and from their conductor logarithms $\log_p(\lambda/\bar\lambda)$. For nonzero Euler factors in (3), the only relations on the undifferenced tables together with $L_p$ are the displayed augmentations.

In the residue field, with arithmetic Frobenius denoted by $x\mapsto x^p$, the same table satisfies
$$
 \overline {L_{q,i}}=
 \begin{cases}
 f^2(\bar d_i-a_p(E)^{-1}\bar d_i^{\,p}) &p\text{ split},\\
 f^2\bar d_i^{\,p^2} &p\text{ inert}.
 \end{cases}                                                             \tag{4}
$$
In the ordinary case Frobenius permutes the angular labels because $G$ is defined over $K$. On any angular $p$-group the resulting operator $1-a_p(E)^{-1}\mathrm{Fr}$ is invertible. Thus (4) preserves the whole residual augmentation order of the original one-sided period on that group. The finiteness criterion requires an upper bound on the valuation in (2).

## Global units and characteristic-zero angular readings

All torsion values used here are global units by the disjoint-section argument for $F_j$: at every finite place after potential good reduction every old pole retains some prime divisor of $90$ in its reduced order. The new points have orders prime to $90$. CM tame inertia gives the complete group $D$ on the connected study torsion, both for the height-one ordinary line and for the height-two CM Lubin–Tate module over the unramified quadratic field at an inert prime. The moving $\lambda$-line is unramified at $p$ and supplies its entire scalar group by inertia at $\lambda$.

For completeness consider the multiplicative group tensored with $\overline{\mathbf Q}$, and form the formal combination of the $F_j$ with coefficients $1,\omega$. For any nontrivial angular character $\chi$, its component at the joint characters $\theta$ on the study point and $\chi$ on the angular index is nonzero. Indeed the proof of the [full character module](../notes/2026-12-13-the-full-character-module-of-the-elliptic-units-whose-common-translation-derivative-recovers-the-original-one-sided-period.md) gives a nonzero ordinary complex absolute-log pairing by the primitive finite Hecke character with old part $t$, study part $\theta^{-1}$ and new part $\chi$ or $\chi^{-1}$ according to the projector. The tensor with coefficients $1,\omega$ selects $t$ itself. The three conductors are coprime, the study modulus is prime also at an inert $p$, and the scalar restrictions of $t$ and $\theta^{-1}$ cancel. The finite Fourier argument and the nonvanishing at one apply equally to $\mathbf F_{p^2}^\times$. Omitting the $\lambda$ factor proves nonvanishing also for $e_\theta A(T)$ before taking any $q$: $t\theta^{-1}$ is a primitive nontrivial finite ray character. At any fixed $p$-adic embedding, multiplicative independence of units modulo torsion implies independence of their logarithms over $\overline{\mathbf Q}$ by [Brumer's theorem](https://doi.org/10.1112/S0025579300003703). Thus these same projected vectors have nonzero logarithmic images and the angular character decomposition gives the asserted ranks and the one norm relation on differences. Disjoint inertia at the distinct $\lambda$ separates all nontrivial angular blocks from the study-only vector. The conductor numbers have divisors at the two opposite moving primes and absolute norm one, so their logarithms are independent from these unit blocks and one another, just as in [the simultaneous logarithm argument](../notes/2026-12-13-genuine-off-diagonal-cm-readings-give-a-full-block-of-independent-logarithms-at-every-place-and-transcendental-quotients-by-the-original-euler-logarithm.md).

The nonzero linear forms in logarithms here are transcendental as well, by the inhomogeneous form of the $p$-adic linear-forms theorem: the constant $1$ and rationally independent $p$-adic logarithms of algebraic numbers are linearly independent over $\overline{\mathbf Q}$. Equivalently apply the $p$-adic analytic subgroup theorem to $\mathbf G_a\times\mathbf G_m^r$ and a putative relation with a nonzero algebraic constant, after clearing local valuations and entering the logarithm disk. A connected subgroup with surjective projection to the independent torus and to $\mathbf G_a$ is the entire product, since a torus and an additive group have no common connected quotient. Multiplying by the nonzero algebraic $p^{h-1}/w$ preserves this conclusion.

The distribution identity giving (3) follows directly from divisors. For each $j$, the norm of $F_j$ under $[\lambda]$ has divisor $f\sum_d n_{j,d}[-T_{\lambda d}]$. Its value at $O$ is one by antipodal pairing. After taking the two-coordinate tensor this gives
$$
 \sum_{Q\in E[\lambda]}\big(\log_p F_1(T+Q)+\omega\log_p F_2(T+Q)\big)
                  =t(\lambda)^{-1}A(\lambda T).
$$
Removing $O$ and projecting to $\theta$ proves (3). Different choices of generator of the ideal give the same factor, since $t(u)=\theta(u)=u$ on $\mu_6$. At a split regular conductor $q\equiv1\bmod p$, the two residual CM roots have product one, so the Euler factor is a unit if $p\nmid\#E(\mathbf F_q)$.

## The first ramified coefficient

Write $e=P-1$ and $z=z_0(T)$. At $p$ the relevant extension is totally tamely ramified of index $e$. The value $z$ is a uniformizer. This also follows directly from the Newton polygon of $[p](z)/z$ on the connected torsion: its linear-series coefficient before division is $p$, and the first unit nonlinear coefficient occurs at degree $P$. In the ordinary case this coefficient reduces to $a_p(E)$, by the Frobenius characteristic equation $[p]=[a_p]\mathrm{Fr}-\mathrm{Fr}^2$ on the reduction. In the inert case $a_p=0$ and $[p]=-\mathrm{Fr}^2$, with inversion negating $z_0$. Consequently
$$
 \frac {z^e}{p}\equiv
 \begin{cases}-a_p^{-1}&h=1,\\1&h=2\end{cases}
 \pmod {z}.
$$
CM actions on the cotangent at $O$ give $z_0(aT)/z\equiv a$. Thus $w/z\equiv1$, and $[a]w=\theta(a)w$. This proves independence of the generator in (1) and descent to the inertia invariants after division by $w$.

For a power series $V(Z)$ integral in the Néron parameter with $V(0)=1$ and linear coefficient $c$, the logarithm series converges at $T$. If $h=1$, the only terms of $\log V(T)/z$ that can survive reduction are powers $k=1,p$ of $V(T)-1$. Indeed $k-1-e v_p(k)>0$ for all other $k$. Its residue is $\bar c-a_p^{-1}\bar c^p$. If $h=2$, the only term of $p\log V(T)/z$ that can survive is $k=p^2$, since $e+k-1-e v_p(k)>0$ otherwise. The residue is $\bar c^{p^2}$. These assertions also hold when $\bar c=0$ by the same bounds. The residue before division by the parameter scales by $a$ on replacing $T$ by $aT$, since $a^p=a$ in the ordinary case and $a^{p^2}=a$ in the inert case. Projecting the numerator to $\theta$ and replacing $z$ by $w$ leaves the residue unchanged.

Apply this termwise to $\prod_{Q\in\mathcal C_i}F_j(Z+Q)$, which equals one at $Z=O$ by inversion and has integral formal expansion there by the disjoint sections. Their two linear coefficients combine to $f^2d_i$ by the differential identity and $dz/dz_0=1$ at $O$. The coefficient $\omega$ in the combination is fixed by the corresponding $P$-power Frobenius, proving (4). The same argument with $F_j$ alone proves integrality in (1). At an ordinary prime $a_p\not\equiv1\bmod p$ for all sufficiently large $p$: the rational point $(0,15)$ has order three, so $\#E(\mathbf F_p)$ is divisible by three, whereas $p\mid\#E(\mathbf F_p)$ and Hasse's bound would force this order to equal $p$. The augmentation of the ordinary operator is therefore nonzero.

## The inverse-weight value and the single-unit congruence

At the marked ordinary place choose the integral formal isomorphism $\iota:\widehat{\mathbf G}_m\to\widehat E$ over the completed unramified integer ring, with additive elliptic logarithm $\Omega_p\log(1+u)$ and $\Omega_p$ a unit. Take $T=\iota(\zeta_p-1)$; this is one of the algebraic connected $p$-torsion points. Let $\mu$ be the bounded measure on $\mathbf Z_p$ whose additive Amice transform is $G(\iota(u))$. Put $\langle x\rangle=x/\theta(x)$ on units and use $1+p$ as generator. The pushforward of $\mu$ restricted to the units by $x\mapsto\langle x\rangle$ defines $C_p(X)$.

An exact integration formula on $|u|<1$ is
$$
 A(\iota(u))=f^2\Omega_p\int_{\mathbf Z_p}
                         \frac{(1+u)^x-1}{x}\,d\mu(x).
$$
At $x=0$ take $\log(1+u)$. Indeed the coefficient at $u^k$ in the integrand is $\binom{x-1}{k-1}/k$. This gives uniform convergence in $x$ on each smaller closed disk and permits differentiation there. The invariant derivative gives precisely the defining differential, and both constants at $u=0$ vanish. At $u=\zeta_p^a-1$ the integrand vanishes on $p\mathbf Z_p$, including zero. On the units the Teichmüller projector gives the usual sum $g=\sum_{a\in\mathbf F_p^\times}\theta(a)^{-1}\zeta_p^a$, multiplied by $\theta(x)/(p-1)$. Hence
$$
          L_p=\frac{f^2\Omega_p g}{(p-1)w}
                         C_p\big((1+p)^{-1}-1\big).
$$
The ratio $g/w$ is a unit: the constant coefficient in the expansion of $g$ in $\zeta_p-1$ vanishes and the linear coefficient reduces to $\sum_a a^{-1}a=-1\bmod p$. Both uniformizers have valuation $1/(p-1)$. This proves the equality of valuations in (2).

The old [original measure comparison](../notes/2026-12-09-the-ordinary-teichmuller-average-of-the-original-marked-elliptic-function-and-its-rank-in-fixed-cm-jet-matrices.md) identifies this $C_p(X)$ with a unit times $H_p((1+p)(1+X)-1)$. In comparing the two conventions for $G$, grouping the six unit translates gives the present $G$ equal to $6/f$ times the earlier sum of sixfold averages, a fixed $p$-adic unit. The one-variable main conjecture and the base-field surjection of [Coates–Liang–Sujatha, Theorem 2.5 and (31), (32), (37)](https://arxiv.org/pdf/0901.3832#page=7) make $X^{2+t_p}$ divide $C_p(X)$ integrally, where $t_p$ is the corank of the ordinary usual primary over $\mathbf Q$. Evaluating at $(1+p)^{-1}-1$ proves (2). The same source's parity result makes $t_p$ even. If the valuation equals two, $C_p(X)/X^2$ is a unit power series. The cited paper's Corollary 2.7 and the argument (38) then give triviality of the whole usual primary, using the nonanomalous reduction proved above.

For a completely algebraic precision-four test choose integers
$$
 b_{1,a}\equiv\theta(a)^{-1},\qquad b_{2,a}\equiv\omega\theta(a)^{-1}
                                       \pmod {p^4}
$$
in the marked ordinary embedding. Form
$$
             U_p=\prod_{a\in\mathbf F_p^\times}
                         F_1(aT)^{b_{1,a}}F_2(aT)^{b_{2,a}}
                       \ \in\mathcal O_{K(E[\mathfrak p])}^\times .
$$
In the completion at the marked prime $\mathfrak P$, all $\log_p F_j(aT)/w$ are integral by the first-layer calculation. Thus $\log_p U_p/w\equiv(p-1)L_p\bmod p^4$. Moreover $U_p\equiv1\bmod\mathfrak P$. If $U_p-1$ has valuation exactly $1/e$, write $U_p-1=cz$ with $\bar c\ne0$. This residue belongs to $\mathbf F_p$ since the connected torsion field at this place is totally ramified over $\mathbf Q_p$. The same first-layer computation gives $\log_p U_p/z\equiv(1-a_p^{-1})\bar c\ne0$. At greater depth the logarithm is an isometry, by its convergent series. It follows, independently of the integer representatives, that
$$
 v_p(L_p)\le3\quad\Longleftrightarrow\quad
          U_p\not\equiv1\bmod\mathfrak P^{\,4(p-1)+1}.
$$
The exact characteristic-zero nonvanishing proved above holds for every sufficiently large ordinary $p$. Proving this last noncongruence for infinitely many such $p$ would establish the original assertion for $E$.

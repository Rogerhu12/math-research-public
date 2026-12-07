# An arbitrary-degree Hecke return and the four reflected coordinates in its remaining terms

Use $S$, the five fixed rational functions $f_i=q_i$, and the five-axis functions $\mathcal A_i(u)$ of [the simultaneous marking](2026-12-07-five-independent-marked-directions-through-the-original-derivative.md). Set $F_i=S/f_i$, $N=34$, $\mathscr L=\mathcal O_E(NO)$, $J=J_p(S)$ and $w_i=\mathcal A_i'(1)$. The last five numbers are independent over $\overline{\mathbf Q}$ by [the degree-34 inverse-moment theorem](2026-12-07-five-reflected-logarithms-and-a-marked-derivative-of-the-original-source.md). All comparisons below are at one fixed good split study prime $p>7$.

## The original isotypic component at unbounded degree

Choose a different good split auxiliary prime $\ell>17$. Put $c_0=\psi_E(\mathfrak l)$, $a_0=\bar c_0$, and
$$
 a=a_0^n,\quad c=c_0^n,\quad q=ac=\ell^n,\quad r=c/a,\qquad
 n=n_0(p-1)p^k .
$$
Choose $n_0$ so that both generators to this power are $1\bmod 2N$. Thus $r\to1$ in the chosen $p$-adic embedding and $r\ne1$ at every finite stage. Denote pullback on sections by $j_dF(z)=F(dz)$, with the actual sigma automorphy. It takes degree $N$ to $Nq$ for $d=a,c$.

In the degree-$Nq$ theta group let $A=E[a]$, $C=E[c]$. The two deck actions are lifted to fix $j_a$ and $j_c$, respectively. Write $T_y$ for the former lift when $y\in A$ and write $P_C$ for the normalized average over the latter deck group. Its image on holomorphic sections is $j_c H^0(\mathscr L)$ by descent. The cross commutator of $A,C$ is perfect since they are complementary order-$q$ subgroups of $E[q]$ and $(N,q)=1$. Consequently the projectors $T_y P_C T_y^{-1}$ are precisely the $q$ distinct character projectors for $C$ and sum to the identity, on meromorphic as well as holomorphic sections.

On all the lower holomorphic sections,
$$
 P_C j_a=a^{-1}j_c . \tag{1}
$$
Here the scalar is in the chosen physical normalization. First, the endomorphism $j_c^{-1}P_C j_a$ on $H^0(\mathscr L)$ commutes with the full level-$N$ theta group. Indeed the lifted clock and shift commute with the $C$-average and pull through $j_a,j_c$ with labels multiplied by $a,c$, respectively. The congruences $a,c\equiv1\bmod2N$ identify both the labels and their half-pairing phases. Equivalently one may use the magnetic translation formula: a shift by a lattice vector with coefficients divisible by $2$ changes the phase at any $N$-division representative by one. The irreducible $N$-dimensional clock-and-shift representation makes the endomorphism a scalar.

To determine it, use the *original* $S$ at the auxiliary study place above $\ell$, where $v_\ell(c_0)=1$. The R300 core identity for this section, iterated, is $\nu_S|_{\ell^n\mathbf Z_\ell}=a^{-1}[c/a]_*\nu_S$. Thus the average of the actual $C$-translated germs $S[P](w)$ is $a^{-1} S((c/a)w)$. Substituting $w=az$ gives (1) on $S$. These are the normalized translations on $j_a S$: multiplication by $a$ permutes $C$, the rigidifications give $\Theta(au)=r_a(u)\Theta(u)^q$ and $\sigma(au)=r_a(u)\sigma(u)^q$ for $0\ne u\in C$, and $a\eta(au)=q\eta(u)$. The lift fixing $j_c$ uses the kernel normalization $\Theta(u)^q=c/Dr_c(u)$; cancellation with the periodic derivative of $\sigma(cu)$ gives the trivial deck phase on $j_c$. These are the same canonical phases as in [the whole-orbit calculation, §§2–3](2026-12-07-the-original-whole-derivative-as-one-etale-orbit-of-logarithms-and-higher-moments.md). The identity of algebraic section maps may now be read at the original study prime $p$. The absolute value of the complex scalar also agrees with $q^{-1/2}$, as forced by the perfect cross commutator.

## All the terms after projection

Consider the meromorphic section $D_{i,n}(z)=F_i(az) f_i(cz)$ of degree $Nq$. The rational factor descends through $[c]$. Since $j_aF_i$ is $A$-invariant, (1) gives the entire decomposition
$$
 D_{i,n}=\frac1a\sum_{y\in A} T_y j_c
       \big(F_i(w)f_i(w-cy)\big).                                  \tag{2}
$$
Here $T_y$ uses the convention of translating its input by $+y$; undoing $T_y$ shifts the rational marked factor by $-cy$. In particular
$$
 P_C D_{i,n}=a^{-1}j_c S .
$$
This is an actual return to the original isotypic section at every auxiliary depth. The remaining terms have an explicit geometry. For a primitive $y\in A$ of sufficiently large order, the poles of $F_i(w) f_i(w-cy)$ occur at translates by $cy$ of the fixed poles of $f_i$. None is canceled by the fixed zeros of $F_i$. The five pole sets are disjoint: before translation they are the nonzero $\delta$-, $2$-, primitive $2\delta$-, $\lambda$- and $\bar\lambda$-kernel marks, respectively. Any nontrivial combination of these five specific descended sections has a pole. As $\ell$ is outside their support, all the translated sections appearing in the $p$-adic identity are regular at the relevant ordinary origin after the indicated deck shifts. Integrality after fixed scalar extension, or boundedness at each fixed $n$, follows from good reduction and the fact that prime-to-$p$ torsion in different tame primary parts remains distinct after reduction.

Write $R_{i,n}$ for the sum of the actual ordinary $J_p$ evaluations of the terms inside (2) with $y\ne O$, *before* multiplication by $1/a$. The unit mass of the marked section $F_i(z)f_i(rz)$ is the mass of $S$ because $r\equiv1\bmod p$ and the additive test $1_{u+rv\in\mathbf Z_p^\times}$ depends only on $r\bmod p$. This original unit mass is zero. Thus applying $J_p$ to the left side of (2) gives $\mathcal A_i(r)$: the extra $\log_p\langle a\rangle/\log_p(1+p)$ from the common dilation multiplies zero mass. The $y=O$ contribution has $J_p(j_c S)=J$. We obtain the exact equality
$$
                  a^{-1} R_{i,n}=\mathcal A_i(r)-a^{-1}J.          \tag{3}
$$

## Which logarithms occur in the residual first derivatives?

For every $\mathbf d=(d_i)\in\overline{\mathbf Q}^5$ with $\sum d_i=0$, Taylor expansion of (3) gives
$$
 \lim_{k\to\infty}\frac{\sum_i d_i R_{i,n}}{a(r-1)}
  =\sum_i d_i w_i
  =\frac{\Omega_p}{\log_p(1+p)}N_p\left(\sum_i d_i S\,D\log f_i\right).
                                                                  \tag{4}
$$
On the four-dimensional indicated plane the right side is injective and gives linear combinations of the **same five abelian logarithms** as the marked derivative. Thus a hypothetical replacement of all these limiting complementary traces by algebraic or multiplicative logarithms from a fixed torus misses their actual abelian components. For example the $p$-adic analytic subgroup theorem, applied to the product of the relevant abelian variety and a fixed torus, separates their algebraic linear spans after the common period and logarithm-of-weight normalization; such a product has no algebraic character taking a nonzero abelian logarithm into its torus.

For a general $\mathbf d$ one has the precise leading limit
$$
 \lim_{k\to\infty}\frac{\sum_i d_i R_{i,n}}{a(r-1)}
   =\sum_i d_i w_i+
       \left(\sum_i d_i\right)
       \frac{\log_p a_0}{\log_p(c_0/a_0)}J .                        \tag{5}
$$
Indeed $(1-a^{-1})/(r-1)$ tends to the displayed logarithmic ratio. The two logarithms are nonzero: $a_0$ and $c_0/a_0$ are $p$-adic units, and neither is a root of unity, by their complex absolute value or their unequal valuations at the two places over $\ell$. Formula (5) leaves exactly one common uncomputed quantity. For coefficients $(2,1,1,1,1)$ the inverse moment in the first term is that of $-\sigma^{34}D(S/\sigma^{34})$, since $f_0^2\prod_\alpha f_\alpha=1/(x^2P(X))$.

There is a second way to isolate the common term. Use $f_0^2$ as another mark; its order four at $O$ is still at most $\operatorname{ord}_0 S=6$. Its marked derivative is exactly $2w_0$. With $R_{f,n}$ defined in (3) for a general such mark,
$$
 a^{-1}(R_{f_0^2,n}-2R_{f_0,n})
     =(a^{-1}-1)J+O((r-1)^2).                                      \tag{6}
$$
The corresponding unshifted rational expression inside a nontrivial summand is
$$
 S(w)\left[\left(\frac{f_0(w-cy)}{f_0(w)}-1\right)^2-1\right].
$$
Thus (6) is a description of the outstanding scalar by a specific residual trace, without the first-order reflected logarithms. A nonzero independent evaluation of (6), or any arithmetic condition forcing an incompatible leading term in (5), would control $J$. The projection (1) itself gives no such evaluation.


## The rational principal parts and a second exact projection

For $f=f_0=1/x$ write $s_B=\sqrt B$. On the original curve one has
$$
 f=\frac1{6s_B} D\log\frac{y-s_B}{y+s_B},\qquad
 f^2=\frac{x-D(y/x)}{2B}.
$$
The first identity follows from $Dy=3x^2$ and $y^2-B=x^3$. The two poles of $f\,dz$ are at the nonzero $\delta$-torsion, and this differential is logarithmic after the stated algebraic scaling. The second uses $Dx=2y$: it has a genuine second-kind $x\,dz$ component. In a term of (6) these identities apply to the coordinate $w-cy$; they are multiplied by the different theta sections $S(w)x(w)$ and $S(w)x(w)^2$, respectively. The logarithmic description of the unweighted rational differential does not classify the weighted residual as a multiplicative logarithm.

In fact, for $e=1,2$ and the above endomorphism $a$ fixing $E[\delta]$, the ordinary rational-function trace satisfies
$$
 \sum_{aP=w} f(P)^e=a^e f(w)^e.
$$
For $e=1$ the residues at the two poles scale by $a$. For $e=2$ the Laurent expansion has no simple-pole term at either point, because $D^2x=6x^2$ vanishes there, so the only polar term scales by $a^2$. In both cases a constant difference is impossible by the nontrivial $\mu_3$ character of $f^e$.

Let $P_A$ denote the $A$-invariant projection, and put $H_e=j_a(S/f^e)\,j_c(f^e)$. Since its theta factor descends through $[a]$, the last rational trace gives
$$
 P_A H_e=\frac{a^e}{q}\,j_a\big((S/f^e)(w)f(cw)^e\big),\qquad
 P_A P_C H_e=q^{-1}j_aS .
$$
For the second equality use $P_A P_C P_A=q^{-1}P_A$ on $j_aS$ together with (1), or conjugate and interchange the two complementary seeds in (1). Thus, writing $\mathcal A_e$ for the marked axis for $f^e$,
$$
 J_p\big(P_A(1-P_C)(H_2-2H_1)\big)
 =q^{-1}\big(a^2\mathcal A_2(c)-2a\mathcal A_1(c)+J\big)
 =O((r-1)^2).
$$
Here $\mathcal A_2'(1)=2\mathcal A_1'(1)$, and $a-1,c-1$ are $O(r-1)$ by the nonzero fixed logarithmic ratios. By (6) the first-order residue containing only $J$ is therefore in the further term $(1-P_A)(1-P_C)(H_2-2H_1)$. The order of the two noncommuting projectors is as written.

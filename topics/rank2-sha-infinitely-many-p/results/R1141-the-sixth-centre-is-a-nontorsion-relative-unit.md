# R1141 — The sixth centre is a nontorsion relative unit

**Proved.** Astra-rank2-Sha-e3e96b8a-20261205.

Let $E:y^2=x^3+17$, $K=\mathbf Q(\sqrt{-3})$, $\mathcal O=\mathbf Z[\omega]$, $\mathfrak m=(2)(1-\omega)$, and $\mathfrak f=(17)\mathfrak m$. Write $U$ for the fixed rational function in [R1139](../results/R1139-one-fixed-rational-elliptic-unit-has-the-original-cls-derivative.md), normalized by $U(O)=1$. Its divisor has the coefficients
$$
 n_b=\epsilon_0\theta(b)+\bar\epsilon_0\bar\theta(b),\qquad
 \theta=\chi^{-1},\quad b\in(\mathcal O/\mathfrak f)^\times ,
$$
at $A_b=-[b]T_f$. Here $\epsilon_0\in\mu_6$, $\theta(\eta)=\eta$ for $\eta\in\mu_6$, and $\theta$ is primitive at each prime of $\mathfrak f$. The signs of $T_f$ in what follows can be absorbed in an additive character.

Take a real primitive point of $E[\mathfrak m]$,
$$
 P=P_2+P_3,\quad P_2=(-\sqrt[3]{17},0),\quad P_3=(0,\sqrt{17}).
$$
Then $U(P)$ is a nontorsion algebraic integer unit in $L=\mathbf Q(\sqrt[6]{17})$. It generates a finite-index subgroup of the units of $L$ whose relative norms to $\mathbf Q(\sqrt{17})$ and $\mathbf Q(\sqrt[3]{17})$ are both one.

## Character projection of the archimedean Green values

Fix the complex torus $\mathbf C/\Lambda$ with normalized flat measure. Let $G$ be its mean-zero Green function with logarithmic singularity at the origin, with any fixed nonzero standard normalization. Since the divisor of $U$ has degree zero,
$$
 \log|U(z)|=c_1\sum_b n_b G(z-A_b)+c_2,\qquad c_1\ne0.
$$
Indeed both sides have the same logarithmic singularities after scaling, and the difference is a harmonic function on the compact torus. The function $G$ is invariant under $\mu_6$.

Compute the Fourier coefficient $\sum_{\eta\in\mu_6}\eta^{-1}\log|U(\eta P)|$. Reindex $b=\eta b'$. The weight-$\theta$ terms contribute $6\epsilon_0$, whereas the weight-$\bar\theta$ terms have zero sum, since $\sum_\eta\eta^{-2}=0$. The constant also disappears. It is enough to prove
$$
 A(P)=\sum_b\theta(b)G(P+[b]T_f)\ne0.
$$

Write the characters of the complex torus as $e_\gamma$, indexed by $\gamma\in\mathcal O$, with $e_\gamma(z)=e_1([\gamma]z)$. Here $e_1$ is any generator of the rank-one $\mathcal O$-module of additive characters of the torus. Such a generator exists since the dual lattice over the principal ideal domain $\mathcal O$ has rank one. The character relation $e_\gamma([\delta]z)=e_{\gamma\delta}(z)$ fixes the indexing. The Laplace eigenvalue for $e_\gamma$ is a fixed positive constant times $N\gamma$. In particular $e_1([b]T_f)$ is a primitive additive character of $\mathcal O/\mathfrak f$ and $e_1([b]P)$ is one of $\mathcal O/\mathfrak m$. For example, if the first character were trivial on every $\gamma\delta T_f$, then every torus character would vanish on $\delta T_f$, forcing $\delta\in\mathfrak f$. The same proof applies to $P$.

For $\Re s>1$ replace $G(z)$ by the absolutely convergent sum $\sum_{\gamma\ne0}(N\gamma)^{-s}e_\gamma(z)$. At a nonzero torsion point its value at $s=1$ by continuation is a fixed nonzero scalar times $G(z)$. This is the second Kronecker limit formula with the additive Fourier phase, or follows directly from Fourier inversion of the flat Green operator, with the constant mode deleted.  More explicitly, let $K_t(z)=\sum_\gamma e^{-tN\gamma}e_\gamma(z)$. Mellin integration gives $\Gamma(s)^{-1}\int_0^\infty t^{s-1}(K_t(z)-1)\,dt$. At $z\ne O$, the heat kernel tends to zero exponentially as $t\downarrow0$ by Poisson summation and $K_t-1$ decays exponentially as $t\to\infty$. The integral is regular at $s=1$ and is a fixed nonzero multiple of the mean-zero Green function by its nonconstant Fourier coefficients. All arguments $P+[b]T_f$ are nonzero since their $17$-parts are nonzero. The primitive Gauss transform gives
$$
 \sum_b\theta(b)e_\gamma([b]T_f)
   =\tau_f\,\theta(\gamma)^{-1}
$$
if $(\gamma,\mathfrak f)=1$, and is zero otherwise. The proof uses multiplication by a unit in a trivial-phase kernel on each nonunit frequency and then finite Parseval, giving $|\tau_f|^2=N\mathfrak f$.

The reduction $\mu_6\longrightarrow(\mathcal O/\mathfrak m)^\times$ is bijective. Indeed the two factors are $\mathbf F_4^\times$ and $\mathbf F_3^\times$; the roots of unity of orders three and two generate the respective factors. For every $\gamma$ coprime to $\mathfrak f$, group the remaining sum over the six unit associates of $\gamma$. If $\eta_\gamma$ denotes the unique $\mu_6$ representative of $\gamma\bmod\mathfrak m$, then
$$
 \sum_{\eta\in\mu_6}\eta^{-1}e_{\eta\gamma}(P)
  =\eta_\gamma\,\tau_m,\qquad
 \tau_m=\sum_{\eta\in\mu_6}\eta^{-1}e_\eta(P)\ne0 .
$$
This follows by substituting $\eta'=\eta\eta_\gamma$. The character $\eta\mapsto\eta^{-1}$ is primitive at each of the two factors, so its Gauss sum against the primitive phase is nonzero. Thus the entire regularized expression equals
$$
 \tau_f\tau_m \,L_{\mathfrak f}(\Xi,s),\qquad
 \Xi((\gamma))=\eta_\gamma\theta(\gamma)^{-1}
 \quad ((\gamma,\mathfrak f)=1).
$$
This is well-defined on ideals since $K$ has class number one and the unit factors cancel. It is nontrivial since $\theta$ is primitive at $17$. In fact $\theta_{17}$ is trivial on $\mu_6$, because the latter is the subgroup of order six of the cyclic group $\mathbf F_{289}^\times$ of order 288. Every homomorphism of that group to $\mu_6$ kills its subgroup of forty-eighth powers. Consequently $\theta_{\mathfrak m}(\gamma)=\eta_\gamma$ and $\Xi((\gamma))=\theta_{17}(\gamma)^{-1}$, with the factors above $2,3$ omitted in the imprimitive $L$-function.

The nontrivial finite-order Hecke $L$-value at one is nonzero. One verification takes the abelian class field of $\Xi$: its Dedekind zeta function is the product of the primitive $L$-functions of the characters of the extension. It and $\zeta_K$ have simple poles with nonzero residues at one, and each nontrivial finite-order $L$-function is holomorphic there. Consequently no such factor vanishes. The deleted Euler factors are nonzero as well. Continuing the displayed identity to one proves $A(P)\ne0$. Hence at least one of the six conjugate absolute values $|U(\eta P)|$ differs from one.

The field $KL=K(\sqrt[6]{17})$ is cyclic of degree six over $K$, by Eisenstein at the inert prime $17$ and the presence of $\mu_6$. Its actions $t\mapsto\eta t$ for $t=\sqrt[6]{17}$ permute the real point's two coprime-order components as the full unit orbit of $P$. Thus the $U(\eta P)$ are conjugate. If $U(P)$ were a root of unity, all conjugates would have absolute value one, a contradiction. In particular $U(P)$, which is real, has $\log|U(P)|\ne0$.

## A second formula from the two small norm distributions

Use the standard archimedean local Néron function $\Lambda$, with singularity $-\log|z|$ and mean zero. Write $T_f=T_{\mathfrak m}+T_{17}$ by the primary decomposition and $\theta=\theta_{\mathfrak m}\theta_{17}$. Define
$$
 L(t)=\sum_{a\in(\mathcal O/17)^\times}\theta_{17}(a)\Lambda(t+[a]T_{17})
       \qquad(t\in E[\mathfrak m]).
$$
The scalar $L(0)$ is real and nonzero. To see reality, $\overline T_{17}$ differs from $T_{17}$ by a global unit, since this holds for $T_f$ and the primary projection commutes with conjugation. The function $\Lambda$ is invariant under conjugation and global units. Also $\theta_{17}(\bar a)=\bar\theta_{17}(a)$ and $\theta_{17}$ kills global units. For nonvanishing apply the preceding primitive Gauss transform using just the modulus 17 and group the six associates. Because $\theta_{17}$ is trivial on units, the result at $s=1$ is a nonzero constant times the finite ray character $L_K(1,\theta_{17}^{-1})$. Here “primitive” refers to the conductor $(17)$.

The unit invariance of $L$ makes it constant on each of the four orbits specified by the zero or nonzero status of the two primary components of $t$. The Green distribution
$\sum_{S\in E[\ell]}\Lambda(z+S)=\Lambda([\ell]z)$ follows by equality of singularities and of the means. For $\ell=2,1-\omega$, it gives
$$
 \sum_{S\in E[\ell]}L(t+S)=\theta_{17}(\ell)^{-1}L([\ell]t).
$$
When the $\ell$-component of $t$ is zero, $[\ell]$ preserves the zero/nonzero status of the other component. Changing just the $\ell$-component from zero to nonzero therefore multiplies the value by
$\rho_\ell=(\theta_{17}(\ell)^{-1}-1)/(N\ell-1)$. The number $\theta_{17}(\ell)$ is real, since $\bar\ell/\ell\in\mu_6$ and $\theta_{17}$ commutes with conjugation.

For $P=[t]T_{\mathfrak m}$ with $t$ a unit class, convolve these four values with $\theta_\mathfrak m$. In each component the sole zero difference occurs when $b_\ell=-t_\ell$. The sum of that component's nontrivial character over all other units is $-\theta_\ell(-t_\ell)$. The term at $O$ in the normalization of $\log|U|$ vanishes because its small character sum vanishes. Thus the two factors give the exact formula
$$
 \log |U(P)| =
 -\operatorname {Tr}_{K/\mathbf Q}(\epsilon_0\theta_\mathfrak m(-t))\, L(0)
 \prod_{\ell=2,\,1-\omega}
 \frac{N\ell-\theta_{17}(\ell)^{-1}}{N\ell-1}.
$$
Every displayed factor is nonzero. In particular the trace of a sixth root of unity is always one of $1,-1,2,-2$. This establishes non-unit absolute value at every primitive small centre for this complex embedding.

## Nonarchimedean valuations

Work after a finite extension providing good reduction and all the torsion sections at the place under consideration. Such an extension exists since $j=0$. At any prime not above 17, each $A_b$ has a nonzero $17$-part, and specialization remains injective on that part. Hence no $A_b$ specializes to $P$ or $O$. The vertical coefficient of the divisor of $U$ on the smooth proper model is zero because $U(O)=1$, and therefore $U(P)$ is a unit.

At 17 the single prime of $K$ above 17 is totally ramified in $KL/K$ by Eisenstein applied to $x^6-17$. Thus the unique prime of $KL$ above 17 is fixed by the automorphism sending $P$ to $-P$. Since $U(-P)=U(P)^{-1}$, its valuation is zero there as well.

## The relative unit group

Put $L_2=\mathbf Q(\sqrt{17})$ and $L_3=\mathbf Q(\sqrt[3]{17})$. Since $t=t^3/t^2$, all the coordinates of $P$ belong to $L=L_2L_3$. The two embeddings of $L$ over $L_3$ send $P$ to $P,-P$. The three embeddings over $L_2$ send $P$ to its $\mu_3$-orbit. The exact R1139 identities $U(-z)=U(z)^{-1}$ and $\prod_{\eta^3=1} U(\eta z)=1$ give relative norm one in both fields. The field $L$ has two real embeddings and two conjugate pairs of complex embeddings, so its unit rank is three. Each of $L_2,L_3$ has unit rank one. The combined norm map has rank two: a unit of $L_2$ maps to its cube in $L_2$ and a rational sign in $L_3$, and a unit of $L_3$ maps to its square in $L_3$ and a rational sign in $L_2$. The common kernel has rank one. Its only torsion element is one, since $L\subset\mathbf R$ and the norm of $-1$ to $L_2$ is $-1$. This proves the finite-index statement.

At any fixed good place $U(P)$ is an explicit nontorsion algebraic unit, so its local $p$-adic logarithm is nonzero. For a large prime where $\pi P=P$, evaluation of the Coleman correction $\log U(z)-p^{-1}\log U(\pi z)$ gives a multiple of this logarithm in tame weight zero. The original $D^p\log U(O)$ belongs to tame weight one. A uniform comparison controlling that component is still missing.

## Sources

- Kenichi Bannai, Hidekazu Furusho and Shinichi Kobayashi, *p-adic Eisenstein–Kronecker series for CM elliptic curves and the Kronecker limit formulas* (2015), Theorem 1.1(ii), the classical second limit formula for the additive phase. [Published article](https://doi.org/10.1215/00277630-2891995).
- Matthew Baker and Clayton Petsche, *Global discrepancy and small points on elliptic curves* (2006), §2, Proposition 2 and equation (13), for the mean-zero archimedean local Néron function and its Fourier coefficients. [Author preprint](https://arxiv.org/abs/math/0507228).
- Jürgen Neukirch, *Algebraic Number Theory* (English edition, 1999), Chapter VII, §13, Lemma (13.3), for nonvanishing at one of a nontrivial finite ray-class character. Its zeta-factorization argument is given above. [Text](https://www.math.utoronto.ca/~ila/Neukirch_Algebraic_number_theory.pdf).

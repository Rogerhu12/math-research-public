# Fixed polar support for one window of original Hecke traces

Use the fixed-window trace and the actual high-contact $V$ of R1144. Write $\mathcal E/R$ for the smooth elliptic model at the chosen good split prime, with $R=\mathcal O_{K,\mathfrak p}^{\wedge}=\mathbb Z_p$, and $e=p-1$. Work away from the fixed exceptions. Fix an odd rational integer $q>1$ prime to all selected residue characteristics. Let $S=E[q]-\{O\}$ as a reduced effective divisor and $M=q^2-1$. For a window $m<p<2m$, let $k=\lceil(2m+1)/M\rceil$. There is one function $L_m\in K(E)$ for the entire window, with polar divisor bounded by $kS$, such that $\widetilde\Gamma_m=h L_m$ is the same four-digit calibrator as the finite $\Gamma$ in the fixed-field Hecke trace note. Here $h=1/t=-y/x$ and $\Gamma(P)=\sum A_a h([a]P)$, where $A_a$ is the ordinary integral lift of $\omega_p(a)$ modulo $p^4$. At every nonzero $P\in E[\pi]$,
$$
 v_{\mathfrak p}\big(\widetilde\Gamma_m(P)-\Gamma(P)\big)\ge4-1/e.
 \tag{1}
$$

## Integral restriction at the formal cyclic kernel

The relative Cartier divisor $\mathcal C_\pi=[\pi]^*(O)-(O)$ is effective and finite flat of degree $e$. Indeed $\ker[\pi]$ lies, on the special fibre, entirely at $O$, where a parameter is $t=-x/y$. The formal endomorphism is $[\pi](t)=\pi t+\cdots$, reducing to a unit times $t^p$ in the sense of formal order. Division by $t$ cuts out the residual Cartier divisor. Weierstrass preparation makes $[\pi](t)/t$ a distinguished polynomial of degree $e$ times a unit. The polynomial is Eisenstein since its constant term has valuation one and the other coefficients below degree $e$ vanish modulo $p$. This proves flatness, shows that the special fibre is $e[O]$, and identifies $H^0(\mathcal C_\pi,\mathcal O)$ with the entire ring of integers $R[t(T)]$ of the totally ramified field $K_\mathfrak p(T)$. In the last assertion $t(T)$ is an Eisenstein uniformizer and the totally ramified residue-field extension is trivial. Thus the single value $t(T)\Gamma(T)$, integral of valuation zero, defines a section on the entire residual divisor. Its conjugate values correspond to the other nonzero kernel points.

On the good model $S$ is finite étale, disjoint from the residual divisor at the special fibre. It therefore gives the natural trivialization of $\mathcal O(kS)$ along $\mathcal C_\pi$. Restriction
$$
 H^0(\mathcal E,\mathcal O(kS))\longrightarrow H^0(\mathcal C_\pi,\mathcal O)
$$
is surjective. On the special fibre its cokernel injects into $H^1(\mathcal E_{\mathbb F_p},\mathcal O(kS-e[O]))=0$, since $kM-e>0$. The source base-changes surjectively (its line bundle already has positive degree) and the finite free target base-changes exactly. Nakayama's lemma gives surjectivity over $R$, hence modulo $p^4$ as well.

The usual odd division polynomial $\psi_q$ has divisor $S-M[O]$, and its leading coefficient on the affine Weierstrass model is the unit $q$. Consequently the following basis works integrally over every such $R$:
$$
 \frac{x^i y^j}{\psi_q^k},\qquad i\ge0,\ j=0,1,\quad 2i+3j\le kM.
$$
Multiplication by $\psi_q^k$ identifies the space with $H^0(\mathcal E,\mathcal O(kM[O]))$. The displayed numerators, including $1$, have distinct pole orders at $O$, counting all nonnegative integers through $kM$ other than $1$. They give a basis on the special fibre and hence a basis over $R$. Choose local coefficients for any lift of $t(T)\Gamma(T)$. In the common basis lift their simultaneous residues modulo all $\mathfrak p^4$ to $\mathcal O_K$ by the Chinese remainder theorem. The resulting $L_m$ has the advertised support. In the Eisenstein lattice the coefficients can be taken with absolute value at most a fixed constant times $(\prod p^4)^{1/2}$, since every ideal is principal, the absolute complex size of a generator is its square-root norm, and the fundamental lattice has bounded covering radius. Rational integer CRT lifts of size $\prod p^4$ also suffice. In both cases the log coefficient height is $O(m)$. Dividing the kernel restriction error by $t(P)$ proves (1).

For a common truncation $N=\lfloor(6m+1)/s\rfloor$ from R1144 put $G_m=C_N(V)\widetilde\Gamma_m$. Its nonzero polar support is contained in the fixed set consisting of $S$, the poles of $V$, and the poles of $h$. It is regular and zero at $O$. On each nonzero formal division point multiplication by $C_N(V(P))$ of valuation at least $s/e$ makes the error in (1) strictly larger than four. Its unweighted Hecke trace therefore retains the original sufficient inequality. The support is fixed across all windows if $V,q$ are fixed. The maximum pole order of $G_m$ is bounded by $a=m_0N+k+1$. Fix $s,q$ sufficiently large that $6m_0/s+2/M<1$. Then $a<p$ for all sufficiently large windows.

On the fixed complement of small disks at $S$, all the normalized monomial basis elements have magnitude at most $\exp(O_q(kM))$, including at $O$ where the numerator pole is canceled. On the disks multiply by the $k$th power of the local coordinate and use the same boundary bound and maximum modulus. Distance of nonzero $\pi$-torsion from $S$ is at least $c_q/\sqrt p$. Thus at these points $|L_m(P)|\le \exp(O_q(m))p^{k/2}$ in each complex embedding, including its CRT coefficients and the number of basis elements. The archimedean bound for the integral trace is at most
$$
 \tfrac12(m_0N+k+1)\log p+O_{V,q}(m).
$$
The fixed $S$ introduces no new moving denominators. At places not dividing $q$ or a fixed bad-model denominator, $S$ stays disjoint from all nonzero $\pi$-points for all sufficiently large $p$. At the finitely many old places fixed vertical denominators of the chosen basis grow at most exponentially in $kM$. The fixed bound $O_{V,q}(m)$ for their logarithms suffices.

## The four columns

Replace $G_m$ by its $\mu_6$-average, which preserves the whole kernel trace, takes the union of six fixed polar supports, and preserves the bound $a<p$. Let $\mathcal B$ denote this common finite set of nonzero torsion points. For the Abelian coordinate $z$ write the principal parts at $B$ as $\sum_{j=1}^a u_{B,j}(z-B)^{-j}$ and put $Z_j=(-1)^{j-1}D^{j-1}E_1^*/(j-1)!$. Elliptic partial fractions give
$$
 G_m(z)=c_m+\sum_{B\in\mathcal B}\sum_{j=1}^a u_{B,j}Z_j(z-B).
$$
Indeed $\sum_B u_{B,1}=0$ eliminates the nonholomorphic term of $E_1^*$; all the indicated leading Laurent coefficients are one, and the holomorphic difference on the torus is constant. At the current prime the $u_{B,j}$ are integral after the fixed exclusions: in an integral local parameter the Laurent coefficients of $G_m$ are integral, and transforming them to Abelian principal parts of order $\le a<p$ uses only the truncation of $z=\int\varpi$ below degree $p$, with unit denominators. For a nonzero torsion point $A$ of order dividing $n$, the identity $D\log\psi_n(z)=nE_1^*(nz)-n^2 E_1^*(z)$ follows by comparison of poles and oddness. Its Laurent constant at $A$ is $-n^2 E_1^*(A)$, because the pole of the first term there has zero constant. The algebraic division polynomial and the invariant formal parameter show that these torsion values are algebraic and Galois covariant. The finitely many values $E_1^*(-\pi B)$ are integral away from fixed exclusions, since multiplication by $\pi$ permutes the points of a fixed torsion level. The terms of $Z_j$ with $j\ge2$ are algebraic derivatives of $\wp$ (for $j=2$ the lattice has $s_2=0$), divided by a $p$-unit factorial because $j\le a<p$. They too are integral at the evaluations. Evaluating the identity at $O$ therefore shows that $c_m$ is $\mathfrak p$-integral.

The distribution relation is $\sum_{P\in E[\pi]}E_1^*(z+P)=\pi E_1^*(\pi z)$. The leading residues on both sides coincide, their nonholomorphic parts agree since $\pi\bar\pi=p$, and comparing odd functions kills the constant. Consequently $\sum_P Z_j(z+P)=\pi^j Z_j(\pi z)$. For a fixed residue class of the CM endomorphism $\pi$ modulo an annihilator of $\mathcal B$, let $\rho$ denote its action on $\mathcal B$ (understood in the ambient annihilator torsion). Define
$$
 A_{j,m,\rho}=\sum_B u_{B,j} Z_j(-\rho B),\qquad j=1,2,3 .
$$
These three values and $c_m$ are fixed throughout the portion of the window in this ray class and are in $K$ by Galois covariance. The Hecke trace satisfies
$$
 B_{m,\mathfrak p}\equiv p c_m+\pi A_{1,m,\rho}+\pi^2 A_{2,m,\rho}+\pi^3 A_{3,m,\rho}\pmod{\mathfrak p^4}.
$$
The four columns are $(p,\pi,\pi^2,\pi^3)$. In particular the degree-$p$ holomorphic constant remains as its own column. One may either keep finitely many ray classes, or restrict to a class with its corresponding loss in prime density. This fixed-rank description preserves the original scalar. The size of a nonzero determinant of actual coefficient vectors relative to the products of the primes in the window is still unbounded by these calculations.

## The constant term has the same linear height bound

Work over a fixed number field $L$ containing the coordinates of the fixed polar set $S$, and enlarge $S$ by $O$ and the $\mu_6$-orbits of its points. Replace the test function by $G=\frac16\sum_{\epsilon\in\mu_6} G_m\circ[\epsilon]$. This preserves its complete isogeny trace at $O$. Write $w$ for the local additive parameter with $dw=\varpi$, and let $a_{B,k}$ be the coefficient of $w^{-k}$ at $B$. The almost-holomorphic Eisenstein function $Z=E_1^*$ has residue one and put $Z_k=(-1)^{k-1}D^{k-1}Z/(k-1)!$ for $k\ge2$. Thus $Z_2=x$ on the present CM lattice. There is a unique constant $c$ such that
$$
G(w)=c+\sum_{B\in S}a_{B,1}Z(w-b)+\sum_{B\in S,\ k\ge2}a_{B,k}Z_k(w-b).
$$
Indeed $\sum_B a_{B,1}=0$ by the residue theorem on $G\varpi$, so the right polar sum is meromorphic and periodic. Subtracting it cancels every pole.

For $B\ne O$ choose an integer $M>0$ killing all of $S$ and choose $f_B\in\overline K(E)^\times$ of divisor $M[B]-M[O]$. The logarithmic differential $\theta_B=M^{-1}d\log f_B$ is defined over $L$ and
$$
\theta_B=(Z(w-b)-Z(w))\,dw .
$$
To check the constant, choose any lift $b$ of $B$. The meromorphic function
$$
\left(\frac{\sigma(w-b)}{\sigma(w)}\right)^M\exp(\eta(Mb)w)
$$
is periodic by the Legendre relation $\eta(Mb)\ell-\eta(\ell)Mb\in2\pi i\mathbf Z$ for $\ell\in\Lambda$, and has precisely the divisor of $f_B$. Its logarithmic derivative divided by $M$ is $\zeta(w-b)-\zeta(w)+\eta(Mb)/M$. Since $\eta(\ell)=s_2\ell+\bar\ell/A$ on $\Lambda$, this is the displayed difference of $Z$. A Galois automorphism fixing $B$ changes $f_B$ by a constant and hence fixes $\theta_B$. Put $\theta_O=0$.

The differential $\beta=G\varpi-\sum_B a_{B,1}\theta_B$ has zero residues. Its de Rham class is $c[\varpi]$. In fact the terms with $k\ge3$ are differentials of elliptic functions, and $Z_2(w-b)dw=x(w-b)dw$ represents the class of $x(w)dw$ for every $B$: their difference is the differential of $-(Z(w-b)-Z(w))$. Their summed coefficient vanishes, since $a_{\epsilon B,2}=\epsilon^2 a_{B,2}$ and $\mu_6$ has nontrivial square character. Equivalently $\beta$ belongs to the weight-one line in $H^1_{\rm dR}(E/L)$. The dual second-kind differential $\eta_0=x\varpi$ has a single double pole at $O$ and pairs nontrivially with $\varpi$ (in the parameter $w$, a primitive starts $-w^{-1}$). The algebraic residue formula for this pairing gives the exact ratio
$$
c=\frac{\sum_{B\in S}\operatorname{Res}_B(H_B\,\beta)}
        {\operatorname{Res}_O(H_O\,\varpi)},\qquad dH_B=\eta_0 .
$$
A change of the additive constant of $H_B$ does not change the numerator because $\beta$ has zero residues. This formula avoids all the divided higher derivatives in the original polar decomposition.

Precisely, suppose the maximal pole order is $d=O(m)$ and in fixed algebraic local parameters $u_B$ the coefficients required in $G\varpi$ have common denominator of logarithmic norm $O(m)$ and absolute size $\exp(O(m))$ at each complex embedding. These hypotheses hold for integer or fixed-denominator coordinate polynomials of degree $O(m)$, coefficient height $O(m)$, and fixed polar support, as well as their products of bounded total degree in fixed rational functions with a common coefficient denominator of logarithmic norm $O(m)$. To see the claim directly for such expressions, enlarge once the finite set of primes of bad reduction of the curve, the fixed functions, parameters and sections. Their local Laurent expansions are integral away from these primes; at a fixed bad prime, the algebraic implicit-function recursion gives an exponential-in-the-index bound after one fixed scaling of the parameter and function. At an archimedean place use one fixed small circle at each section and Cauchy's formula. Pole orders, polynomial degrees and the sum of the required expansion indices are $O(m)$. Subtracting the finitely many fixed $\theta_B$ with their residue coefficients preserves the same bounds. In an integral parameter the primitive $H_B$ is formed from the fixed Laurent series of $x\varpi$ by dividing its $u_B^{j-1}du_B$ coefficient by $j$; there is no logarithmic term, including at $O$. Through degree $d+O(1)$ its additional common denominator consequently divides $\operatorname{lcm}(1,\dots,d+O(1))$ up to fixed bad primes of total logarithmic cost $O(m)$. The residue ratio has logarithmic height $O(m)$. For each fixed $k$, the same proof gives height $O_k(m)$ for
$$
a_{B,k}=\operatorname{Res}_B(w^{k-1}G\varpi)
$$
using $w=\int_B\varpi$ with zero constant and a power at most $k-1$ of the same least common multiple. Constants in these height bounds depend on the fixed functions and sections. The estimate does not give a numerical surplus against the CRT modulus over a prime window.

## Sources

- [The original elliptic-unit line has high-contact generators with simple poles](../results/R1144-the-original-elliptic-unit-line-has-high-contact-generators-with-simple-poles.md), for the fixed unit, its contact and the original logarithmic truncation.
- [A fixed-field Hecke trace for the complete original fourth digit](2026-12-05-a-fixed-field-hecke-trace-for-the-original-fourth-digit.md), formulas (1)–(4), for the finite-field calibrator and the original valuation comparison.
- Kenichi Bannai, Hidekazu Furusho and Shinichi Kobayashi, *$p$-adic Eisenstein–Kronecker series for CM elliptic curves and the Kronecker limit formulas*, Nagoya Math. J. 219 (2015), 269–302, §2.1, Definitions 2.2 and 2.4 and Theorem 2.5 (pp. 272–274), and §3.1, Definition 3.3, Propositions 3.4 and 3.10 and Corollary 3.9 (pp. 280–282), for the Eisenstein–Kronecker normalization and distribution factor. [Published paper, author-hosted PDF](https://www.math.nagoya-u.ac.jp/~furusho/paper/BFK.pdf).
- Joseph H. Silverman, *The Arithmetic of Elliptic Curves*, second edition (2009), Chapter VI, §3, Lemma 3.3, for the Weierstrass sigma quasi-periods. [Publisher](https://doi.org/10.1007/978-0-387-09494-6).
- [R1139, One fixed rational elliptic unit has the original CLS derivative](../results/R1139-one-fixed-rational-elliptic-unit-has-the-original-cls-derivative.md), for the fixed curve and its chosen normalization of $E_1^*$.

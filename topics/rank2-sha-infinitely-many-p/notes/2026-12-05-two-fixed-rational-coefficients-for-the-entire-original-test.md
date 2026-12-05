# Two rational coefficients for the complete original test throughout a prime window

Take the actual $E:y^2=x^3+17$, the invariant parameter $w$, the original $g(w)=\sum_{n\ge0}b_n w^{6n}$, and $z=17/y^2$. At every sufficiently large good prime $p=6H+1$ use the original CM Frobenius $\pi$ with $\pi\bar\pi=p$ and $v_p(p)=1$. The source for the original test is $\kappa_p=D^{p-1}g(O)$, $D=d/dw$. This note uses a two-step version of [the common integral prefixes](2026-12-05-integral-full-minors-for-a-common-five-row-window.md) and the terminal band construction of [the four highest columns](2026-12-05-the-four-highest-auxiliary-columns-in-the-original-sixteen-factor-matrix.md).

Fix $M,\Delta>0$ with $4\Delta+1<M$. A prime window consists of all $p=6H+1$ with $M\le H\le M+\Delta$. From $g,z$ and $t=-x/y$, we will define two rational numbers $K_0,K_1$ using only $M,\Delta$. If the window contains a sufficiently large prime, the denominator in their definition is nonzero. For every such prime both numbers belong to $\mathbb Z_p$ and
$$
 v_p(\kappa_p)<4
 \quad\Longleftrightarrow\quad
 v_p(K_0+pK_1)<2 .
 \tag{1}
$$
Moreover an infinite whole usual primary group implies $K_0\in p^2\mathbb Z_p$ and $K_1\in p\mathbb Z_p$. For $\Delta\to\infty$ the numerator defining $K_0$ is nonzero. The logarithmic heights of these two rational numbers are $O(M\log M)$. The currently proved estimate does not make the common divisibility contradict the height.

## The rational data

For $0\le j\le2$ set $S_j=[-2\Delta+j(M+\Delta),\,2\Delta+jM]\cap\mathbb Z$, $L(j,a)=6a+j$ at $a\in S_j$. Retain all three sets including $(0,0)$. Their physical positions $a$ are distinct. Let $F=t^6$ and
$$
 f_j^v(k)=(6k)_{\underline{2-j}}[w^{6k}]v(w)\quad(k\ge0),
 \qquad f_j^v(k)=0\quad(k<0).
$$
The two fixed sources in the main columns will be $v=g,z$. Define
$$
 V_{(j,a),a'}=f_j^F(a+1-a'),\qquad
 U_{d,v}(j,a)=\frac{f_j^v(a)}{L(j,a)^{d+1}},\qquad
 Y_{d,v}=V^{-1}U_{d,v}.
$$
Set the main entries at $(0,0)$ to zero. The auxiliary matrix $V$ is lower triangular in the physical positions and its diagonal constants are $30,6,1$ for the three types. Write $I=S_2=[2M,2M+2\Delta]$ and define the rational functional $\ell$ by $\ell^t|_I=\boldsymbol1^t V_{I,I}$, zero elsewhere. Put
$$
 A=\ell^tY_{0,z},\quad B=\ell^tY_{1,z},\quad
 C=\ell^tY_{2,g},\quad J=\ell^tY_{3,g},
 \qquad K_0=C/A,\qquad K_1=J/A-CB/A^2 .
 \tag{2}
$$
All operations in (2) are over $\mathbb Q$; they use no chosen place or auxiliary residue lifts.

## The zero-th moment of the calibrating function

Let $\mu_v$ be the integral measure obtained from $v$ in the original formal multiplicative coordinate. Its unit Mellin transform is $\mathcal M_v(k)=\int_{\mathbb Z_p^\times}\langle x\rangle^k\,d\mu_v(x)$. At a good ordinary prime,
$$
 \mathcal M_z(0)=z(O)-\frac1p\sum_{Q\in E[\pi]}z(Q)
       =-\frac13(1-\pi^2\epsilon^{-2}/p)\in\mathbb Z_p^\times ,
 \tag{3}
$$
where $\epsilon\in\mu_6$ acts on $E[2]$ as $\pi$ does. The first equality follows by averaging the Amice transform over $p$th roots of unity; they correspond to the connected $\pi$-torsion on $E$. For the second equality, each nonzero $T\in E[2]$ has $x(T)=\alpha$, $\alpha^3=-17$, and the addition formula gives $x(P+T)=\alpha+3\alpha^2/(x(P)-\alpha)$. Partial fractions yield
$$
 z(P)=\frac13-\frac19\sum_{T\in E[2]\setminus O}\frac{x(P+T)}{x(T)} .
$$
The sum of $x(P+Q)$ over $Q\in E[\pi]$ is $\pi^2 x([\pi]P)$ plus a constant by comparison of double-pole principal parts. This constant disappears in the last expression since $\sum 1/x(T)=0$. The action of $(\mathcal O_K/2)^\times$ on $E[2]$ comes from $\mu_6$, and $x([\epsilon]T)=\epsilon^{-2}x(T)$. Evaluating the trace at $O$ gives (3).

## An integral lattice and a common functional of exact order

Let $\mathfrak b$ be the formal period. The [original period normalization](2026-12-05-the-finite-weil-pairing-and-the-original-log-lattice.md) gives $\mathfrak b^{p-1}/\bar\pi\in1+p\widehat{\mathcal O}^{\mathrm{nr}}$. For each prime in the window define $T$ on the physical rows by
$$
 (T u)_{m,a}=p^{-m}\sum_{j=0}^m(-1)^{m-j}\binom mj
               \bar\pi^{-j}(jp)!\,u_{j,i+jH},\qquad i=a-mH.
 \tag{4}
$$
All predecessors lie in their bands, and $\det T$ is a unit since the diagonal at type $m$ is $\bar\pi^{-m}(mp)!/p^m$. The matrix $TV$ has integral entries. Indeed at a shift $k=1-a'$ set $h=6(i+k)<p$. The physical scaled summand has factorial multiplier $(jp)!/(jp+h-2)!$ multiplying $\bar\pi^{-j}D^{h+j(p-1)}F(O)$. For $h\ge 2$ the multiplier is an inverse product of units with a convergent expansion in $pj$. At $h\le0$ use $(jp)_{\underline{2-h}}$, with zero whenever the physical coefficient vanishes below its derivative order. On unit moments the dependence on $j$ is through the $j$th power of $\mathfrak b^{p-1}x^{p-1}/\bar\pi\in1+p\widehat{\mathcal O}^{\mathrm{nr}}$, so modulo $p^2$ the constant and linear terms have respective divisibilities $1,p$. Positive physical orders are at least six, so dropping nonunits is permitted modulo $p^2$. At order zero and $j=2$ the multiplier $(2p)!$ already absorbs $p^2$. This proves the required prefix divisibilities. The same argument applies to $g,z$. Since $\det(V)$ is a unit, $(TV)^{-1}$ is integral as well.

Write $e_0$ for the raw coordinate vector at $(0,0)$ and $W=V^{-1}e_0$. Equation (4) gives $p^2T e_0\equiv e_{(2,2H)}\pmod p$. Since the latter row has top type, $T^{-1}e_{(2,2H)}=c_p e_{(2,2H)}$ with $c_p=\bar\pi^2p^2/(2p)!$ a unit. It follows that
$$
 p^2 W\equiv c_p V^{-1}e_{(2,2H)}\pmod p .
$$
This is a congruence of integral vectors because $(TV)^{-1}$ is integral and $V^{-1}e_{(2,2H)}$ only involves the upper band submatrix with integral entries and unit diagonal. Also $\ell$ is locally integral, since its auxiliary displacements have order at most $6(2\Delta+1)<p$. By the definition of $\ell$, one has $\ell^tV^{-1}e_{(2,2H)}=1$. Thus
$$
 v_p(\ell^t W)=-2
 \tag{5}
$$
simultaneously throughout the window, for this one specified functional.

## Recovery of the two coefficients of the original Mellin quotient

Put $e=p-1$ and in the local field write $\Phi_v(x)=\mathcal M_v(ex/p)$ as a formal power series. Each coefficient of degree $k$ has valuation at least $-v_p(k!)$ by the integral measure and the bound $\log\langle x\rangle\in p\mathbb Z_p$. The original ordinary Selmer comparison gives $\operatorname{ord}_0\Phi_g\ge2$, and at least four if the whole primary group is infinite. The latter implication uses the Mordell–Weil rank two, parity, and the ordinary one-variable main conjecture, as given in [the original four samples and whole usual primary group](2026-12-05-four-original-elliptic-samples-for-the-complete-test.md). For Coates–Liang–Sujatha, *The Tate–Shafarevich group for elliptic curves with complex multiplication* (2009), it uses Theorem 2.5, Proposition 2.6 and equations (31)–(33), (37). [CLS, pp. 7–10](https://arxiv.org/pdf/0901.3832)

Define $r_2,r_3$ by $\Phi_g(x)/\Phi_z(x)=r_2x^2+r_3x^3+O(x^4)$. They are integral by (3), since $p$ is large. The following are vector congruences modulo the integral lattice:
$$
 \begin{split}
 Y_{0,z}-\mathcal M_z(0)W&\equiv0,\\
 Y_{2,g}-r_2Y_{0,z}&\equiv0,\\
 Y_{3,g}-r_2Y_{1,z}-r_3Y_{0,z}&\equiv0.
 \end{split}
 \tag{6}
$$
To verify them, apply $T$ before multiplying by $(TV)^{-1}$. For a nonzero fine position $i$ one has $0<|6i|<p$. The factors $(6i+jp)^{-(d+1)}$ have integral expansions in $pj$, preserving the normalized prefix integrality in (4). At the centre $i=0$ the physical summand for $U_{d,v}$, at $j=1,2$, is congruent to
$$
 (pj-1)(\mathfrak b^e/\bar\pi)^j
       \frac{\Phi_v(pj)}{(pj)^d}
$$
to any fixed precision for sufficiently large $p$. This follows from $N=j(p-1)$ and the cost at least $N$ of dropping the nonunits in the moment formula for $D^Nv(O)$. At $d=0$ for $z$ the regular value at $j=0$ is $-\mathcal M_z(0)$; subtracting this positive multiple of the raw $e_0$ restores that regular value. For the next two rows of (6), the respective numerators $\Phi_g(x)-r_2x^2\Phi_z(x)$ and $\Phi_g(x)-r_2x^2\Phi_z(x)-r_3x^3\Phi_z(x)$ vanish to orders at least three and four. Division by $x^2$ and $x^3$ gives series vanishing at zero. Their values at $x=pj$, multiplied by the prefactors displayed above, have constant and linear terms modulo $p^2$ with respective divisibilities $1,p$. Indeed the needed low factorial denominators are units, and for all higher $k$ the bound $k-v_p(k!)$ exceeds the fixed precision after division. Taking finite differences and dividing by $p^m$, $m\le2$, proves the last two congruences. For the single unregularized column $Y_{1,z}$, the central terms before taking differences are in $p^{-1}\widehat{\mathcal O}^{\mathrm{nr}}$, so $p^3Y_{1,z}$ is integral.

Apply $\ell$ to (6). By (3) and (5), $v_p(A)=-2$, in particular $A\ne0$. Also $v_p(B)\ge-3$ and
$$
 K_0\equiv r_2\pmod{p^2},\qquad K_1\equiv r_3\pmod p .
$$
Indeed $(C-r_2 A)/A\in p^2$, and the loss in replacing $r_2$ by $C/A$ in $J/A-r_2 B/A$ is at most one digit. At $x=p$, (3) shows $\Phi_z(p)$ is a unit. Directly from the two Taylor remainders one has $\Phi_g(p)/\Phi_z(p)\equiv p^2r_2+p^3r_3\bmod p^4$. The original derivative and $\mathcal M_g(e)$ differ by a unit Euler-period factor, as in [R1142](../results/R1142-the-original-fourth-digit-is-a-ramified-elliptic-unit-logarithm.md). This proves (1) and the separate stronger divisibilities when the usual primary group is infinite.
## Nonvanishing and the price of the rational interpolation

Let $n=2M+2\Delta$, let $\Omega\mathcal O_K$ be the complex period lattice and $f=34\sqrt{-3}$ the conductor generator. The six unit lifts $\Omega\epsilon/f$ form the unique nearest pole orbit for the original $g$. Its nonzero weight is denoted by $c$. The same simple-pole expansion as in [the pure fourth subsequence](2026-12-05-nonzero-principal-hankel-minors-of-the-pure-fourth-subsequence.md), now taking every sixth Taylor coefficient, gives
$$
 b_a=c x^a+O((\theta |x|)^a),\qquad x=(f/\Omega)^6,\quad 0<\theta<1 .
$$
In particular $|x|>1$: the shortest period $|\Omega|$ is at most the real period, which is $17^{-1/6}\int_{-1}^\infty (1+X^3)^{-1/2}\,dX<5$. Bound the integral by $2,1,2$ on $[-1,0],[0,1],[1,\infty)$, respectively.

For the auxiliary matrix scale row $a$ by $\Omega^{6a}$ and column $a'$ by $\Omega^{-6a'}$. Its displacement-$d$ entries have generating coefficients
$$
 v_j(d)=(6(d+1))_{\underline{2-j}}\,[u^{6(d+1)}]t_0(u)^6,
 \qquad t_0(u)=t(\Omega u)/\Omega.
$$
The Weierstrass lattice bound in [the four highest columns](2026-12-05-the-four-highest-auxiliary-columns-in-the-original-sixteen-factor-matrix.md) proves $|t_0(u)/u|<2$ on the disc $|u|\le1/8$. Therefore $|v_j(d)/v_j(0)|\le2^7(d+1)^2\,8^{6d}$ for $d\ge1$. With $\rho=(3/(2|f|))^6$ we have $8\cdot3/(2|f|)<1/4$ and
$$
 \sum_{d\ge1}\max_j |v_j(d)/v_j(0)|\rho^d
 \le 2^7\sum_{d\ge1}(d+1)^2\,4^{-6d}<1/2 .
$$
The Neumann series bounds the absolute entries of the inverse scaled triangular matrix by $2\rho^{-(a-a')}$ for $a'\le a$, even with the intervening gaps. The scaled main entries $\Omega^{6a}U_{2,g}(j,a)$ are $O(|f|^{6a})$ at positive positions, and vanish elsewhere. Since $\rho|f|^6=(3/2)^6>1$, the scaled $Y_{2,g}$ entries have the same bound.

All positions below $I$ are at most $M+2\Delta$. For every $a\in I$, the scaled lower contribution in $(VY_{2,g})_a$ is consequently $O(|f|^{6a}(\rho|f|^6)^{-(M-2\Delta)})$, by the geometric series. On undoing the scaling, this is $O(|x|^a(\rho|f|^6)^{-(M-2\Delta)})$. The exact equation $\ell^tY_{2,g}=\boldsymbol1^t(U_{2,g}|_I-V_{I,<I}Y_{2,g}|_{<I})$ now gives
$$
 C\sim\frac{c\,x^n}{(6n)^3(1-x^{-1})}
 \quad\text{as }\Delta\to\infty,\quad M>4\Delta+1 .
$$
Indeed the sum of the main entries on $I$ has this asymptotic by the convergent geometric series in $x^{-1}$, and $M-2\Delta>M/2$ makes the lower contribution exponentially smaller. This proves the asserted nonvanishing of $C$ for the fixed functional in (2). The identity for $\ell^tY_{d,v}$ retains all lower positive positions in the first two bands; none of their contributions is dropped in the rational numbers of the test.

The fixed germs $t^6,z,g$ have Taylor coefficient of order $N$ with rational denominator dividing $D^{N+1}N!$ for a fixed integer $D$. This follows by rescaling the integral Weierstrass parameter at $O$ so the formal functions have integral expansions after a fixed scalar, and rescaling the invariant derivation by a fixed scalar to preserve that ring. The four extra powers $L^{-d-1}$ have a common denominator dividing $\operatorname{lcm}(1,\ldots,O(M))^4$ (with the upper limit replaced by a fixed integer multiple of $M$), of logarithm $O(M)$. In any inverse triangular path contributing to $Y_{d,v}$ at $a>0$, an auxiliary step of length $j'\ge1$ uses order $6(j'+1)\le12j'$. The positive steps sum to $a-a'$ for the starting main position $a'>0$, which uses order $6a'$. Their factorial denominators all divide $(12a)!$ by multinomial divisibility; each inverted diagonal contributes only a factor of $30$ or $6$. Including a step of the final short convolution in $\ell$ preserves the same bound at the terminal $a\le n$. Thus all four scalars $A,B,C,J$ have a common denominator of logarithm $O(M\log M)$. The fixed analytic germs and triangular path bound give archimedean absolute values $\exp(O(M))$ for all these scalars; for the two $z$ columns it suffices to take any exponential majorant for their Taylor coefficients. These estimates give the logarithmic height bound for (2). Even the separate divisibilities $p^2\mid K_0$ and $p\mid K_1$ in the local valuation sense provide at most $O(M)$ in the logarithm over the window by Chebyshev. No strict product-formula budget follows.
## A sharper common denominator from the two formal heights

With $n=2M+2\Delta$, the four rational numbers $A,B,C,J$ of (2) admit a common denominator $\mathscr D_n$ satisfying
$$
 \log\mathscr D_n\le 3n\log n+O(n).
 \tag{9}
$$
In particular their archimedean estimates above give $h(K_0)\le3n\log n+O(n)$ and $h(K_1)\le6n\log n+O(n)$ for the usual logarithmic height of rational numbers.

Here is the local bound accounting for all the displacements in the auxiliary inverse. Exclude a fixed finite set of primes, containing the bad reduction of $E$, denominators of the fixed formal germs and the prime factors of the diagonal coefficients $30,6,1$ of $V$. For a remaining prime $q$, let $Q=q$ if $q$ splits in $\mathbb Q(\sqrt{-3})$ and $Q=q^2$ if it is inert. Choose $\lambda$ in a finite extension of the local field with $v_q(\lambda)=1/(Q-1)$. Then
$$
 t(\lambda w)/(\lambda w)\ \text{and its inverse are integral formal series}.
 \tag{10}
$$
At a split place use the Frobenius generator for the ordinary formal group, with $\pi$-multiplication equal to $Q$-power Frobenius on the special fibre. At an inert prime $q>3$, reduction is supersingular with trace zero, so the square of $q$-Frobenius is $[-q]$ and we use the unramified quadratic CM local field with uniformizer $-q$. In both cases the formal group is a Lubin–Tate group for that uniformizer and is strictly integrally isomorphic to the one with logarithm $l(X)=\sum_{m\ge0}X^{Q^m}/\pi^m$. Indeed the relevant multiplication has linear coefficient $\pi$ and reduces to $X^Q$; the strict isomorphism and this logarithm are Richard Crew, *Local Class Field Theory* (2019), Propositions 6.1.3.1–3, Corollary 6.1.3.4 and Proposition 6.2.1.1. [Crew, pp. 179–186](https://people.clas.ufl.edu/rcrew/files/LCFT.pdf) [The ordinary normalization used here](2026-12-05-a-p-typical-coordinate-for-the-complete-original-test.md)

The series $l(\lambda X)/\lambda$ is integral with linear term $X$, since $(Q^m-1)/(Q-1)\ge m$. Its formal inverse is likewise integral. The strict integral change of parameter gives (10), since both logarithms have derivative one. Every integral formal germ $v(t)$ consequently has coefficient $[w^m]v$ of valuation at least $-\lfloor m/(Q-1)\rfloor$.

For a row of type $j$ the sequence of auxiliary displacements has series
$$
 \sum_{d\ge0} f_j^F(d+1)w^{6d}
       = w^{-4-j}D^{2-j}(t^6).
$$
The right side is $(t/w)^{4+j}$ times an integral series in $t$, since $D$ is an integral derivation on the good formal model and $D^{2-j}(t^6)$ vanishes to order $4+j$. Equation (10) thus proves, for $a'\le a$,
$$
 v_q(V_{a,a'})\ge-\lfloor6(a-a')/(Q-1)\rfloor .
$$
Triangular inversion preserves this same bound. The diagonal entries are units and each product in the recursion has total displacement $a-a'$. The only factors in a main entry in addition to the elliptic Taylor coefficient and integral numerator are powers of $6a+j$ of degree at most four. Thus if $\Lambda_n=\operatorname{lcm}(1,\ldots,6n+2)$, the valuations of all four numbers $\Lambda_n^4 A,\Lambda_n^4 B,\Lambda_n^4 C,\Lambda_n^4 J$ are at least $-\lfloor 6n/(Q-1)\rfloor$. This also accounts for the last convolution in $\ell$, whose displacements add to the same total. At finitely many excluded primes the existing factorial bound costs $O(n)$ in the logarithm. The same is true of $\Lambda_n^4$.

The inert primes contribute $O(n)$, since $\sum_q\log q/(q^2-1)$ converges. At the split primes, the classical Mertens estimate for the progression $1\bmod3$ gives $\sum_{q\le x,\ q\equiv1\bmod3}\log q/(q-1)=\tfrac12\log x+O(1)$. Summing the stated floors up to $6n+1$ proves (9). The two height bounds follow on writing all four scalars with this one denominator; the numerator and denominator defining $K_1$ are quadratic in their four integer numerators. This improves the finite estimate while retaining a logarithmic factor beyond the divisibility furnished across one window.

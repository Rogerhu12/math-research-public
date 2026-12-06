# The geometric fibers and the characteristic-zero elementary divisors of the original relative Amice module

Let $d=137$ or $219$ and fix a sufficiently large split ordinary $p$ with the same frame and orientation as R101. Put $W=W(\overline{\mathbb F}_p)$, $K_0=\operatorname{Frac}W$, $Q=p^k$, $A=W[[w]]$, $R=W[[Y]]$, $1+Y=(1+w)^Q$. This gives the same base subring as $[\pi^k]$, by the unit change $[\bar\pi^{-k}]$. Write $F=P_d,\ \mu=\mu_{P_d}$, and define the actual submodule
$$
    V_k=\sum_{\alpha\in\mathbb Z_p^\times}R\,F((1+w)^\alpha-1)\subset A .
$$
The module $A$ is finite free of rank $Q$ over $R$. The two original rows satisfy these conclusions separately.

1. Over $R[1/p]$ the quotient $A[1/p]/V_k[1/p]$ is supported at $Y=0$.
2. At $Y=0$ let $s_k$ be the largest exponent of $Y$ among the elementary divisors of the quotient over the localized discrete valuation ring $R[1/p]_{(Y)}$. Then
$$
                      4(k+1)\le s_k\le 4k+O_{d,p}(1).                  \tag{1}
$$
The trivial character component has largest exponent exactly $4(k+1)$. No upper bound for the powers of $p$ in representations over $R$ is asserted.

Write $\rho=\pi/\bar\pi=pv,\ v=\bar\pi^{-2}$ and $\epsilon=(p/d)$. The original annulus law is $\mu|_{p\mathbb Z_p}=(\epsilon/\bar\pi)[\rho]_*\mu$. Its unit restriction is nonzero even after reduction modulo $p$, since
$$
 \int_{\mathbb Z_p^\times}x^4\,d\mu
 =(1-\epsilon\rho^4/\bar\pi)\Omega_p^4 F^{(4)}(0)
$$
is a unit. The same is true of $M_{d,\omega^4}(0)$ by reduction mod $p$. Therefore this entire tame Mellin series is a unit of $W[[T]]$. Here $\omega$ is the Teichmüller character. The two fourth derivatives are $32640,-23040$.

### Fibers away from the origin

We can work over a completed algebraic closure of $K_0$. A characteristic-zero closed point of the base corresponds by Weierstrass preparation to some $Y=y$ with $|y|<1$. Pick $t^Q=1+y$. The rows of the specialized generators are indexed by $\xi\in\mu_Q$ and have entries $F(t^\alpha\xi^\alpha-1)$. Suppose a covector $b_\xi$ annihilates all of them.

If $1+y$ is nontorsion, fix an integer $a$ prime to $p$ and put $\alpha=a+Q p^j$. The points $t^a(1+y)^{p^j}$ are distinct and tend to $t^a$. The bounded analytic function $u\mapsto\sum_\xi b_\xi F(u\xi^a-1)$ on $|u-1|<1$ thus vanishes identically. By injectivity of Amice, the measure $(\sum_\xi b_\xi\xi^{a x})\mu(dx)$ is zero. The multiplier is constant on every cell mod $Q$. In each valuation shell $0\le l<k$ some cell carries a nonzero restriction, by the annulus law, and the restriction to the zero cell is nonzero by the same law. Letting $a$ run through units permutes every shell transitively. Hence $\sum_\xi b_\xi\xi^x=0$ on all residue classes modulo $Q$. Finite Fourier inversion gives $b=0$.

If $1+y$ has exact order $p^j$, $j>0$, then $t$ has order $p^m,\ m=k+j$. The points in the fiber correspond to the subgroup $H=1+p^j\mathbb Z/p^m$ in $G=(\mathbb Z/p^m)^\times$. The generating columns are all restrictions to $H$ of translates of the function $g\mapsto F(t^g-1)$ on $G$. A character of $H$ occurs in their span if any extension $\chi$ to $G$ has nonzero Fourier coefficient. Choose its tame part to be $\omega^4$, which is nontrivial for the primes in range. Let its primitive conductor be $p^c$, $c\ge1$, and use the Fourier kernel $\chi^{-1}$. Inserting the actual measure, the elementary Gauss sum over $G$ vanishes off the shell $v_p(x)=m-c$. On that shell it is $p^{m-c}\tau_{t^{p^{m-c}}}(\chi^{-1})\chi(x/p^{m-c})$. The resulting Fourier coefficient is the product of this nonzero Gauss scalar, $(\epsilon\chi(v)/\bar\pi)^{m-c}$, and the value of $M_{d,\omega^4}$ at the wild part of $\chi$. All factors are nonzero. Every character of $H$ occurs and the fiber has full rank. This proves the first assertion.

### The vertical generic point

Over $\bar W=W/pW$ work in $\bar W[[w]]$, a free module of rank $Q$ over $\bar W[[Y]]$ with $Y=w^Q$. Invert $Y$ and let $b$ be any linear functional over $\bar W((Y))$ annihilating the reduced generators. Expand a fixed one as $\sum_{0\le j<Q}(1+w)^j f_j(Y)$. A further dilation $1+Qp^h$ replaces $1+w$ by $(1+w)(1+s_h)$, $s_h=(1+Y)^{p^h}-1$. These distinct nonzero $s_h$ tend to zero for the $Y$-adic norm. For a variable $s$ near zero the same substitution is analytic in $s$, with $f_j$ evaluated at $(1+Y)(1+s)^Q-1$. Applying $b$ therefore gives the zero series. In characteristic $p$, the coefficients in degrees $0\le m<Q$ are exactly
$$
        \sum_j\binom jm\,b((1+w)^j)f_j(Y)=0 .
$$
The matrix of binomial coefficients is unit triangular, so $b((1+w)^j)=0$ whenever $f_j\ne0$. Here $f_j\ne0$ means that the restriction of the reduced measure to that additive cell is nonzero. Some cell in each shell is nonzero modulo $p$, including the zero cell, by the fourth unit moment and the annulus law. Unit dilations permute all cells in each shell. Thus $b=0$ and there is no support at the vertical generic point $(p)$. Together with the preceding characteristic-zero calculation this proves $\operatorname{Supp}_R(A/V_k)\subseteq V(Y)$: a prime containing $p$ is either $(p)$ or $(p,Y)$, and every other closed point after inverting $p$ is covered above. Consequently $Y^{b_k}A\subseteq V_k$ integrally for some finite $b_k$, by Noetherianity. This does not identify $b_k$ with the characteristic-zero exponent.

### All jets at the origin over characteristic zero

Complete the localized base at the origin and extend the coefficient field to contain $\mu_Q$ and the values of the characters of $G_k=(\mathbb Z/Q)^\times$. Write $b=\log(1+Y)$, a uniformizing parameter. The $Q$ sheets have $1+w=\xi\exp(b/Q)$. Let $\Theta=(1+w)d/dw$, and put
$$
 v_{n,a}(\xi)=(\Theta^nF)(\xi^a-1),\quad a\in G_k,\qquad
 E_n=\operatorname{span}\{v_{n,a}:a\in G_k\}.
$$
For integers $\alpha\equiv a\bmod Q$, the coefficient of $b^n$ in the generator on these sheets is $\alpha^n v_{n,a}/(n!Q^n)$. For any fixed truncation, choose enough distinct such integers and invert the ordinary Vandermonde matrix over the coefficient field. This extracts each monomial $b^n v_{n,a}$ modulo the truncation. Finite submodules of the complete free module are closed, giving exactly the submodule generated by $b^nE_n$ at all orders. In particular its largest elementary divisor exponent is the least $n$ for which $\sum_{m\le n}E_m$ spans all sheets.

Finite additive Fourier inversion identifies $E_n$ with the orbit span of the vector of actual cell moments $\int_{x\equiv u\bmod Q}x^n\,d\mu$. For a nontrivial character $\chi$ of $G_k$ of conductor $p^c$, its multiplicity space has one coordinate for each shell $v_p(u)=l,\ 0\le l\le k-c$. Use shell coordinates weighted by $\chi(u/p^l)$, interchanging character names by inversion if needed. Its vector at order $n$ is
$$
   \left(\big(\epsilon\chi(v)\rho^n/\bar\pi\big)^l\right)_{0\le l\le k-c}
      \int_{\mathbb Z_p^\times}\chi(x)x^n\,d\mu(x).                     \tag{2}
$$
For the trivial character take cumulative ball coordinates $\int_{p^l\mathbb Z_p}x^n\,d\mu,\ 0\le l\le k$, an invertible triangular change. The vector there is
$$
        \left((\epsilon\rho^n/\bar\pi)^l\right)_{0\le l\le k}\,
                        \Omega_p^nF^{(n)}(0).                            \tag{3}
$$
These formulas retain the zero cell and the actual unit rotation. The character projection is rank at most one at each order since $E_n$ is generated by one group orbit.

In (3) the orders $n=4,8,\ldots,4(k+1)$ have nonzero scalar by R49's exact dyadic valuation for every positive multiple of four. Other orders give zero, including $n=0$. The bases of the displayed geometric progressions are distinct because $\rho$ has valuation one. Their Vandermonde matrix proves the assertion about the trivial component.

For (2) restrict to the one residue class of $n\bmod4$ such that $\chi(i)i^n=1$. If $\chi=\theta\chi_{\rm wild}$, its scalar is the value of $M_{d,\theta\omega^n}$ at $T=\kappa^n\chi_{\rm wild}(\kappa)-1$. Every tame branch $\eta$ trivial on $i$ is a nonzero series. Indeed choose a positive $r\equiv0\bmod4$ with $\eta=\omega^r$ and evaluate at $\kappa^r-1$. The value is $(1-\epsilon\rho^r/\bar\pi)\Omega_p^r F^{(r)}(0)\ne0$. Weierstrass preparation now gives only finitely many zeros over the open disk for each of the finitely many such branches. The map $(n,\zeta)\mapsto\kappa^n\zeta-1$ on nonnegative integers and wild roots of unity is injective. Thus only $O_{d,p}(1)$ compatible orders have a zero scalar, uniformly in $k$ and $\chi$. There are at least $k-c+1$ other compatible orders below $4k+O_{d,p}(1)$. Their vectors in (2) have distinct bases and span that multiplicity space. This finishes (1). More precisely, for each nontrivial $\chi$ write $n_{\chi,1}<n_{\chi,2}<\cdots$ for the compatible nonnegative weights with nonzero last factor in (2). Its elementary divisors are exactly $Y^{n_{\chi,1}},\ldots,Y^{n_{\chi,k-c+1}}$, including exponent zero for present units. Indeed the rank increases at each new such weight until it reaches $k-c+1$. The trivial character has the complete list $Y^4,Y^8,\ldots,Y^{4(k+1)}$. In particular $s_k-4k$ is eventually constant at fixed $d,p$. To see this, put $r_\chi\in\{0,1,2,3\}$ for the compatible residue and let $z_\chi$ count its missing compatible weights. Only finitely many nontrivial $\chi$ have $z_\chi>0$, by the same finite union of Weierstrass zeros and uniqueness of the tame character once $n$ and the branch are fixed. An unaffected character contributes $r_\chi-4c<4$ to $s_k-4k$. At each of the finitely many affected characters its eventual contribution is $r_\chi-4c+4z_\chi$, and the trivial one contributes $4$.

The exponent in (1) uses $Y$ after inversion of $p$. It places the possible obstruction at the nonreduced origin and counts its characteristic-zero jet order. The denominators of short integral presentations over the vertical prime and at the closed point $(p,Y)$ are different quantities.
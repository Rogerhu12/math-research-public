# R57.447. Ordinary divided powers at every matching weight and extraction of all small moments

Let $p\equiv1\bmod4$ be sufficiently large. Use R441, R443–446, with $L=p-\chi$. Write $n=2s$ for any positive multiple of $p-1$ with $s\equiv0\bmod p-1$. Use the ordinary vector $H_g$ of R443 in degree $n$ and $a=a_p(\theta_K(\psi^{n+1}))$. There is **no upper bound** on $v_p(s)$ or on the weight. We prove an integral assertion in the full binomially divided lattice and apply it to the actual signed periods.

## 1. A primitive lattice argument

For an integral binary polynomial in degree $n$ write
$$
       H_g=\sum_{j=0}^n\binom nj A_{g,j} X^{n-j}Y^j .
$$
The lattice defined by integrality of every $A_{g,j}$ is stable under arbitrary integral matrix substitutions. Indeed the contribution of $A_{g,j}$ to the normalized $i$-th coefficient after substituting $(a'X+b'Y,c'X+d'Y)$ is
$$
   [z^j](a'+c'z)^{n-i}(b'+d'z)^i A_{g,j}.
$$
This follows by expanding $(X+zY)^n$ before and after substitution. For a rank-one substitution $v\mapsto u\ell(v)$ over the residue field the result in this lattice is exactly the divided vector of the pure power $H_g(u)\ell^n$, by the same identity.

At first rescale the full family to be primitive in this lattice on the finite set of frames of R443. All frames are then integral by the transformation rule. In R444 (1) every adjugate reduces to rank one and $a$ is a unit. If all projective evaluations vanished, the right side would vanish even in the divided lattice modulo $p$, contradicting primitivity. Thus the family is primitive also as ordinary polynomials. This proves that the original normalization already gives integral divided coefficients (the two primitive scalings differ by a unit).

The reduced divided vectors are combinations of pure powers by the same equation. Their evaluations have sum zero, since every nonzero linear form to the $n$-th power takes the value 1 on exactly $p$ projective points. As in R444 §1, R443 gives a **common** $\alpha_n^*\in\mathbf F_p^\times$ relating the projective values to $P_g$. For $0\le j<p-1$,
$$
     A_{g,j}\equiv\alpha_n^*
       \frac{[X^{p-1-j}Y^j]P_g}{\binom{p-1}j}\pmod p.                \tag{1}
$$
In fact replace each contributing pure power by the corresponding power of degree $p-1$. Its evaluations are unchanged, so the resulting ordinary polynomial is unique. Its divided coefficient agrees by Fermat, including when the first coordinate is zero because both exponents there are strictly positive. No assumption of injectivity of evaluation in degree $n$ is needed.

## 2. Transverse differences

For $k=Lx,\ |k|\le s$ use exactly R446's $W_{r,k},E_{r,k},P_{r,k},R_k$ with $N=n$. Write $i=s-k$, $m=n/(p-1)$ even. R446 (2) continues to hold by its direct reindexing. All its $E$'s are units: at $|k|<s$ both horizontal corrections have positive valuation if present, and at the split endpoints the same sign argument applies. The R444–445 frames centered by R446 §1 are unchanged.

In the split case the nonhorizontal summands of $C_{b,i}$ in R444 (4) become
$$
            \sum_{h=0}^n(-p)^h\binom ih A_{g_bh_T,h}.
$$
In the inert case $i\equiv-m\bmod L$. R445's nonhorizontal summands become
$$
    U_t\sum_{h=0}^n(p\omega/2)^h
        [z^h](1+z)^{n-i}(1-z)^i A_{g_bh_t,h},\qquad
    U_t=(\bar v_t/\det B)^n t^{-m}\equiv1\bmod p.
$$
Indeed the sign from $(-T)^i$ is positive and the coefficient identity is that of §1. Both formulas give integrality without any loss, even when the central binomial has high valuation. In particular R446 §3 gives the very same constant reductions with $\alpha_n^*$, so $W_{1,k}$ is a unit and $W_{137,k}\equiv0\bmod p$ throughout the range. All ratios are even in $k$ by the normalizer.

Let $\Delta$ be forward difference in $x$ and define
$$
        M_j=\sum_{a'\in G_p}\delta(a')f_p(a') L_p(a')^j\pmod p .
$$
Whenever $1\le j<p-1$ and the consecutive indices $x,\ldots,x+j$ are in range, we have
$$
  \Delta^j W_{r,Lx}\in p^j\mathcal O,\qquad
  \frac{\Delta^j W_{137,Lx}}{p^j}
     \equiv -\alpha_n^*\,\frac{(\chi\omega L)^j}{\binom{p-1}j} M_j
                                                \pmod p.              \tag{2}
$$
Indeed terms with $h>j$ disappear modulo $p^{j+1}$ and terms with $h<j$ have degree less than $j$ in $x$. For $h=j$ the $j$-th difference of the binomial is $(-L)^j$; in the inert case it is $(2L)^j$ for the coefficient polynomial, by expanding
$(1+z)^n(1-2z/(1+z))^i$. Thus the surviving multipliers after dividing by $p^j$ are $L^j$ and $(\omega L)^j$. Apply (1). For $1\le j<p-1$, summing $d^j P_g(d,1)$ over the finite field gives the negative of its $j$-th coefficient by the power sums; constant terms contribute zero. The actual logarithm is $d$ in R444 and $-d$ in R445. This gives the extra $\chi^j$ in (2), since the old row factors and the $U_t$'s reduce to one.

## 3. The ratios and the first nonzero moment

By the discrete product rule for $W_{137,Lx}=W_{1,Lx} R_{Lx}$, induction gives $\Delta^j R_{Lx}\in p^j\mathbf Z_p$ in the same range. More explicitly the term with $u$ differences on the ratio is
$\binom ju (\Delta^{j-u}W_{1,Lx})(\Delta^u R_{L(x+j-u)})$;
the coefficient at $u=j$ is a unit. Since $R_{Lx}\equiv0\bmod p$, if $M_1,\ldots,M_{j-1}$ vanish then all terms with $u<j$ belong to $p^{j+1}\mathcal O$ by the same induction. Consequently
$$
           v_p(\Delta^j R_{Lx})=j
                \quad\Longleftrightarrow\quad M_j\ne0
               \quad\text{if all earlier moments vanish}.
$$
In particular R446 (1) holds at **every** such $s\ge L$, by taking $x=-1,j=2$. Taking $s$ sufficiently large for fixed $p$ allows every $j\le p-2$ on one vector. If $j$ is the first nonzero moment in this range, the order of $T(137,\nu)$ in R441 is exactly $j$: its constant coefficient vanishes exactly, and the lower binomial coefficients vanish modulo $p$ so have valuation at least $p-1>j$ in the cyclotomic uniformizer. By R441 §3 the sum of the two usual residual Sha dimensions is then at most $2j-4$. The existence of the required unbounded set with $j=2$ remains open.

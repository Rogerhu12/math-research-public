# Three classical Rankin--Cohen weights and the full trace at 137

**会话核验：2026-11-30。** 从[全部真实crossing](R1082-exact-transverse-intersections-and-two-eisenstein-convolutions.md)出发。根亲读Young (9.1)–(9.3)，保completed与first-coefficient规范的差别，核partial W137的两因子乘积、V_(4p)原标、全Fricke及权2/4/6三项常数。本文仍属proper的(137/p)=+1子列。

Keep (51)–(52), $q=137$, $\epsilon=\chi_{-8}$, $\chi=\chi_{137}$, and $\alpha=\chi\epsilon$. Let $f=E_1(\chi,\epsilon)$ and $g=E_1(1,\alpha)$ be the weight-one holomorphic Eisenstein series with first coefficient one, of level $8q$ and nebentypus $\alpha$. Their respective positive-index coefficients are $a(n),b(n)$ in (51). Write $V_jh(z)=h(jz)$, $D=(2\pi i)^{-1}d/dz$. For $r=0,1,2$ use the weight-one Rankin--Cohen brackets
$$
 [v,w]_0=vw,\qquad [v,w]_1=vDw-(Dv)w,\qquad
 [v,w]_2=vD^2w-4(Dv)(Dw)+(D^2v)w .
$$
All use determinant-normalized slash and have weight $k_r=2+2r$. Define on level $32p$
$$
 F_r=\operatorname{Tr}_{32pq/32p}[f,V_{4p}g]_r .                 \tag{53}
$$
Here and below the trace is the sum over cosets. The nebentypus of all the products is trivial.

**The exact two orientations.** Partial $W_q$ on level $8q$ interchanges $f,g$ up to scalars, as it interchanges their two local inducing characters at $q$. See Young, *Explicit calculations with Eisenstein series*, (4.1), (4.3), (9.1)–(9.3), [arXiv:1710.03624](https://arxiv.org/pdf/1710.03624). This holds at holomorphic weight one and $s=1/2$: the two orderings of primitive characters have the same completed expansion at this parameter. The scalar product in applying $W_q$ twice is one. In fact the product of the raw factors (9.3) is one here, since $\chi(-1)=\chi(8)=\epsilon(q)=1$; normalizing both first coefficients to one changes the two factors reciprocally. The old map $V_{4p}$ commutes with partial $W_q$ up to $\chi(4p)=1$. Explicitly for $M=4p$ an admissible normalized matrix at level $M8q$ is $(qR,t;M8q u,qv)$ with $R\equiv1\bmod8M,\ t\equiv1\bmod q$. Conjugating by $\mathrm{diag}(M,1)$ gives an admissible partial matrix at level $8q$ except for the upper-right normalization $Mt\bmod q$. Correcting that unit changes the slash by its $\chi$-value, one. The same matrix at level $M8q$ also gives the original action on unraised forms of level $8q$. Rankin--Cohen brackets commute with simultaneous determinant-normalized slash, so the partial transform of $[f,V_{4p}g]_r$ is exactly $[g,V_{4p} f]_r$. The trace formula $\operatorname{Tr}(v)=v+q^{1-k_r/2}U_q(v|W_q)$, with $U_q$ extracting every $q$th coefficient, gives
$$
 F_r=[f,V_{4p}g]_r+q^{-r}U_q[g,V_{4p}f]_r .                    \tag{54}
$$
This trace formula follows by the identity coset and the $q$ upper triangular cosets after $W_q$.

The full Fricke on level $8q$ sends each of the normalized forms to $-i$ times itself. For example their Mellin transforms are the products of the even and odd primitive quadratic Dirichlet $L$-functions of their respective pairs. Each has root number one, the two gamma factors give the weight-one complex gamma factor, and the weight-one Fricke scalar is $i^{-1}$. This includes the constant term at a cusp when one character is trivial, equivalently one may use the completed Fourier and Fricke formulas of Young at $s=1/2$. The full Fricke on level $32pq$ swaps which input carries $V_{4p}$, with inverse square-root scalars that cancel. Interchanging arguments in a bracket contributes $(-1)^r$. The $W_q$ interchange above and the commuting exact-divisor involutions in trivial nebentypus give
$$
                  F_r|W_{32p}=(-1)^{r+1}F_r .                    \tag{55}
$$

Write $c_r(d)=[e^{2\pi i d z}]F_r$. For positive integers $m,n$ with $m+4pn=Y$, put $x=4pn/Y$. Dividing the three bracket coefficients by $Y^r$ gives respectively the polynomials
$$
 P_0=1,\qquad P_1=2x-1,\qquad P_2=6x^2-6x+1 .
$$
The identity $P_2+3P_1+2P_0=6x^2$ holds over $\mathbf Q$. Any term $n=0$ cancels in this combination. The terms $m=0$ can occur only at an index divisible by $p$ and are absent here. Formula (54) now yields, for every $d$ prime to $p$ and in particular $d=\ell^j$,
$$
 96p^2\left(\frac{A_p(qd)}{(qd)^2}+\frac{B_p(d)}{d^2}\right)
          =\frac{c_2(d)}{d^2}+3\frac{c_1(d)}d+2c_0(d).          \tag{56}
$$
In particular (52) is the first digit after division by $p^2$ of the **complete sum** of three integral classical contributions. The level of these forms is $32p$, their weights are $2,4,6$, and the two terms in the crossing formula are the two actual parts of the same trace.

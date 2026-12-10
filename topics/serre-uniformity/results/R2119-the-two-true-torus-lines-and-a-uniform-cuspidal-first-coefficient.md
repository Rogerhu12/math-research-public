# The two true torus lines and a uniform cuspidal first coefficient

**Proved.** Let $p>37$ be inert in $M=\mathbf Q(\zeta_3)$ and let $T=(\mathcal O_M/p)^\times/\mathbf F_p^\times$ be embedded as the actual nonsplit torus in $G=\mathrm{PGL}_2(\mathbf F_p)$. Its order is $n=p+1$. The relative position of this torus and the upper unipotent $U$ can be arbitrary. For each primitive character $\theta$ of $T$ write $R_\theta$ for the finite cuspidal type with parameter $\{\theta,\theta^{-1}\}$. Take $a=0,-2$ or $2$. These are the trivial and the two reciprocal doubled characters needed for the original signed Cardano comparison: the linear rotation has cubic discrepancy $\kappa_b^{-1}$, so a change of two cubic weights requires the doubled exponent. None of these $\theta^a$ equals an excluded parameter.

Fix any $b_1\in\mathbf F_p^\times$, with additive character $U(v)\mapsto e_p(b_1v)$, $e_p(y)=\exp(2\pi i y/p)$. Let $P_{T,a\theta}$ and $P_{U,b_1}$ be the orthogonal projectors in $R_\theta$ to the indicated torus line of weight $\theta^a$ and to this unipotent line, respectively. Every nontrivial additive line has multiplicity one. Write
$$
 H_\theta=\operatorname{tr}(P_{T,a\theta}P_{U,b_1}),\qquad
  pn H_\theta=\sum_{t\in T,\ v\in\mathbf F_p}
       \theta(t)^{-a}e_p(-b_1v)\operatorname{tr}_{R_\theta}(tU(v)).
                                                                    \tag{A}
$$
For each of the three exponents
$$
       \sum_{\substack{\theta\ {\rm primitive}\\
              \theta(\zeta_3)=\zeta_3^{-1}}} H_\theta
       =\frac{\varphi(n)}{2n}+O(2^{\omega(n)}/\sqrt p).             \tag{B}
$$
In particular some member of the required orbit has $H_\theta\ge 1/(2n)$ for all sufficiently large $p$.

## The correlation sum

Every nonsplit torus is conjugate to the following one by an affine upper triangular transformation: send its conjugate fixed points in $\mathbf P^1(\mathbf F_{p^2})$ to $\pm\delta$ with $\delta^2=D$ a nonsquare. This changes the additive frequency by a unit. The torus consists of 1 and $t_x=\left(\begin{smallmatrix}x&D\\1&x\end{smallmatrix}\right)$ for $x\in\mathbf F_p$, identified with $t=(x+\delta)/(x-\delta)$ in the norm-one circle. At $t=1$ the $p$-sum in (A) equals $p$, from the identity character value $p-1$ and the nonidentity unipotent value $-1$. At nontrivial $t$ no product is scalar. The cuspidal character is zero on split regular elements, $-1$ on nontrivial unipotents, and $-\theta(s)-\theta(s^{-1})$ on a nonsplit regular element with two eigenvalue angles $s,s^{-1}$, where the same norm-one realization sends an eigenvalue to its ratio with its conjugate.

**Proved.** Let $K(z)=\sum_\theta\theta(z)$ with the half-primitive range of (B). Then $\sum_{z\in T}|K(z)|\le n2^{\omega(n)}$. In fact Möbius inversion uses only $d\mid\operatorname{rad}(n)$ prime to three. The exponents divisible by $d$ in the specified residue modulo three form a coset of length $n/(3d)$ with annihilator of size $3d$; each coset sum has total absolute value $n$.

For the nonsplit regular terms group by $z=s t^{-a}$, counting both eigenangles. For each $z$ the additive sum over the corresponding $(x,v)$ is $O(\sqrt p)$. To verify this, put $s=z t^a$ and impose
$$
                 (2x+v)^2=(2+s+s^{-1})(x^2-D).                    \tag{C}
$$
When $s\ne\pm1$ this gives exactly the required terms: $s+s^{-1}+2$ is nonzero and $(s-s^{-1})^2$ is a nonsquare in $\mathbf F_p$, forcing the resulting element to be nonsplit regular. For $a=0,\ z\ne\pm1$, this is a smooth conic. The linear function $v$ has simple poles at the two infinite points since $2+z+z^{-1}\ne4$. The Weil bound for a nontrivial additive sum on a rational curve with two simple poles gives $O(\sqrt p)$. When $a=0,z=-1$, the trace-zero condition requires $v=-2x$ and that $-(x^2-D)$ be nonsquare; its additive sum is again $O(\sqrt p)$, e.g. by the mixed quadratic Kummer/additive Weil bound. The double eigenangle here only changes the bound by two. At $a=0,z=1$ there are no regular terms.

For $a=-2$, over the algebraic closure choose $z_0^2=z$. The right side of (C) is $(x^2-D)(z_0t^{-1}+z_0^{-1}t)^2$. The curve is defined over $\mathbf F_p$; its normalization geometrically is the rational conic $w^2=x^2-D$, with
$$
               v=w(z_0t^{-1}+z_0^{-1}t)-2x.
$$
There are genuine simple poles at both points $x=\pm\delta$: $t$ has order $\pm2$ there and $w$ has order one. There are at most two further simple poles at infinity. Thus $v$ is geometrically nonconstant and is not an Artin–Schreier difference. The same Weil bound gives $O(\sqrt p)$ uniformly in $z$ and $b_1$, with at most a constant change for affine singularities, and for values $s=\pm1$ (each attained at most twice here). This also proves the bound for exponent $+2$ if reciprocal conventions are used.

The noncentral unipotents satisfy $v(4x+v)=-4D$. For $a=0$, summing over $v\ne0$ with its unique $x$ gives $-1$ before the character factor $-1$. For $a=\pm2$, each $x$ gives at most two values and the total after the half-primitive sum is $O(\sum_x|K(t_x^{\,2})|)=O(n2^{\omega(n)})$. Combining (C) with the bound for $K$ in (A) proves (B). Only the elementary finite cuspidal character table and the Weil bound for curves of bounded genus and conductor enter here.


## Finite type and bound

Here are details making the character input explicit. The virtual character
$$
        \operatorname{Ind}_U^G e_p - \operatorname{Ind}_T^G\theta
$$
has the stated cuspidal character table: its degree is $(p^2-1)-p(p-1)=p-1$, all nonidentity unipotents are conjugate with centralizer $U$ up to conjugacy, and a nonsplit regular element has two contributing cosets from the normalizer of $T$. This last count includes the torus involution: the centralizer then has order $2n$ and the two eigenangles agree. A split involution is not conjugate to it, by its rational eigenlines. On $U$ the restriction is regular minus trivial; on $T$ it is regular minus $\theta,\theta^{-1}$. Frobenius reciprocity with the two inductions gives squared norm one, so this is a genuine irreducible character and verifies all multiplicities used above.

For the additive estimates one may use the Weil bound for Artin–Schreier sums on curves (E. Bombieri, *On exponential sums in finite fields*, Amer. J. Math. 88 (1966), Theorem 5). The exceptional $z=-1$ sum for $a=0$ can also be seen directly without a mixed-sum estimate: count points on $y^2=-(x^2-D)$ with the phase $e_p(2b_1x)$ and subtract the complete linear sum. On the smooth conic $x$ has two simple poles. Finally $\varphi(n)\ge n/2^{\omega(n)}$ and $2^{\omega(n)}=n^{o(1)}$ show that the average in (B) is $(1+o(1))/n$.

**First coefficient.** If a local coefficient functional $\ell$ satisfies $\ell=\ell P_{U,b_1}$ and $w$ is on the unipotent line with $\ell(w)=1$, then $\ell(P_{T,a\theta}w)=H_\theta$. This follows by putting the rank-one unipotent projector on both sides of the torus projector. It gives a polynomial lower bound for at least one member of the half orbit, for any specified frequency and torus frame. To use this on a global differential one still has to realize the indicated torus line in a rank-zero quotient and check the other local factors.

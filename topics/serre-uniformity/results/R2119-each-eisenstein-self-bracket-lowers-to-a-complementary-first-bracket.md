# An exact identity lowering each Eisenstein self-bracket to a complementary first bracket

Let $p>37$, $K=\overline{\mathbf F}_p$. Work at level one in characteristic $p$ and use the [crystalline correction interpolation](R2119-an-explicit-crystalline-correction-on-the-dual-gross-lattice.md) $f\mapsto g_f$ from $S_{p-1}$ to $S_{p+3}$ defined at framed supersingular points by
$$
                          g_f(x^\varphi)=\beta_x^2 f(x),
       \qquad H=E_{p-1},\quad B=\partial H,\quad \beta_x=B(x).
$$
The notation $\varphi$ acts on the curve and frame alone. Use the scalar-Frobenius frames, so $\beta_x\in\mathbf F_p^\times$. Let $G_j=-B_j/(2j)+\sum_{m\ge1}\sigma_{j-1}(m)q^m$ in even weights $4\le j\le p-3$, with $B_j$ the Bernoulli number. For forms in weights $a,b$ use
$$
     [F,G]_m=\sum_{i=0}^m(-1)^i
                \binom{a+m-1}{m-i}\binom{b+m-1}i
                          \Theta^i F\,\Theta^{m-i}G,\qquad
                                      \Theta=q\,d/dq .
$$

**Theorem (proved).** For every even $r,s\ge4$ with $r+s=p+1$,
$$
            \boxed{\quad
                g_{\,U_p [G_r,G_r]_{s-2}}
                         =-\frac{s+1}{3}\,[G_r,G_s]_1 .\quad}     \tag{1}
$$
The left input before $U_p$ is a cusp form of weight $2p-2$. On this space $U_p$ has image in $S_{p-1}$ on expansions by the decomposition (7) of [the full plus-space test](R2119-testing-the-whole-plus-space-gives-exactly-the-ramified-shimura-obstruction.md). No divisions by Eisenstein constant terms occur.

In particular put $e=(s-2)/2$ and $A_e=[G_r(4\tau),\vartheta]_e$ with $\vartheta=\sum_{b\in\mathbf Z}q^{b^2}$. For the [ramified Shimura map](R2119-a-ramified-shimura-coefficient-obstruction-for-the-inert-first-lift-kernel.md) this gives the individual equality
$$
             g_{\mathcal S(U_p A_e)}
                 =-\frac{s+1}{3}\,
                     \frac{\binom{r+e-1}e}{\binom{r+2e-1}{2e}}
                                               [G_r,G_s]_1 .        \tag{2}
$$
Indeed $\mathcal S(U_p A_e)=U_p\operatorname{Sh}_1(A_e)$ by expansions. Apply H. Xue, [*A Selberg identity for the Shimura lift* (2024), Theorem 1.1, (1.4)](https://londmathsoc.onlinelibrary.wiley.com/doi/full/10.1112/blms.13151) to the normalized Eisenstein eigenform $G_r$ before reduction. The factors in (2) are units.

## 1. A third coefficient for $U_p$

Use $L_v=\partial_v+vB/H$ in weight $v$, raising weight by two and acting by $\Theta$ on expansions as in [the inert trace form theorem](R2119-a-holomorphic-inert-trace-form-for-the-first-lift-direction.md). Work in the Serre coordinate $z$ at a framed supersingular point $x$, putting $\beta=\beta_x$. We have $H=\beta z+O(z^3)$ since $\partial^2 H$ vanishes there. Use the local change of parameter of §4 of that theorem,
$$
          H=\beta y u,\qquad dz=u^2dy,\qquad y=z+O(z^2),\quad u(0)=1.
$$
All the identities below require only relative degree $s+1\le p-2$. Thus one may use the Taylor expansion along $\partial$ through degree $s+2\le p-1$ and integrate $d(-1/y)/dz=\beta^2/H^2$ through the stated relative precision. There is no $z^{-1}$ term, and all required divisors are units. For a form $A$ of weight $v$ write $A^*=u^v A$. Then
$$
       P_j(A)=y^j u^{v+2j}L^j A,\qquad
          [y^a]P_j(A)=(v+a)_j[y^a] A^*,                           \tag{3}
$$
where $(t)_j$ denotes the rising factorial. Indeed $P_{j+1}=(y\,d/dy+v+j)P_j$, preserving the relative precision. This holds also for Laurent expansions.

For $F\in S_{2p-2}$ we claim
$$
                        g_{U_p F}(x)=\beta^{-1}[y^3]F^*.           \tag{4}
$$
Put $R=F/H^2$ of weight zero. By expansions
$$
         \big((U_p F)^\sharp\big)^p
                      =H^p R-H^{p-2}L^{p-1}R ,
$$
where $\sharp$ applies inverse Frobenius on the coefficients. Indeed the operation on the right removes all terms whose index is prime to $p$. Both sides have weight $p(p-1)$ and agree as meromorphic forms. The first term vanishes at $x$. For the second term (3) takes the coefficients $[y^a]R$, $a\ge-2$, and multiplies them by $(a)_{p-1}$. Through degree one the only survivor is $a=1$, with multiplier $-1$. Since $R=\beta^{-2}y^{-2}u^{-2p}F^*$ this yields
$$
                     (U_p F)(x^\varphi)=\beta^{p-4}[y^3]F^* .
$$
Now use interpolation with $x^\varphi$ in place of $x$ and $\beta_{x^\varphi}=\beta_x$ to get (4).

## 2. The two surviving pairs

Take $A=G_r$, $C=G_s$. On expansions and hence as meromorphic forms one has
$$
                    L^{s-1}A=H C-\frac{C^p}{H^{s-1}} .             \tag{5}
$$
In fact $s-1=p-r$, so at an index $m$ prime to $p$,
$$
          m^{s-1}\sigma_{r-1}(m)=\sigma_{s-1}(m)\pmod p,
$$
and both sides of (5) vanish at indices divisible by $p$, including the constant. The weights agree. Multiply by $y^{s-1}u^{r+2s-2}$. This gives
$$
                P_{s-1}(A)=\beta y^s u^p C^*
                                     -\beta^{1-s}u^p C^p .
$$
In degrees $s,s+1<p$ the second term contributes nothing. Since $r+s\equiv1\bmod p$, equation (3) gives
$$
        [y^s]A^*=\frac{\beta C(x)}{(s-1)!},
   \qquad
        [y^{s+1}]A^*=\frac{\beta\,\partial C(x)}{s!}                \tag{6}
$$
if $u'(0)=0$. We may and do take this normalization by choosing the integration constant in $-1/y$ to be zero, since $H=\beta z+O(z^3)$. In particular $[y]A^*=\partial A(x)$ too.

Put $m=s-2$ and $F=[A,A]_m$. In the bracket one may replace $\Theta$ by $L$ by equality of expansions and weights. Since $r+m-1=p-2$ and $m$ is even, we obtain
$$
                 y^m F^*=\sum_{j=0}^{m}(-1)^j(j+1)(m-j+1)
                                             P_j(A)P_{m-j}(A).
$$
We require the coefficient of degree $s+1$ on the right. If a pair of degrees $a,b<s$ were to contribute, (3) would require
$$
                    j\le s-1-a,\qquad m-j\le s-1-b,
$$
since $r+s-1=p$. This is impossible when $a+b=s+1$. Therefore only $(s+1,0),(s,1)$ and their reversals remain.

In the first pair the product of the rising factors is
$$
              (2)_j(1-s)_{m-j}=(-1)^j(s-1)! ,
$$
and in the second it is
$$
              (1)_j(2-s)_{m-j}=(-1)^j(s-2)! .
$$
The reversed pairs give the same sums by $j\leftrightarrow m-j$. Using (6) and $\sum_{j=0}^m(j+1)(m-j+1)=\binom{s+1}3$, we get at $x$
$$
 \begin{aligned}
        [y^3]F^*
          &=2\beta\binom{s+1}3
                    \left(\frac{A\,\partial C}{s}
                                 +\frac{C\,\partial A}{s-1}\right)\\
          &=-\beta\frac{s+1}{3}
                                  (r A\,\partial C-s C\,\partial A).
 \end{aligned}
$$
Now (4) proves (1) on all framed supersingular points. Evaluation is injective on $S_{p+3}$ by the complementary bracket theorem, finishing the proof.

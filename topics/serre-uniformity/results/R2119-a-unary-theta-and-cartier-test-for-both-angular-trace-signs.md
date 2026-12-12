# A single integral weight test for either angular trace sign

Let $p>37$, $K=\overline{\mathbf F}_p$, $h=(p-1)/2$, $\chi=(-1)^h$. Use the Hasse invariant $H$, its Serre derivative $B=\partial H$, the operator $L_v=\partial_v+v B/H$ in weight $v$, and $\Theta=q\,d/dq$ on expansions, as in [the inert trace form theorem](R2119-a-holomorphic-inert-trace-form-for-the-first-lift-direction.md). Put
$$
    Y\in S_{2p+3/2}(\Gamma_0(4);K),\qquad
                         \Theta^hY=\delta Y,\qquad \delta=\pm1.
$$
The last equality is on expansions. For any positive integer $d$ prime to $p$, write
$$
   \epsilon=\left(\frac d p\right),\quad
   \xi_d(a)=\left(\frac d a\right)\quad((a,4d)=1),\qquad
   \vartheta_d=\sum_{s\in\mathbf Z}q^{ds^2},\qquad
   Z_d=\delta U_p\big((\Theta^{h-1}Y)\,\vartheta_d\big).
$$
Here $U_p$ takes the coefficients at multiples of $p$ with no field conjugation. The symbols in the definition of $\xi_d$ are Kronecker symbols.

**Theorem (proved).** One has
$$
      Z_d\in S_{p+1}(\Gamma_0(4d),\xi_d;K)
$$
and at every supersingular point with this tame level,
$$
        \boxed{\quad (Z_d^\sharp)^p=
           2(1+\delta\epsilon\chi) B^{p-2}Y\vartheta_d .\quad}       \tag{1}
$$
Here $\sharp$ applies inverse Frobenius to coefficients. If $\delta=\epsilon\chi$, this gives an injective map from the indicated space of $Y$ to integral weight $p+1$. If $\delta=-\epsilon\chi$, the output is identically zero by support.

In particular, let $X_f$ be the inert trace form of the first lift direction with expansion
$$
        X_f=4\sum_{(-D/p)=-1} D\,t_D(U_f) q^D
$$
in the imprimitive convention of that theorem. Here $\delta=-\chi$. Choose **any** $d>0$ with $(d/p)=-1$. Then
$$
     4\sum_{m\ge1}\left(
          \sum_{ds^2<pm,\ p\nmid s} t_{pm-ds^2}(U_f)\right)q^m
            \in S_{p+1}(\Gamma_0(4d),\xi_d;K)                        \tag{2}
$$
is zero if and only if all those inert CM traces vanish, for every discriminant. In (2) an invalid discriminant has trace zero. Indeed $-(pm-ds^2)$ has the nonsquare class of $d$ modulo $p$ for $p\nmid s$, and $\delta\Theta^{h-1}$ divides a coefficient by its index on this support. For the split form $Y$ from [the split trace form theorem](R2119-a-split-trace-form-and-a-linear-ordinary-discriminant-test.md) one has $\delta=\chi$, and $d=1$ recovers its single weight test.

## 1. The Cartier operator

Set $w=2p+3/2$. The unary theta function $\vartheta_d$ is holomorphic of weight $1/2$ and multiplier that of $\vartheta_1$ times $\xi_d$ on $\Gamma_0(4d)$. This follows from the theta transformation at the matrix with entries $a,db,c/d,e$ for a matrix with entries $a,b,c,e$ of that group, using the ratio of the two quadratic symbols at $e$. There are no zeros off cusps, by the theta eta quotient at $d\tau$ and the assumption $p\nmid 4d$.

With $d\tau$ denoting the Kodaira–Spencer differential in a chosen frame, the following is a differential of character $\xi_d$,
$$
             \omega=\delta\,\frac{(L^{h-1}Y)\vartheta_d}{H^3}d\tau .
                                                                    \tag{3}
$$
Indeed $w+2(h-1)+1/2-3(p-1)=2$. One can work on $\Gamma_1(4d)$ and use the diamond action. The differential is regular at all cusps, since $H$ is a unit there and $L$ preserves cusp vanishing. Its only possible poles are supersingular, of order at most $h+2<p$.

Apply the usual inverse-Frobenius-semilinear Cartier operator $\mathcal C$ on differentials. In local parameter $z$ it takes $\sum a_jz^j dz/z$ to $\sum a_{pj}^{1/p} z^j dz/z$. In particular it preserves regularity and leaves at most simple poles at the supersingular points here. It preserves the diamond character because the latter is quadratic. Multiplication by $H$ therefore gives a holomorphic cusp form of weight $p+1$. In the Tate expansion at infinity this form is precisely $Z_d^\sharp$, as $H$ has expansion one and $L$ acts by $\Theta$. Thus
$$
                 \mathcal C\omega=(Z_d^\sharp/H)d\tau .            \tag{4}
$$
This proves modularity. Equivalently one may take an auxiliary fine tame level and descend by the naturality of Cartier. The Frobenius twist on coefficients preserves the character and level, both defined over $\mathbf F_p$.

## 2. A calculation of the residue

All calculations are local at a framed supersingular point $x$. Put $b=B(x)\ne0$. Use the Taylor parameter $z$ of the Serre field through degree $h+3$, so $d\tau=dz$ to the required orders in this frame. As in §4 of the inert trace form theorem, $H=bz+O(z^3)$ and we can choose $y=z+O(z^2)$ and a unit $u$ such that
$$
                    H=byu,\qquad dz=u^2dy,\qquad u(0)=1
$$
through relative degree $h+1$. Indeed integrate $d(-1/y)/dz=b^2/H^2$. There is no term of degree $-1$ and the needed divisors are units. For a holomorphic form $A$ of weight $v$, write $A^*=u^v A$ and
$$
             P_j(A)=y^j u^{v+2j}L^j A.
$$
The product rule gives
$$
       P_{j+1}(A)=(y\,d/dy+v+j)P_j(A),\qquad
       [y^a]P_j(A)=(v+a)_j[y^a]A^*,                                \tag{5}
$$
where $(t)_j$ denotes the rising factorial. These identities are used only modulo $y^{h+2}$. Fractional powers of $u$ use the square root with constant term one. The factor $y$ in front of differentiation ensures the stated truncation suffices through all steps.

From expansions, as identities of meromorphic forms,
$$
         L^hY=\delta HY,\qquad
         L^h\vartheta_d=\epsilon\left(H\vartheta_d-
                                 \frac{\vartheta_d^{p^2}}{H^h}\right).
                                                                    \tag{6}
$$
For the second equality the series removed is exactly the sum over $p\mid s$, and the weights on both sides are $p-1/2$. In the $P_h$ coordinates the terms with a factor $H$ give $b y^{h+1}u^p A^*$ before the indicated sign. The other term in $P_h(\vartheta_d)$ uses $b^{-h}u^{p/2}\vartheta_d^{p^2}$, constant to the required accuracy. With $Y_0=Y(x)$, $T_0=\vartheta_d(x)$, (5) and (6) now imply
$$
       [y^h]Y^*=0,\qquad
       [y^{h+1}]Y^*=\frac{\delta bY_0}{(h+1)!},\qquad
       [y^{h+1}]\vartheta_d^*=\frac{\epsilon bT_0}{h!}.            \tag{7}
$$
Indeed $w+h\equiv1$, $w+h+1\equiv2$, and $1/2+h+1\equiv1$ modulo $p$.

In (3) the coefficient of $dy$ is
$$
        \delta b^{-3} y^{-h-2} u^{-3p} P_{h-1}(Y)\vartheta_d^* .
$$
The power of $u$ contributes only its constant term. In $P_{h-1}(Y)$ the degrees $1,\ldots,h-1$ have zero rising factor, since $w\equiv h+2$ and each product contains a multiple of $p$. Degree $h$ vanishes by (7). We therefore obtain
$$
 \begin{aligned}
  \operatorname{res}_x\omega
    &=\delta b^{-3}\left((w)_{h-1}Y_0\frac{\epsilon bT_0}{h!}
                 +(w+h+1)_{h-1}\frac{\delta bY_0}{(h+1)!}T_0\right)\\
    &= 2(1+\delta\epsilon\chi)b^{-2}Y_0T_0 .
 \end{aligned}
$$
Here $(w)_{h-1}=-1/(h+1)!$, $(w+h+1)_{h-1}=h!$ and $\chi(h!)^2=-1$ by Wilson's theorem. The residue on the right of (4) is $Z_d^\sharp(x)/b$. Its $p$th power is $\operatorname{res}_x\omega$, proving (1).

## 3. Injectivity

In the matching case $\delta=\epsilon\chi$ the scalar in (1) is four. Both $B$ and $\vartheta_d$ are units at every supersingular point. Every supersingular point at level four admits a lift to level $4d$ as $d$ is prime to $p$. Consequently $Z_d=0$ forces vanishing of $Y$ throughout the supersingular locus at level four, hence $Y=0$ by [the single-weight supersingular injectivity theorem](R2119-one-weight-and-the-exact-supersingular-value-of-the-split-trace-form.md) for either sign. In the other case no pair of indices in the support of $\Theta^{h-1}Y$ and $\vartheta_d$ can sum to a multiple of $p$, giving the asserted zero.

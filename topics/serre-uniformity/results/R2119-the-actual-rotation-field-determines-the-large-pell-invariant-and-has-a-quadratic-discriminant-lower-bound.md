# The actual rotation field determines the large Pell invariant and has a quadratic discriminant lower bound

Use the seven families of [the ramification calculation](R2119-seven-residue-classes-from-the-primes-where-the-three-quadratic-ramification-sets-differ.md), with $s\in\mathbf Z$, $t=4s(4-s^3)$, $J=t^3$, $H=\log|J|$ and $d=\operatorname{sf}((s+1)^2+2)$. The function $\operatorname{sf}$ denotes the positive squarefree kernel. Write $K$ for the actual rotation field, $D=\mathbf Q(\sqrt{J-1728})$ for the binary sign field, and
$$
        F=\mathbf Q(\sqrt{1728-J}),\qquad Z=|5-s^3|.
$$
For a real quadratic field $L$ use the ordinary regulator $R_L$ and a fundamental unit $>1$ in the positive square-root embedding.

**Theorem.** Above an absolute effective bound on $|s|$, the fundamental unit of $F$ is exactly
$$
         \eta=Z^2+1+Z\sqrt{Z^2+2}.
$$
In particular
$$
 R_F=\tfrac12 H-2\log2-\frac4{s^3}+O(|s|^{-6}),\qquad
             |\operatorname{disc}K|\gg\frac{H^2}{\log^2(2+H)}.      \tag{1}
$$
The field $K$ determines $s$ and $J$ uniquely among these large points, even if the exceptional prime is allowed to change. The field $D$ alone also determines them. All size constants here are effective.

More generally, for every integer $s$ giving $J\ne0,1728$, without a sign comparison or an exceptional prime, put $R_d=R_{\mathbf Q(\sqrt d)}$. Then
$$
                  1+H\ll R_F R_d\log(2+R_d).                      \tag{2}
$$
In the bounded-$d$ conclusion the finite list $\{3,6,11\}$ can be replaced by any fixed bound on $d$ if one only asserts the fundamental unit formula and determination by $D$, with effective constants depending on that bound.

## 1. Two norm-minus-two elements

The factorization
$$
      (5-s^3)^2+2=((s+1)^2+2)Q(s),\qquad
      Q(s)=s^2(s-1)^2-6s+9
$$
and the identity
$$
      1728-J=64(s-1)^2(s^2+s+1)^2((s+1)^2+2)Q(s)
$$
show that $F=\mathbf Q(\sqrt{Z^2+2})$. Neither $Z^2+2$ nor $(s+1)^2+2$ is a square, by factoring the difference of squares. For an integer $b\ge0$, set
$$
        U(b)=(b+\sqrt{b^2+2})^2/2
                 =b^2+1+b\sqrt{b^2+2}.
$$
This is an integral unit of norm one. Let $x=|s+1|$. For large $|s|$, write $\eta=U(Z)=\varepsilon_F^m$ and $U(x)=\varepsilon_d^j$, with positive integer $m,j$ and the two ordinary fundamental units. The asymptotic $\log U(b)=\log2+2\log b+O(b^{-2})$ yields
$$
 \begin{aligned}
  mR_F&=\log2+6\log|s|+2\log|1-5/s^3|+O(|s|^{-6}),\\
  jR_d&=\log2+2\log|s|+2\log|1+1/s|+O(|s|^{-2}),\\
  H&=6\log2+12\log|s|+3\log|1-4/s^3|.
 \end{aligned}                                                     \tag{3}
$$
Consequently
$$
       0<|mR_F-3jR_d+2\log2|\ll \exp(-H/12).
$$
Exact equality to zero would make $4$ an algebraic unit.

Use the refined logarithmic form estimate of [Matveev](https://doi.org/10.1070/IM2000v064n06ABEH000314), in the formulation of [Bugeaud, $B'$, Theorem 1.1, (1.4)](https://arxiv.org/pdf/2209.00275#page=2). For logarithms of $\alpha_i$ with integer coefficients $b_i$ and $b_n\ne0$, the parameter in that estimate is
$$
 B''=\max\big\{3,\max_i |b_i|h^*(\alpha_i)/h^*(\alpha_n)\big\},
                  \qquad h^*(a)=\max\{1,h(a)\}.
$$
Take the arguments $2,\varepsilon_d,\varepsilon_F$ in this order. Their joint field has degree at most four. A real quadratic fundamental unit has height half its regulator, bounded below by an absolute positive constant. By (3), $B''\ll 3+H/R_F$. The lower bound for the logarithm of the nonzero form in absolute value is therefore $-C R_dR_F\log(3+H/R_F)$ with effective $C$. Hence
$$
            H/R_F\ll R_d\log(3+H/R_F).
$$
Monotonicity of $y/\log(3+y)$ gives (2), absorbing bounded $s$. In particular for bounded $d$, $m$ is effectively bounded, by (3).

## 2. Eliminating all proper powers

Write $a=\operatorname{sf}(Z^2+2)$. For $Z$ odd we have $a\equiv3\bmod8$, and for $Z$ even we have $a\equiv2\bmod4$. Thus $\mathcal O_F=\mathbf Z[\sqrt a]$. If $2\mid m$ then
$$
      \sqrt2=(Z+\sqrt{Z^2+2})/\varepsilon_F^{m/2}
$$
lies in $F$, so $F=\mathbf Q(\sqrt2)$. By (2) this gives only effectively bounded $H$ for bounded $d$.

Suppose an odd prime $\ell$ divides $m$. There are only effectively many possibilities for this prime. Let $\xi=\varepsilon_F^{m/\ell}$ and
$$
     \beta=(Z+\sqrt{Z^2+2})\xi^{-(\ell-1)/2}.
$$
Since $\xi^\ell=\eta$ has norm one and $\ell$ is odd, $\xi$ has norm one. Thus $\beta$ is integral of norm $-2$, with $\beta^2/2=\xi>1$. Writing its rational coordinate as $z\in\mathbf Z$ gives $\beta=z+\sqrt{z^2+2}$. Recovering $Z+\sqrt{Z^2+2}=\beta^\ell/2^{(\ell-1)/2}$ gives
$$
    Z=P_\ell(z),\qquad
    P_\ell(X)=
    \frac{(X+\sqrt{X^2+2})^\ell+(X-\sqrt{X^2+2})^\ell}
         {2^{(\ell+1)/2}}\in\mathbf Q[X].
$$
This has degree $\ell$ and the polynomials $5\pm P_\ell(X)$ have no multiple roots. Indeed put $X=(v-2/v)/2$ with $v\ne0$. Then
$$
 P_\ell(X)=\frac{v^\ell-2^\ell v^{-\ell}}{2^{(\ell+1)/2}} .
$$
Any critical point of $P_\ell$ would make the derivative in $v$ vanish, forcing $v^{2\ell}=-2^\ell$, where the square of the value of $P_\ell$ is $-2$.

The equation $s^3=5\pm P_\ell(z)$ has effectively bounded integral solutions for every such $\ell$. Apply [Bérczes–Evertse–Győry, *Effective results for hyper- and superelliptic equations over number fields*, Theorem 2.1](https://arxiv.org/pdf/1301.7168#page=4) over $\mathbf Q$ with just the infinite place, exponent three and the denominator cleared on both sides. The polynomial has degree at least three and simple roots as just proved. This excludes all proper powers above an effective bound. Now $m=1$, and subtracting half the third line of (3) from the first proves the expansion in (1).

## 3. Discriminant and uniqueness

In the seven rows $[D]=[K]$ for $d=3,11$, while $[D]=2[K]$ for $d=6$, in square-class notation. These alternatives are distinguished by the ramification of $K$ at two. In fact $[K]=[-3hQ(s)]$ with $h=1,1,33$ for $d=3,6,11$, respectively. For $d=3,11$ the equation $(s+1)^2+2=dw^2$ forces $s$ even, and $Q(s)\equiv1\bmod4$. For $d=6$ it forces $s$ odd and $Q(s)\equiv3\bmod4$. Thus $K$ is ramified at two exactly when $d=6$.

It follows that $K$ determines $F$, and their absolute discriminants are comparable. By Dirichlet's class number formula and $L(1,\chi)\ll\log(2+|\operatorname{disc}F|)$ for the quadratic character of $F$,
$$
        H\ll R_F\ll\sqrt{|\operatorname{disc}K|}
                         \log(2+|\operatorname{disc}K|).
$$
Splitting at $|\operatorname{disc}K|=H^2$ gives the discriminant bound in (1). Finally $F$ determines its fundamental unit, and $U(Z)$ is strictly increasing for $Z\ge0$. Two different integers $s_1,s_2$ with the same $Z$ must satisfy $s_1^3+s_2^3=10$. The integer $s_1+s_2$ is nonzero, and $s_1^2-s_1s_2+s_2^2\ge(s_1^2+s_2^2)/2$, so both are bounded. This proves the uniqueness statements.

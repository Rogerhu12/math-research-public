# A square of the binary unit is impossible at fixed negative binary sign

Let $E/\mathbf Q$ be non-CM with integral invariant $J$, and let $p>37$ be an actual nonsplit-normalizer prime with rotation field $K$. Use the imaginary binary sign field $D=\mathbf Q(\sqrt{J-1728})=\mathbf Q(\sqrt{-d})$, with $d>0$ squarefree. Suppose that
$$
                  J=-64(a-3)(a+1)^3,\qquad a\in\mathbf Z.            \tag{1}
$$
No condition at four or three is imposed in addition to (1). In particular this includes the index-two row of [the integral binary unit theorem](R2119-at-most-four-as-the-exponent-of-an-integral-binary-unit-at-large-height.md).

**Theorem.** Uniformly in the binary sign, for sufficiently large $p$ one must have
$$
             d\gg
             \begin{cases}
             p^{1/2}/(\log p)^6 & p\equiv1\bmod4,\\
             p^{1/3}/(\log p)^4 & p\equiv3\bmod4 .
             \end{cases}                                            \tag{A}
$$
For each fixed $d$, (1) is impossible for all sufficiently large $p$. In particular on the second aligned integral family, with the binary field hypotheses of that unit theorem, the binary unit is either fundamental or the cube of a fundamental unit at sufficiently large $p$, by [the index-four exclusion](R2119-the-fourth-power-of-the-fundamental-binary-unit-is-excluded-on-both-aligned-integral-families.md).

More precisely write $H=\log|J|$ and let $R(L)$ denote the ordinary regulator of a real quadratic field $L$. Define $L_p$ by
$$
 L_p=\begin{cases}
      \mathbf Q(\sqrt p) & p\equiv1\bmod4,\\
      \mathbf Q(\sqrt{-p\Delta_K}) & p\equiv3\bmod4,
     \end{cases}
$$
where $\Delta_K$ is the fundamental discriminant. We prove an upper bound uniform even for changing signs,
$$
            H\ll p R(L_p)R(\mathbf Q(\sqrt d))\log p\log(p(2+H)).   \tag{2}
$$

## 1. A single-level unit and its leading coefficient

Use the construction of [the mixed Siegel unit bound, §§1–2](R2119-a-polynomial-upper-bound-for-all-seven-original-pell-neighbourhoods-by-mixed-siegel-units.md), this time **only at $p$**. Identify $E[p]$ with $\mathbf F_{p^2}$ using the actual nonsplit Cartan, write $Q$ for its norm form and $\chi$ for the Legendre symbol at $p$. For $0\ne v\in E[p]$ write $u_v$ for the Siegel function of the torsion vector to the power $12p$, and form
$$
                           U=\prod_{v\ne0}u_v^{\chi(Q(v))}.
$$
The same transformation law as there gives $\sigma(U)=U^{\chi(\det\sigma)\chi_K(\sigma)^e}$, with $e=0$ for $p\equiv1\bmod4$ and $e=1$ otherwise. Here the determinant is on $E[p]$, and $\chi_K$ is the quadratic character of $K$. This gives exactly the field $L_p$ by the Weil pairing, since $K$ is imaginary and unramified at $p$. In particular $p$ ramifies in $L_p$. By the integrality statements for $u_v$ and $(1-\zeta_p)^{12p}u_v^{-1}$ used there, $U$ is a unit away from $p$. The nontrivial conjugation in $L_p$ takes $U$ to its inverse and fixes the unique prime above $p$. Thus $U$ is a unit there as well.

For clarity, in the period coordinates $v=(a'\tau+b')/p$ let $\eta=\chi(Q(0,1))$. Summation of the weights over $b'$ gives $\eta(p\mathbf1_{p\mid a'}-1)$, so the $q$-order is $\eta(p^2-1)$ by the Bernoulli sum in the mixed bound. All $a'=0$ terms have the same weight $\eta$, giving leading absolute coefficient $\Phi_p(1)^{12p\eta}=p^{12p\eta}$. The same product error estimate as there, for $H\ge Cp\log p$ with an absolute large $C$, now gives an integer $m$ with
$$
     \big|mR(L_p)-(p^2-1)H+12p\log p\big|\ll p^3 e^{-H/p},         \tag{3}
$$
by taking $mR(L_p)=-\eta\log|U|$.

## 2. The second unit

Put $x=a+2$. The identity
$$
 J-1728=-64(a-2)^2(x^2+2)
$$
gives $x^2+2=dy^2$ with $y$ a positive integer. Thus $d\ne1$ by the difference of two squares. Our size range allows $x\ne0$. The number
$$
                 (|x|+y\sqrt d)^2/2=x^2+1+|x|y\sqrt d
$$
is a norm-one unit greater than one. With $R_d=R(\mathbf Q(\sqrt d))$ its logarithm equals $kR_d$ for a positive integer $k$. Thus $|x|=(X-X^{-1})/\sqrt2$ with $X=\exp(kR_d/2)$. Substitution into $J=-64(x-5)(x-1)^3$ gives uniformly
$$
                      H=2kR_d+4\log2+O(e^{-H/4}).
$$
In particular (3) yields
$$
 0<\left|mR(L_p)-(p^2-1)(2kR_d+4\log2)+12p\log p\right|
                                       \ll p^3 e^{-H/p}.
$$
The strict inequality follows by exponentiation and a valuation above $p$. Both fundamental units have zero valuation there, and $2$ is a unit there too. This argument also works if the two real fields coincide.

The logarithms are in the sense of real logarithms of positive algebraic numbers in a compositum of degree at most four. Their heights are $R(L_p)/2,R_d/2,\log2,\log p$, and the integer coefficients are $O(p^2(1+H))$ by the formulas just proved and the absolute lower bound for real quadratic regulators. The Baker–Wüstholz lower bound used in §4 of the mixed result proves (2) on comparing logarithms. The remaining range $H<Cp\log p$ is absorbed by increasing the implicit constant.

## 3. Uniform growth of the binary sign

Every prime $q>3$ ramified in $K$ ramifies in $D$. Indeed $q\ne p$ and by potential good reduction an inertia element outside the Cartan has determinant one and trace zero, so its square is minus one. This holds on the good special fiber by faithful reduction of its automorphism action on $E[p]$. Such an automorphism acts nontrivially on $E[2]$, since $(I+2X)^2=I\bmod4$. It acts as a transposition, its square acting trivially there. This is also the ramification argument in [the seven-row calculation, §1](R2119-seven-residue-classes-from-the-primes-where-the-three-quadratic-ramification-sets-differ.md). Therefore $|\Delta_K|\ll d$ and at fixed $d$ there are only finitely many possible $K$.

Put $D_K=|\Delta_K|$ and $e=0,1$ according as $p\equiv1,3\bmod4$. We may assume $d\le p$, since otherwise (A) holds already. The quadratic class number formula as in §4 of the mixed bound gives
$$
 R(L_p)\ll\sqrt{p D_K^e}\log p,\qquad R_d\ll\sqrt d\log p .
$$
By (2), first $H\ll p^4$ by monotonicity of $H/\log(p(2+H))$ at large $H$, and then
$$
                   H\ll p^{3/2}\sqrt{d D_K^e}\,(\log p)^4.
$$
On the other hand [R2065, (2)](R2065-periods-for-varying-original-cartan-fields-and-two-division-sign-exclusions.md) gives $1+H\gg p^2/(\sqrt{D_K}\log^2(2D_K))$ by integrality. Combining these two bounds gives
$$
               d D_K^{1+e}\gg p/(\log p)^{12}.
$$
Using $D_K\ll d$ proves (A), and in particular the fixed-sign conclusion.

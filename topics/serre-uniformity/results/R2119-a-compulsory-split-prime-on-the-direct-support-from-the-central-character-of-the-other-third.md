# A compulsory split prime on the direct support from the central character of the other third

Use the hypotheses of [the fixed sextic unit calculation](R2119-a-fixed-sextic-unit-and-cancellation-of-the-cm-contribution-on-the-odd-pure-cubic-unit-line.md). The integral actual B2 point has sufficiently large $p>37$, $3\parallel p+1$,
$$
   J=6912c^3D,\quad D=1-c^3,\quad c\in\mathbf Z\ \text{odd},
   \qquad m\in\{\pm1\},\quad m=(p+1)/3\bmod3 .
$$
Take the same opposite product $L$, and write
$$
    \mathcal D=\{q\nmid6pL:\ 3\nmid v_qD,\ q\equiv1\bmod3\}.
$$
In the fixed sextic field put $\chi_p(b_p)=\omega^{a_p}$ for the unique root $b_p$ of $b_p^3=2\bmod p$. Thus $a_p\in\mathbf F_3$ is computable from $p$ alone. For $x$ a unit at the split direct primes use
$$
               [x]_{\mathcal D}\in
               \prod_{q\in\mathcal D}\mathbf F_q^\times/
                                              \mathbf F_q^{\times3}.
$$

**Theorem.** If $3\mid c$ and $a_p\ne-m$, then
$$
             [3]_{\mathcal D}\notin
                         \langle[2]_{\mathcal D},[p]_{\mathcal D}\rangle .
                                                                    \tag{1}
$$
In particular some split direct prime has $3$ noncubic. If there is just one split direct prime, both $2$ and $p$ must be cubes there.

More precisely let $Q_m$ be the other actual formal third on $E_\xi:y^2=x^3+\xi^2$ with $[\xi]=[\xi_m]$ and put $P_\xi=(0,\xi)$. Its three-Kummer class is represented by a unique additive character $\psi:G_{\mathbf Q}\to\mathbf F_3$ times $P_\xi$, with convention $gW-W$ for $3W=Q_m$. This character has conductor dividing $\prod_{q\in\mathcal D}q$ and
$$
     \psi(\operatorname{Frob}_2)=\psi(\operatorname{Frob}_p)=0,\qquad
     \psi(\operatorname{Frob}_3)=
      \begin{cases}
         -a_p-m & 3\mid c,\\
         0 & c\equiv1\bmod3 .
      \end{cases}                                                   \tag{2}
$$
Frobenius is arithmetic.

## 1. Ramification and the local triples

By [the forced orientation](R2119-the-forced-ternary-orientation-on-the-odd-pure-cubic-unit-line.md), (1) and (4), the projected class of $Q_m$ is zero and
$$
                         [2\xi]=[D]-[L]-m[p]                        \tag{3}
$$
in additive cube classes. In particular $v_2(2\xi)=1\bmod3$ by §1 there. Use
$$
              0\longrightarrow\langle P_\xi\rangle
                  \longrightarrow E_\xi[3]\longrightarrow\mu_3
                  \longrightarrow0 .
$$
The projection of the Kummer class to $H^1(\mu_3)$ is zero by isogeny descent, since $y(Q_m)-\xi$ represents the square of the projected class at a nonexceptional point. The origin gives zero directly and the nonzero points of the indicated line are excluded by their projected classes at two. Exactness gives the character, with uniqueness since $\mu_3(\mathbf Q)=1$. This injectivity holds locally at $2,3,p$ as well. See also [the central character calculation](R2119-opposite-central-characters-and-simultaneous-local-triples-in-deep-b2.md), §1.

At every $q\nmid6p$ with $3\mid v_q(2\xi)$ the twist has good reduction after rational local scaling. Its three-Kummer class is unramified by the finite étale division map. Inertia acts trivially on the entire three-torsion here, so $\psi$ is unramified. A rational cubic character cannot ramify at a prime $q\equiv2\bmod3$ by tame inertia and Frobenius conjugation. Thus (3) leaves only $\mathcal D$ outside three.

At two the compact local group modulo triples has size three, since it has an open pro-two subgroup and exactly three rational points killed by three. The point $P_\xi$ has nonzero projected class $[2\xi]$ by its valuation. Hence the zero projection of $Q_m$ gives a local triple, proving $\psi|_{G_{\mathbf Q_2}}=0$.

At $p$ the reduction of $Q_m$ on $A:y^2=x^3+1$ is $O$. Indeed by [the ordered binary lift](R2119-both-individual-descent-classes-from-the-ordered-binary-cover-of-the-actual-b2-blocks.md), §4, its coefficient at $(0,1)$ is $-k+m^2\eta$, and $k=\eta=-m$ by the forced orientation. In the formal group on $A$ it has a unique formal third since $p\ne3$. The formal subgroup is stable under the twisted action, which changes Galois action by automorphisms multiplying the abscissa by cube roots of unity. Thus the third descends to $E_\xi(\mathbf Q_p)$. This proves triviality of $\psi$ at $p$ even if $p\mid D$.

## 2. The complementary projection at the two CM centers

Write $T=-x/y$ on $A$ and $v=v_3d$ with $d=4c^3D$. The scaled logarithm $F(w)$ in §§3–4 of the fixed sextic unit calculation has integral coefficients, $v_3w=v/3$, and the scale factor $g$ satisfies $v_3(g-1)=v-1$. For $Q_m$ the opposite Fourier weight in (5) there gives
$$
            g\log_A Q_m=\frac13\sum_{\ell=0}^2
                          \omega^{(1+e)\ell}F(\omega^\ell w),
           \qquad
           e=\begin{cases}-1 & 3\mid c,\\1 & c\equiv1\bmod3.\end{cases}
$$
At $c\equiv1\bmod3$ only degrees one modulo three occur. The linear term has valuation strictly greater than $v/3$ at the point, by the same cancellation in [the improved formal estimate](R2119-unshifted-thirds-and-a-nonprincipal-dyadic-prime-at-every-positive-b2-depth.md), §1. In detail the unscaled block differs from its center at depth $>v/3$, while scaling changes the logarithm at depth $>v-1\ge v/3$ as $v\ge2$. All terms from degree two on already have depth $>v/3$. Hence $v_3T(Q_m)>v/3$. A finite valuation here is in $v/3+\mathbf Z$ by (3), since $3\nmid c$ and $3\nmid Lp$. Thus the depth is greater than one. Dividing the formal logarithm by three gives a unique formal third by integrality of the logarithm and inverse. It descends as before, proving $\psi|_{G_{\mathbf Q_3}}=0$ in this case.

Now let $3\mid c$. Only degrees zero modulo three occur. Here $v\ge3$, $D\equiv1\bmod9$, and $[L]_3=0$ by the forced orientation. By (3) and $[p]_3=m[2]_3$ we have $[\xi]_3=[2]_3$. Take a representative with $v_3\xi=0$ and write $z=-x/y$ on $E_\xi$. Then $T(Q_m)=\sqrt[3]\xi\,z(Q_m)$ has integral valuation at least one by formality, allowing infinity at the origin.

The negative binary center at $Y=-1$ is the negative of the positive one on $A$, up to an abscissa multiplier in $\mu_3$. Indeed a transposition of binary labels negates every transported signed ordinate and leaves the three-necklace unchanged. The two geometric equianharmonic sources may be identified by an isomorphism, preserving the CM Cartan and its cube orbits. The choices of block and necklace affect the positive center only by powers of $[\omega]$ as shown in the fixed sextic unit calculation. The nonconstant selected terms have valuation at least $v$, so the positive center too has depth at least one, and
$$
              \operatorname{res}\big(T(Q_m)/3\big)=-\mathfrak r_p .
$$
The rational descent and calibration of §5 of that calculation apply to this positive center. They use only its depth, its prescribed sign and the CM cube orbits. In the present case one can see (6) there directly after reversing the binary order. The order-three automorphism cycling the negative-center labels by $+1$ cycles the positive-center labels by $-1$. Relabel the blocks by $j\mapsto-j$ as well. Then the positive-center automorphism $[\omega]$ moves them by $+m$, and the relation for $e=-1$ above at the center gives $S_j^0=[\omega^{mj}]S_0^0$. Thus the same computation gives
$$
                    m a_p=2+m\mathfrak r_p,\qquad
                    \mathfrak r_p=a_p+m .                         \tag{4}
$$

## 3. A direct calculation of the unramified value at three

Keep $3\mid c$ and the three-adic unit representative of $\xi$. The reduction is $y^2=(x+1)^3$ with additive coordinate
$$
                          r=(x+1)/y
$$
on its smooth part, zero at $O$. In particular $r(P_\xi)=1/\bar\xi$.

For an integral point $W=(x,y)$ reducing to a finite smooth point over an unramified extension, $3W$ is formal. Its parameter satisfies
$$
                         z(3W)/3\equiv-x/y=r^3-r\pmod3.            \tag{5}
$$
For detail use $b=\xi^2$ and the division polynomials
$$
       \Psi_2=2y,\quad\Psi_3=3x(x^3+4b),\quad
       \Psi_4=4y(x^6+20bx^3-8b^2),\quad
       \Psi_5=\Psi_4\Psi_2^3-\Psi_3^3 .
$$
Modulo three $\Psi_4=y^5$, $\Psi_5=-y^8$, so $\Phi_3=x\Psi_3^2-\Psi_2\Psi_4$ reduces to $y^6$ and $\Omega_3=(\Psi_5\Psi_2^2-\Psi_4^2)/(4y)$ reduces to $y^9$. In $z(3W)=-\Psi_3\Phi_3/\Omega_3$ the denominator is a unit, giving (5), also at a point killed by three. At $O$ the asserted difference is zero.

Choose $r$ solving $r^3-r=\overline{z(Q_m)/3}$ over a finite residue extension. Lift it to a smooth point $W_0$ over the corresponding unramified field, taking the origin if $r=0$. By (5), $Q_m-3W_0$ has depth at least two and is a formal triple there. Adding the formal third gives $W$ with $3W=Q_m$ and the same reduction as $W_0$. Thus inertia fixes $W$. Its difference under arithmetic Frobenius is a three-torsion point over an unramified field, necessarily on the line of $P_\xi$, since $\mu_3$ has no nonidentity unramified point at three. The same holds for every Galois element, so local injectivity identifies the resulting character with $\psi$. Its Frobenius difference in the additive coordinate is $r^3-r$. We have proved
$$
      \psi(\operatorname{Frob}_3)
           =\overline{\xi z(Q_m)/3}
           =\operatorname{res}\big(T(Q_m)/3\big)
           =-a_p-m .
$$
The middle equality uses $\operatorname{res}((\sqrt[3]\xi)^2)=1$. This proves (2).

Finally Kronecker–Weber expresses $\psi$ as a sum of local Dirichlet characters at the primes in $\mathcal D$. Each factors modulo its prime since the order divides three and all those primes differ from three. Thus $\psi$ on unramified positive rational integers gives a linear functional on the residue vector space in (1). Its values at $2,p$ vanish and its value at $3$ is nonzero under the indicated hypothesis. This proves (1). If the direct split support is empty the character is zero, hence $Q_m$ is a rational triple by the Kummer sequence. The argument imposes no restriction on the number of inert direct primes.

# Positive-sign detection at the prescribed auxiliary primes

Use the notation of [the one-line rational cusp theorem](R2119-both-rational-cusp-signs-and-the-old-new-intersection-at-every-prime.md), including $A$, $D_+$ and $m_+$. Let $E/\mathbf Q$ be an actual non-CM exceptional curve at $p>37$, let $r>37$ be a different prime and let $M=\mathbf Q(\mathbf P(E[r]))$. Write
$$
       h=\gcd(e,r+1)_{(6)'},\qquad
       H=\frac{h}{\gcd(h,\log_a r)},\qquad e=(p-1)/2.
$$
Let $P_A$ run through the original points on $Y_r$ over $M$. In the $r$-new quotient take the free good-Hecke span of the classes
$$
                      (1+w_r)\pi[P_A-P_B]
$$
and restrict its integral good-Hecke action to the rational support of exact level $rp^2$.

**Theorem (proved).** This integral image has a quotient $\mathbf Z/H$ with $T_q\mapsto q+1$ for $q\nmid rp$. On the prescribed primes
$$
         r\equiv-1\bmod p-1,\qquad r\bmod p
                          \text{ generates }\mathbf F_p^\times ,
$$
one has $H=e_{(6)'}$. At these primes [the theorem for simultaneous inertia and rotation orders](R2119-all-pairs-of-rotation-and-inertia-characters-at-prescribed-levels.md) holds also on this **positive** sign, with the same pairs, levels and bounds as on the negative sign. Thus the sum of the bounds from the two signs is valid. There is no full-image or integrality hypothesis.

We give the evaluation used in the proof, then a separate prime-level exclusion which does not use a negative Atkin–Lehner relation.

## 1. Kummer valuation on the positive sign

Put $D_h=(m_+/h)D_+$. By (3) of the one-line cusp theorem, $D_h$ lies in $A^\vee(\mathbf Q)$, has order $h$, and satisfies $T_q D_h=(q+1)D_h$ and $w_rD_h=D_h$. For $w\mid p$ in $M$ use the homomorphism
$$
  \theta_w:A(M)\longrightarrow\mathbf Z/h,\qquad
         R\longmapsto v_w(t_{D_h,h}(R))\bmod h
$$
where $t$ pairs the dual point with the Kummer class of $R$. The valuation is integer-normalized. The good Hecke correspondences on $Y_r$ are self-transpose, because dual isogenies compose to a scalar preserving all markings. The same holds for $w_r$. Thus $\theta_w T_q=(q+1)\theta_w$ and $\theta_w w_r=\theta_w$.

For an integral augmentation $z$ on the original lines, functoriality for $\pi$ and Kummer compatibility under $h\mid m_+$ give
$$
       t_{D_h,h}(\pi[z])=T_0(z)\bmod M^{\times h}.
$$
This is exactly (8) of the one-line theorem since $\alpha_*z=0$. In particular [the unconditional local-power formula](R2119-unconditional-line-kummer-classes-with-exact-local-powers-and-ray-relations.md) at $p$ gives
$$
       \theta_w(\pi[z])= -\frac{6 e_w}{f_w}
                      \log_a N_{k_w/\mathbf F_p}\overline{u(z)}\bmod h.
$$
This local computation works unchanged for $r>p$, as all the $r$-isogenies are prime to $p$. For $Z_A=(r+1)P_A-\sum_B P_B$ the unit is $u_r(A)^{r+1}/r^{12}$. Since $h\mid r+1$, we have
$$
             \theta_w((1+w_r)\pi[Z_A])
                         =144e_w\log_a r\bmod h .                  \tag{1}
$$
The ramification index $e_w$ divides two or three and $h$ is prime to six. Thus the order in (1) is exactly $H$.

Let $G=\operatorname{Gal}(M/\mathbf Q)$. The [arbitrary-image torsion argument](R2119-exponential-exact-level-eisenstein-quotients-for-every-moving-auxiliary-prime.md) applies to $\theta_w$. For clarity, $G$ is transitive and has abelianization of exponent at most two in either possible projective image. If $x$ is torsion in the image of $J(M)$ in $A(M)$ and $g\in G$, let $a_0\bmod h$ be a compatible cyclotomic unit on $M\cap\mathbf Q(\mu_h)$. Every $a_0v^2$ for a unit $v\bmod h$ is compatible as well. At good primes omitting the order of $x$, the Chebotarev and Eichler–Shimura argument in §1 of the arbitrary-image proof gives
$$
       (1+a_0)\theta_w(x)=\theta_w(gx)+a_0\theta_w(g^{-1}x)
$$
and the analogous identity for $a_0v^2$. Their difference kills $(v^2-1)\theta_w((g^{-1}-1)x)$. Taking $v=2$ shows $\theta_w(gx)=\theta_w(x)$ since $3$ is a unit. In particular the map
$$
                   x\longmapsto (\theta_w((g-1)x))_{g\in G}
$$
descends to the free group and intertwines every good $T_q$ with $q+1$.

If $W$ is the span before taking the free group of the indicated positive-sign differences, $2W\subset I_GW$, with $I_G$ the augmentation ideal of $\mathbf Z[G]$. Indeed $W$ is the image of $I_G$ based at one line, and $I_G/I_G^2$ is killed by two. Thus (1) gives exponent divisible by $H$ for the displayed free map. Applying any integral good-Hecke relation to that map shows the degree evaluation factors through the free integral image modulo $H$.

## 2. Prime-level exclusion on the positive sign

Let $s\ge5$ divide $h$, so that $r\equiv-1\bmod s$ and $s\nmid rp$. There is no normalized weight-two cuspidal newform $f$ of level $r$ with trivial character, $w_r=+1$, and $a_q(f)\equiv q+1$ at a place over $s$ for every $q\nmid rp$.

Indeed the omitted prime $p$ can be restored by continuity and Chebotarev in the residual representation of $f$ unramified at $p$, as in [the proof removing auxiliary old systems](R2119-uniform-old-system-loss-for-the-actual-moving-auxiliary-prime.md). The hypothesis already includes $q=s$. We have $a_r(f)=-1\equiv r\bmod s$. Thus multiplicativity and the Hecke recursion at every prime give the congruence of Fourier series
$$
                  24 f(\tau)\equiv E_2(r\tau)-E_2(\tau),
        \qquad E_2(\tau)=1-24\sum_{n\ge1}\sigma_1(n)q^n .          \tag{2}
$$
Indeed at $n=r^k d$ with $r\nmid d$ the coefficient after division by $24$ on the right is $r^k\sigma_1(d)$. The combination $E_2(\tau)-rE_2(r\tau)$ is holomorphic modular of weight two and level $r$, for example by logarithmic differentiation of the discriminant ratio. Therefore
$$
            g=\frac{24r f+E_2(\tau)-r E_2(r\tau)}{1-r}
$$
is a weight-two modular form whose Fourier expansion reduces to that of $E_2$.

Here is a weight-two obstruction, included to avoid needing any assertion about the whole positive-sign Eisenstein ideal. Use normalized Eisenstein series $B=E_{s-1}$ of level one. Its expansion is $1\bmod s$ by the von Staudt–Clausen denominator formula. The level-one form
$$
         F=E_2 B-\frac{12}{s-1}\,q\frac{dB}{dq}
$$
is holomorphic of weight $s+1$ by the modular derivative formula, with $s$-integral expansion reducing to $E_2$. Hence in residue characteristic $s$ the $q$-expansion principle gives
$$
                            B g=F
$$
on the compactified modular stack of level $\Gamma_0(r)$. We use the usual good-reduction integral modular forms here. In detail the level is prime to $s$, the stack is smooth with geometrically connected fibres, and the forms with integral expansion at infinity are integral at this place. Equivalently one may clear a minimal power of the local uniformizer and use injectivity of expansion on the special fibre to see no power is needed. The Katz $q$-expansion principle or this argument after adding a tame full level gives the same identity.

The rational weight-two form $F/B$ of level one in characteristic $s$ now has holomorphic pullback to level $\Gamma_0(r)$. A pole would remain a pole under the finite surjective map, so this form is holomorphic already at level one. This argument is for the Hodge line bundle on the stacks, and one can test orders on smooth local charts. But in characteristic $s\ge5$ the ring of holomorphic level-one forms is the polynomial ring in $c_4,c_6$ of weights $4,6$, from the short Weierstrass presentation of the compactified stack. There is no weight-two form and $F/B$ has constant term one. This contradiction proves the exclusion.

## 3. Exact level and the simultaneous eigenvalues

In the $r$-new quotient, the nonsplit-torus permutation identity and level calculation of the auxiliary old-system argument leave only levels $r$ and $rp^2$. On the positive sign, §2 excludes level $r$ after localization at each degree ideal $(s,T_q-q-1)$ for $s\mid H$. Indeed a characteristic-zero factor at this localization gives a congruent form at a prime of its coefficient field by integrality. The finite Hecke algebra is torsion-free, so localization cannot have a nonzero element vanishing on all its surviving characteristic-zero factors. The degree quotient of §1 therefore factors through the exact-level image modulo each $s^{v_s(H)}$. This gives the asserted map modulo $H$.

Finally take the prescribed primes and let $s\ge5$ divide $e$, $a_s=v_s(e)$, $m_s=s^{a_s}$ and $b_s=s^{v_s(r+1)}$. Project $\theta_w$ to $\mathbf Z/m_s$. If $c$ cycles the lines and
$$
              X=(1+w_r)\pi[P_{cA}-P_A],
$$
then $\sum_{i=0}^r i c^i X=(1+w_r)\pi[Z_A]$ and its evaluation is a unit by (1). The evaluation is constant under $c$ on torsion by §1. These are exactly the two inputs to (2)–(3) of the simultaneous rotation and inertia theorem. Its argument in $(\mathbf Z/m_s)[Y]/(Y^{b_s}-1)$ thus applies without change. The localization has exact level by §2 above. The inertia polynomial argument there uses the nonsplit-normalizer condition at $p$ and exponent two of $p$ in the conductor, independently of the sign at $r$. Thus all simultaneous pairs
$$
          (\zeta+\zeta^{-1},\xi),\qquad
               \zeta\in\mu_{m_s}\setminus\{1\},\quad
               \xi\in\mu_{b_s}\setminus\{1\}
$$
occur on this positive sign. The two signs are disjoint over characteristic zero. Summing the two bounds gives rank at least $\sum_{s\mid e,\ s\ge5}(m_s-1)(b_s-1)$ on their direct sum.

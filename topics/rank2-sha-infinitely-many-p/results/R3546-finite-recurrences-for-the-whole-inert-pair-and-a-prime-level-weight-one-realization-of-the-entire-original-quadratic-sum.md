# R3546 — Finite recurrences for the whole inert pair and a prime-level weight-one realization of the entire original quadratic sum

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-finite-recurrences-for-the-whole-inert-pair-and-a-prime-level-weight-one-realization-of-the-entire-original-quadratic-sum.md)。以下保留全部证明正文。

# Finite recurrences for the whole inert pair and a prime-level weight-one realization of the entire original quadratic sum

Use $\eta=\chi_{-8}$, $\chi=(\cdot/41)$, $\delta=\eta\chi$, and $\Theta_0=E_{1,\delta}$, $\Theta_\gamma=E_{\eta,\chi}$. Write $V_v f(z)=f(vz)$ and $a_n(U_v f)=a_{vn}(f)$. Two independent conclusions concern the [entire mixed inert-prime formula](../notes/2026-12-14-a-second-weight-one-product-removes-the-bernoulli-term-and-all-but-two-distinct-inert-primes-from-the-original-quadratic-symbol.md).

First, for each fixed pair the complete series of all its odd powers satisfies an exact finite recurrence at both primes. Its mixed finite difference is the first unfiltered coefficient of the [fixed theta trace](../notes/2026-12-14-a-fixed-inert-pair-has-an-unfiltered-theta-coefficient-of-every-residue-on-the-original-two-point-division-branch.md). Second, after inserting all the genuine angular marks, two weight-one forms of level $328q$ with fixed nebentypus realize the whole sum. This yields an actual holomorphic weight-two form mod $M$ at level $64q$, with positive $W_q$ sign, whose $q$-th coefficient is $-C_2/2$. Here $C_2$ denotes the full native quadratic coefficient in the normalization of the mixed formula, and $M=p^a$.

## The complete pair, including arbitrarily high odd powers

Superscript $+$ on a Fourier series means its positive terms only. For $v$ inert in $\mathbf Q(\sqrt{-82})$ and $i=0,\gamma$ define the formal, locally finite series
$$
              D_{v,i}=\sum_{h\ge0}V_{v^{2h+1}}\Theta_i^+ .
$$
For two distinct inert primes $r,s>41$, let $L f(z)=f(4z+1/2)$ and set
$$
 \begin{split}
 B_{r,s}={}&D_{r,0}\,LD_{s,0}+D_{s,0}\,LD_{r,0}\\
 &+\chi(rs)U_{41}
        (D_{r,\gamma}\,LD_{s,\gamma}+D_{s,\gamma}\,LD_{r,\gamma}).
 \end{split}
$$
For a prime $q$ as in the mixed formula its fixed unordered pair contributes $-2a_q(B_{r,s})j(r)j(s)$. Write $\Delta_v=U_v^2-1$. There are identities of the entire positive Fourier series
$$
 \Delta_r^2 B_{r,s}=\Delta_s^2 B_{r,s}=0,\qquad
                     \Delta_r\Delta_s B_{r,s}=P^+_{r,s}.           \tag{1}
$$
Here $P^+_{r,s}$ means the same four products defining $B_{r,s}$ with each $D_{v,i}$ replaced by $V_v\Theta_i^+$. The plus is applied to each factor before multiplication. At indices prime to $41rs$ its coefficients agree with those of the actual fixed first-power trace $P$ in the preceding note, whenever the index and its $41$ multiple are prime to $rs$. In particular, if $b_n=a_n(B_{r,s})$, then for every $i,j\ge0$,
$$
 b_{r^{2i}s^{2j}n}
  =b_n+i(b_{r^2 n}-b_n)+j(b_{s^2 n}-b_n)+ij\,a_n(P^+_{r,s}).    \tag{2}
$$
Thus the primitive variation of the fixed first-power trace previously proved on the original branch is a variation of the mixed finite difference of four **complete** odd-power coefficients at one and the same marked auxiliary prime.

For the proof, inertness gives $U_r\Theta_i^+=V_r\Theta_i^+$: the two local inducing characters at $r$ are opposite and their squares are one. The operators at distinct primes commute on the relevant dilations, and both $U_r,V_r$ commute with $L$ for odd $r$. For instance the index $4m$ of a dilated term has sign $(-1)^m$, preserved when $m$ is multiplied by an odd prime. Therefore $U_rD_{s,i}=V_rD_{s,i}$ for $s\ne r$. For any series $f,g$ one has $U_r((V_r f)g)=f\,U_r g$. Writing $D_{r,i}=V_r(\Theta_i^++V_rD_{r,i})$ gives
$$
 U_r(D_{r,i}\,LD_{s,i})=\Theta_i^+\,V_r LD_{s,i}+V_r(D_{r,i}\,LD_{s,i}).
$$
Applying $U_r$ once more yields
$\Delta_r(D_{r,i}\,LD_{s,i})=(V_r\Theta_i^+)LD_{s,i}$.
Another application of $\Delta_r$ kills this term. For the opposite order, use the identical argument with the forced $V_r$ inside $L$; the result replaces $D_{r,i}$ by $V_r\Theta_i^+$ there also. All operators in question commute with $U_{41}$. This proves (1); the binomial expansion gives (2). The free single differences and the initial value $b_n$ are not determined by the mixed difference alone.

## Two finite weight-one forms at exponent one of the auxiliary prime

Take $\delta(q)=1$ and the angular condition $j(\ell)=0$ at primes $\ell\le41$, with $M=p^a\mid q-1$, $p>3$, $p\nmid41q$. Use the tautological character $\Psi$ of the cyclic quotient. For either pair
$$
        (\alpha,\beta)=(1,\delta)\ \text{or}\ (\eta,\chi)
$$
put $u=\alpha(q)=\beta(q)$. Form the group-ring difference
$$
 \mathcal L_{\alpha,\beta}=E_{\alpha,\beta\Psi}-E_{\alpha\Psi,\beta} .
$$
At a nontrivial complex angular character these are the actual primitive weight-one forms of level $328q$, both with nebentypus $\delta\Psi$. At the trivial character the variable carrying the unit indicator of $q$ gives the singly depleted form $(1-uV_q)E_{\alpha,\beta}$ on either side. The entire difference therefore has augmentation zero. Define $K_{\alpha,\beta}$ as half its linear coefficient in the angular parameter modulo $M$. Then it has weight one, level $328q$ and **fixed** nebentypus $\delta$: the extra term arising when differentiating the nebentypus multiplies zero. Write $K_0,K_\gamma$ respectively.

These assertions can equivalently be made using integral $q$-expansion lattices. The character evaluations of the two group-ring series are genuine holomorphic forms, including the singly depleted trivial-character specialization. Their Fourier coefficients are integral at $p$, their possible constants are $p$-integral Bernoulli sums, and all character evaluations satisfy the same group-ring transformation law. On $\Gamma_1(328q)$ Fourier inversion first puts every coefficient form in the characteristic-zero space; its displayed group coefficients are integral without dividing by the order of the quotient. The $q$-expansion lattice then supplies reduction at $p$, since the level is prime to $p$. The diamond transformation law on the augmentation-zero difference gives the asserted fixed character on its first jet.

For $(m,q)=1$ we have
$$
      a_m(K_{\alpha,\beta})
       =\tfrac12\sum_{ab=m}\alpha(a)\beta(b)(j(b)-j(a)),\qquad
      a_{q^v m}(K_{\alpha,\beta})=u^v a_m(K_{\alpha,\beta}).        \tag{3}
$$
Indeed in either of the two forms every $q$-factor is put on the sole unramified inducing variable. In particular $U_q K_{\alpha,\beta}=uK_{\alpha,\beta}$ on positive terms. On constants this remains true: $u=-1$ can occur only in the genus row, whose constant is zero. Every positive coefficient with index $\le41$ vanishes by the angular marking. Constants have not been set to zero by hand.

Put
$$
                     S_q=\operatorname{Tr}_{41}(K_0(z)K_0(4z+1/2)).
$$
This is a holomorphic modular form modulo $M$ of level dividing $64q$ and trivial character. For example $4z+1/2$ can be treated by translations on level divisible by $64$; here on $K_0$ it is also the difference of two ordinary dilations, since (3) gives $a_{2m}(K_0)=a_m(K_0)$, and the constant agrees. Then
$$
      S_q|W_q=S_q,\qquad a_1(S_q)=0,\qquad
       C_2=-2a_q(S_q)=-2a_1(\operatorname{Tr}_q S_q).              \tag{4}
$$
The group-ring construction only claims modularity in the indicated residue characteristic after taking a derivative.

To verify the $41$-trace, at a nontrivial angular character the primitive single-factor $41$ switch sends $E_{1,\delta\psi}$ to a scalar times $E_{\chi,\eta\psi}$, and $E_{\psi,\delta}$ to the same scalar times $E_{\chi\psi,\eta}$. In fact the angular parts of those scalars are $\overline{\psi}(a)$ and $\psi(d)$ with $41ad=1\bmod q$; they agree since $\psi(41)=1$. Weight-one symmetry interchanges the two inducing characters, so the difference is minus the analogous genus difference. After taking the linear coefficient the scalar is its augmentation; the extra derivative multiplies zero. Its square is one by the quadratic Gauss formula at $41$. The dilation by $4$ or $8$ contributes no additional multiplier since $\chi(2)=\psi(2)=1$. Consequently
$$
         a_q(S_q)=a_q(K_0\,LK_0)+a_{41q}(K_\gamma\,LK_\gamma).
$$
At either index, the positive-positive products in (3) are the two distinct inert first derivatives counted in the mixed formula. More explicitly the only supported positive indices have exactly one inert prime to odd exponent after removing $2,41,q$; at such an index prime to $q$, the coefficient of $K_0$ is $-w(m)(e+1)j(r)/2$, and that of $K_\gamma$ has the extra factor $-\chi(m^\flat)$. All other angular contributions at $2,41$ vanish by the markings. These identities also follow by differentiating the two elementary local Euler sums of that formula. In a representation with both indices divisible by $q$, (3) reduces both to indices at most $41$ and their coefficients vanish. The possible constant multiplies $a_q(K_0)$ or $a_{41q}(K_\gamma)$, both zero by (3); the other positive index cannot be zero when the target total is odd. This proves $C_2=-2a_q(S_q)$ without losing any odd-power level. The same small-coefficient argument gives $a_1(S_q)=0$.

For the sign, use $w_q=\left(\begin{smallmatrix}qa&b\\qN'c&qd\end{smallmatrix}\right)$ with $qad-N'bc=1$, at the appropriate prime-to-$q$ level. At a nontrivial $\psi$, the primitive switch of $E_{\alpha,\beta\psi}$ to $E_{\alpha\psi^{-1},\beta}$ has scalar
$$
 c_\psi=\alpha(d)\beta(a)\overline\psi(-b)\tau(\psi)/\sqrt q .
$$
The switch of $E_{\alpha\psi,\beta}$ in the other direction has the same scalar. Indeed $w_q^2/q$ has lower-right entry $-1\bmod q$ and $qd^2\bmod N'$; the nebentype gives $\delta(q)=1$. The reverse scalar thus follows from $\tau(\psi)\tau(\overline\psi)=q$, since $\psi$ is even. Hence the difference maps to $-c_\psi$ times the inverted-character difference. Both sides still vanish at trivial specialization. The group-ring Gauss sum $\sum_{x\in\mathbf F_q^\times}\Psi(x)e(x/q)$ has augmentation $-1$, and inversion negates the first jet. It follows that each $K_{\alpha,\beta}$ has multiplier $-\alpha(d)\beta(a)/\sqrt q$ modulo $M$ in the scalar extension containing the chosen square root. Changing the prime-to-$q$ dilation by a factor of $2$ does not affect this first jet because $j(2)=0$. The product multiplier is $1/q=1\bmod M$; its sign descends to the original coefficient ring. The weight-two trace formula now gives the last equality of (4).

## The fixed real-analytic completion

There is also a single characteristic-zero weight-one real-analytic form for each of the two pairs, at level $328$ without $q$. It keeps all the logarithms before the choice of angular marking. Use Young's completed Eisenstein series in weight $1$ and set
$$
 \mathcal H_{\alpha,\beta}(z)=
   (4\pi y)^{-1/2}\,\partial_s E^*_{\alpha,\beta}(z,s)\big|_{s=1/2}.
$$
The inducing characters here are real and primitive. By Young, Propositions 4.1–4.2, the series is regular at $1/2$ and modular with the usual holomorphic-weight transformation after the factor $y^{-1/2}$. Its full expansion has positive coefficients
$$
       h^+(m)=\sum_{ab=m}\alpha(a)\beta(b)\log(b/a),
$$
negative terms
$$
 \beta(-1)\sum_{m>0} a_m(\Theta_i)\,
                   \Gamma(0,4\pi m y)\,e(-mz)
$$
and the genuine constant $(4\pi y)^{-1/2}\partial_s e^*_{\alpha,\beta}(y,s)|_{1/2}$ in the notation of Young (4.1). The genus row has zero constant; the trivial-first-character row contains its logarithmic constant. Indeed the positive Whittaker function is even in $s-1/2$ before its elementary prefactor, so differentiation only differentiates the divisor sum. At a negative index the gamma ratio is $s-1/2$, and $W_{-1/2,0}(x)=x^{1/2}e^{x/2}\Gamma(0,x)$ yields the displayed term. [Young, *Explicit calculations with Eisenstein series*, §4](https://arxiv.org/abs/1710.03624)

In each individual positive coefficient the prime-log expression belongs to the free integral span of $\log\ell$. Replacing each $\log\ell$ by its discrete logarithm $j(\ell)$ gives twice (3) on indices prime to $q$. At $q$-divisible indices use the finite formula (3) itself. The product calculation uses these two replacements separately before multiplication and assumes no linear independence of products of real logarithms. The familiar appearance of a unique odd inert prime in such Fourier derivatives is already present in Gross–Zagier and in incoherent Eisenstein work; the modular completion here is the explicit elementary Dirichlet-character family. [Gross–Zagier, §IV.5–6](https://wstein.org/papers/bib/Gross-Zagier_Heegner_points_and_derivatives_of_Lseries.pdf) [Kudla–Rapoport–Yang](https://arxiv.org/abs/math/9808143)

There is a useful distinction between the finite formula and archimedean holomorphic projection. For a single negative mode of size $m>0$ multiplied by a positive mode of size $N+m$, the weight-two projection integral of its incomplete gamma factor is
$$
 4\pi N\int_0^\infty e^{-4\pi Ny}\Gamma(0,4\pi m y)\,dy
                    =\log\big((N+m)/m\big).
$$
This follows by inserting $\Gamma(0,x)=\int_1^\infty e^{-xt}dt/t$ in this one convergent integral. If $q\mid N$ and $q\nmid m$ the rational argument is $1\bmod q$. Modes divisible by $q$, including a constant, may be removed on the real side by $f(z)\mapsto f(z)-q^{-1}\sum_{v\bmod q}f(z+v/q)$ before forming a product. This operation removes both signs of frequency. The deleted positive-positive terms have zero finite angular contribution at $N=q,41q$ by the preceding small-index calculation. The observation about the logarithm is termwise: an infinite regularized sum of real logarithms has no automatic reduction by $j$. Formula (4) supplies the finite modular realization independently of any interchange with an archimedean sum.

Equations (1)–(2) control the full tower on the marked pair. Equation (4) keeps all pairs on a level with a single auxiliary factor $q$. Neither identifies the initial prime coefficient of an individual complete tower from its mixed difference, or proves that the remaining full trace is nonzero for infinitely many study primes.

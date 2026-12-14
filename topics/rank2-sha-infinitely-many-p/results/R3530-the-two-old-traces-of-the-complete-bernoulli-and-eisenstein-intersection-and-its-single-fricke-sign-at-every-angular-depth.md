# R3530 — The two old traces of the complete Bernoulli and Eisenstein intersection and its single Fricke sign at every angular depth

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-the-two-old-traces-of-the-complete-bernoulli-and-eisenstein-intersection-and-its-single-fricke-sign-at-every-angular-depth.md)。以下保留全部证明正文。

# The two old traces of the complete Bernoulli and Eisenstein intersection and its single Fricke sign at every angular depth

Let $k$ be the normalized newform of $X_0(32)$, let $\chi=(\cdot/41)$ and $\eta=\chi_{-8}$, and take a prime $q>41$. Let $\Psi$ be the tautological character of an odd $p$-power quotient $G$ of $\mathbf F_q^\times$, with $p>3$ and $p\nmid 41q$. Write $D=\mathcal A\cdot e\in R=\mathbf Z_p[G]$ for the oriented old elliptic intersection of the [three-coefficient formula](../notes/2026-12-14-the-complete-old-tame-intersection-as-one-bernoulli-row-and-three-coefficients-of-products-of-weight-one-divisor-series.md). This detects the complete native symbol of $k\otimes\chi$, including its original quadratic angular coefficient, up to the fixed normalization and translation there. Write
$$
 K=\eta(41q)\chi(8)^{-1}\Psi(8)^{-1},\qquad
 u=\eta(q),\qquad d=q+1+u a_q(k).
$$

We construct an explicit cuspidal product at level $32\cdot41q$ and denote its unnormalized $41$-trace by $H$ at level $32q$. Let $W=W_q$ there, with the slash convention interchanging $k$ and $qk(qz)$. The two unnormalized $q$-traces are
$$
      \operatorname{Tr}H=\frac{D}{2K}\,k,\qquad
      \operatorname{Tr}(WH)=u\,\frac{D}{2K}\,k.                    \tag{1}
$$
In particular, writing $h_m=a_m(H)$ and $w_m=a_m(WH)$ gives, for every $m\ge1$,
$$
 h_m+w_{qm}=a_m(k)\frac D{2K},\qquad
 w_m+h_{qm}=u\,a_m(k)\frac D{2K}.                                \tag{2}
$$
This gives one unconditional relation between the two increasing coefficients even when $a_m(k)\ne0$. If $a_m(k)=0$, both increasing coefficients are determined by the small ones. This applies for example to every even $m$ and to $m$ having a prime $3\bmod4$ to odd multiplicity, by the CM of $k$. At $m=1$, both $h_1,w_1$ require only indices $1,41$ and the Bernoulli value described below. The two free increasing entries obey
$$
            h_q-u w_q=u h_1-w_1.                                  \tag{3}
$$

The orthogonal projection of $H$ on the entire $32$-old space of level $32q$, in the ordered rational basis $(k,qk(qz))$, has coordinates
$$
              \frac{D}{2K d}\,(1,u).                              \tag{4}
$$
The corresponding coordinates for $WH$ are $u$ times (4). The two traces in (1) are integral at $p$. Formula (4) takes place after inverting $d$. It identifies precisely which denominator must be retained when an old congruence occurs.

## The holomorphic product and its boundary

In the following constructions one may first specialize $\Psi$ at a group character $\psi$. Write $\xi=\chi\psi$, $\xi_{41}=\chi$ and $\xi_q=\psi$, keeping the zero convention at multiples of $q$ even at the trivial specialization. Use weight-one Eisenstein series $E_{\alpha,\beta}$ with positive coefficients $\sum_{ab=n}\alpha(a)\beta(b)$ and first coefficient one. For primitive characters of coprime conductors the constant is $L(0,\lambda)/2$ if one character is trivial and the other is $\lambda$, and zero if both are nontrivial. A principal unit indicator at $q$ on the $\alpha$ variable of a primitive series is implemented by $1-\alpha(q)V_q$, where $V_q f(z)=f(qz)$ and here $\alpha$ means the underlying primitive character. The same rule applies to the other variable.

For $S\subset\{41,q\}$ put
$$
 \alpha_S=\prod_{\ell\notin S}\xi_\ell^{-1},\quad
 \beta_S=\eta\prod_{\ell\in S}\xi_\ell,\quad
 \mu_S=\eta\prod_{\ell\notin S}\xi_\ell,\quad
 \nu_S=\prod_{\ell\in S}\xi_\ell^{-1}.
$$
Set $F_S=E_{\alpha_S,\beta_S}(4z)E_{\mu_S,\nu_S}(z)$, and let $F=F_{\{41,q\}}$. Define $H=\operatorname{Tr}_{41}F$, the ordinary sum of coset translates. On nontrivial $\psi$ all of the displayed characters are primitive as characters of their actual conductors. The product $F$ is cuspidal. In detail, at a cusp of denominator $c$ the constant of $E_{1,\eta\xi}(4z)$ is supported either on $32\cdot41q\mid c$, or on $v_2(c)\le2$ and $\gcd(c,41q)=1$. Indeed the denominator at the cusp $4a/c$ is $c/(4,c)$. For the second factor $E_{\eta,\xi^{-1}}(z)$ the two possibilities are $c$ odd with $41q\mid c$, or $8\mid c$ with $\gcd(c,41q)=1$. The supports are disjoint. These are the two orientations in the primitive weight-one constant term formula. The same proof using only 2 and 41 gives cuspidality after $q$-depletion at $\psi=1$, since replacing the argument by $qz$ in either factor preserves both those cusp data. See Dasgupta–Kakde, *On constant terms of Eisenstein series*, Theorem 4.5(2) and Remark 4.6. [Primary source](https://services.math.duke.edu/~dasgupta/papers/Eisenstein.pdf)

Write $K_S=\eta(\prod_{\ell\in S}\ell)\prod_{\ell\notin S}\xi_\ell(32)^{-1}\prod_{\ell\in S}\xi_\ell(8)^{-1}$. The complete geometric formula of the cited note reads
$$
               D=2\sum_S K_S a_{41q/\prod_{\ell\in S}\ell}(F_S). \tag{5}
$$
Here the passage from positive to complete series has used exactly the boundary of the intersection. At $S=\{41,q\}$ the coefficient at $1$ adds $L(0,\eta\xi)/2$, so $2K$ times the added term is the Bernoulli contribution since $L(0,\eta\xi)=-\sum_{b\bmod328q}^{*}\eta(b)\xi(b) B_1(b/(328q))$ and $\eta$ is odd. At $S=\varnothing$ the possible constant of the second factor multiplies an odd-index coefficient of a series in $Q^4$, which is zero. At a proper singleton there is no contribution. In the trivial specialization the constant arising from depleting a trivial variable is killed by $1-V_q$; depleting the nontrivial variable gives exactly the imprimitive Euler factor at $0$. Thus (5) includes all four coefficients, including the formerly zero positive coefficient at index one.

## The two partial Fricke operators

For $\psi\ne1$, if $\ell\in S$, the exact trivial-nebentype slash action on the product is
$$
 F_S|W_\ell=\eta(\ell)\xi_\ell(4)^{-1} F_{S\setminus\{\ell\}}
            =\frac{K_{S\setminus\{\ell\}}}{K_S}F_{S\setminus\{\ell\}}.
                                                                    \tag{6}
$$
To fix its normalization write $N=\ell N'=32\cdot41q$ and choose
$w=\left(\begin{smallmatrix}\ell a&b\\ \ell N'c&\ell d'\end{smallmatrix}\right)$, $\ell ad'-N'bc=1$. In a factor $E_{\alpha,\beta}(\delta z)$, with $\delta=4$ or $1$, write $\beta=\beta_0\beta_\ell$ and $B_0=\operatorname{cond}\beta_0$. In the normalized lattice series the summands have denominator $\ell B_0\delta m z+n$, weights $\alpha(m)\bar\beta(n)$, and normalization proportional to $\ell B_0/\tau(\bar\beta)$. After slashing, use the integral determinant-one change
$$
 m'=\ell a m+(N'/(B_0\delta))cn,\qquad n'=B_0\delta b m+d'n .
$$
Here $\operatorname{cond}\alpha$ divides $N'/(B_0\delta)$. The new pair is $(\alpha\bar\beta_\ell,\beta_0)$. Factoring the Gauss sum over the two coprime conductors gives the multiplier
$$
   \sqrt\ell\,\alpha(d')\,\bar\beta_0(a)\,
           \bar\beta_\ell(-\delta b)/\tau(\bar\beta_\ell).
$$
One can make this change in the absolutely convergent Hecke family first and set its parameter to zero by continuation. In the product the two local characters are inverse and even, so their Gauss sums multiply to $\ell$. The old scalars multiply to $\eta(ad')=\eta(\ell)$, and dilation gives $\xi_\ell(4)^{-1}$. This proves (6). For weight two at a prime occurring to exponent one the unnormalized trace is $B\mapsto B+U_\ell(B|W_\ell)$, where $a_m(U_\ell B)=a_{\ell m}(B)$. Applying the two commuting traces in (6) and taking the first coefficient gives (5) divided by $2K$. The final cusp space is precisely $\mathbf C k$. This proves the first equality of (1) for nontrivial characters. In particular
$$
 h_1=a_1(F)+a_{41}(F_{\{q\}}),\qquad
 w_1=u\psi(4)^{-1}\big(a_1(F_{\{41\}})+a_{41}(F_\varnothing)\big) \tag{7}
$$
because $\eta(41)=\chi(4)=1$.

At $\psi=1$ let $\kappa=\eta\chi$, $f=E_{1,\kappa}(4z)$ and $g=E_{\eta,\chi}(z)$. Then $F=(f-\kappa(q)V_q f)(g-\chi(q)V_q g)$. The two old weight-one vectors transform by $f|W_q=\kappa(qd')\sqrt q V_q f$ and $(V_q f)|W_q=\kappa(d') f/\sqrt q$, and likewise for $g$. Direct multiplication gives
$$
 F|W_q-u F_{\{41\}}=(q-1)\big(V_q(fg)-u fg/q\big).               \tag{8}
$$
The $41$-trace of $fg$ is zero. Indeed this cusp form at level 32 is a multiple of $k$ and its pairing with $k$ unfolds to the central product containing $L(k\otimes\chi,1)=0$, as shown below with $q$ omitted. The two primes are coprime, so $\operatorname{Tr}_{41}$ commutes with $V_q$. Formula (8) thus contributes zero after the old trace. The primitive $41$-switch (6) remains valid for the depleted products by linearity, or by its lattice proof on the $q$-depleted divisor variables. More explicitly, a single $V_q$ on the first factor produces $\chi(q)^{-1}$ in that switch, and on the second it produces $\chi(q)$; these are exactly the factors interchanging the two indicated $q$-depletions. This proves (5), (7) after the $41$-trace, and the first identity of (1) also in this specialization.

## The other trace and the two old coordinates

For $\psi\ne1$, the first factor $E_{1,\eta\xi}(4z)$ is a scalar multiple of the primitive-coset Eisenstein series at infinity of level $N$: its Hecke lattice summands have denominator $Nc z+d$ and weight $\overline{\eta\xi}(d)$. The conductor of $\eta\xi$ and $N$ have the same prime support. Removing the common divisor of the lattice row therefore gives exactly the rows $\gcd(Nc,d)=1$ at infinity, with one common Dirichlet factor. Let $b_n=\sum_{mn'=n}\eta(m)\xi^{-1}(n')$ be the positive coefficients of the other factor. Then
$$
                             b_{qn}=u b_n                            \tag{9}
$$
for every $n$, including $q\mid n$. The only surviving divisors put the full $q$-valuation in $m$.

Unfold against either weight-two oldform $v=k$ or $v=qk(qz)$. In the half-plane of convergence the Dirichlet series is $\sum_{n\ge1}\overline{a_n(v)}b_n n^{-s}$, with a common factor independent of $v$. The holomorphic pairing is its continuation at $s=1$. By (9) the second choice multiplies the whole expression by $u q^{1-s}$. Thus $\langle H,qk(qz)\rangle=u\langle H,k\rangle$. The calculation holds with zero pairings as well. For the primitive-coset unfolding and the translated oldform Dirichlet series see Dickson–Neururer, §4, equation (18), and the proof of Proposition 5.5. [Primary source](https://arxiv.org/pdf/1603.00774)

For clarity about the trivial character, at level $32\cdot41$ the Dirichlet product away from the bad primes is
$$
             \frac{L(k\otimes\eta,s)L(k\otimes\chi,s)}
                  {L(\eta\chi,2s-1)} .
$$
The local series at 2 has only its constant term since $a_{2m}(k)=0$; both twists have the indicated imprimitive Fourier series there, and their primitive adjustments are holomorphic and nonzero at the center. This also follows because both quadratic twists have additive reduction at 2. At 41 the ramified $\chi$ forces the divisor variable prime to 41, giving the unramified $\eta$ factor as usual. At $s=1$ the denominator is finite and nonzero and $L(k\otimes\chi,1)=0$ (the twist has positive Mordell–Weil rank, and analytic rank zero implies algebraic rank zero). This proves the assertion about $\operatorname{Tr}_{41}fg$.

At the extra prime $q$ each of the two depletions gives vectors in the span of the two old vectors of its Eisenstein representation. In the first factor an infinity unfolding kernel and its $W_q$ translate span that space. Indeed the infinity kernel is proportional to $V_q f-\bar\kappa(q)f/q$: in the lattice series with denominator $q(32\cdot41)c z+d$ discard the terms $q\mid d$. Its $W_q$ translate is independent, as follows directly from the displayed slash formulas before (8); the absolute ratios of its two coordinates are interchanged with the weight-one scale and differ since $q>1$. After moving $W_q$ to both other factors if needed, the second factor and the cusp test also remain old combinations. In unfolding each of these combinations, the $q$-Euler series can be modified or shifted by one place; all such local series are regular at $s=1$. For example their coefficients at $q^m$ are bounded by a fixed polynomial in $m$ times $q^{m/2}$ by the two good Satake roots of $k$ and the unit characters of the divisor sum. The common product away from $q$ still contains the same zero and the deleted local factors there are finite and nonzero at the center. Both old pairings of $H$ vanish at the trivial character. In particular the second equality of (1) holds there too.

The cusp traces are adjoint to inclusion for the unnormalized Petersson products, and $W$ exchanges the old test vectors. This proves (1) in both coordinates and hence (2). The trace formulas are identities over $R$: all the divisor sums, group elements and Bernoulli denominators used in the four packets are $p$-integral, including the imprimitive specialization, and characteristic-zero characters separate them. Equivalently the products are assembled over $R$ using the integral positive divisor sums and the $R$-valued Bernoulli constant. Applying the same trace to the two old basis elements gives the Gram matrix with diagonal $q+1$ and off-diagonal $a_q(k)$. Its eigenvalues are positive by the Hasse bound. Inverting it in characteristic zero proves (4). In particular $H-uWH$ belongs entirely to the $q$-new space, with no remaining old component.

## Consequence for the original quadratic coefficient

Take $M=|G|$, $j:\mathbf F_q^\times\to\mathbf Z/M$ the chosen angular coordinate, and write $D_2$ for the coefficient of $T^2$ in the specialization $[y]\mapsto(1+T)^{j(y)}$ modulo $(M,T^3)$. The constant coefficient of $D$ vanishes because $L(k\otimes\chi,1)=0$. The original curve has root number $+1$. Indeed $k$ has nonzero central value since its cusp $0$ has nonzero Abel image, and the coprime quadratic twist multiplies its root sign by $\chi(-32)=1$. The inversion functional equation of its even Mazur–Tate symbol sends that symbol to a group translate of itself. The fixed $41$ relabeling multiplies this identity by another angular translate. Since its augmentation is zero and $2$ is a unit, its linear coefficient is zero modulo $M$. Thus after multiplying by $d$, the old coordinates in degrees zero, one, two respectively are
$$
        (0,0),\qquad (0,0),\qquad
        (1,u)\frac{\eta(41q)\chi(8)}2\, D_2 .                     \tag{10}
$$
For $WH$ multiply by $u$ throughout. The translate $\Psi(8)$ cannot change this degree-two coefficient. On the $E_{41}[M]$-identity branch one has $q=1\bmod M$ and $a_q(k)=2\chi(q)\bmod M$. Thus $d=4\bmod M$ if $u\chi(q)=1$. If $u\chi(q)=-1$, then $d=\#E_{41}(\mathbf F_q)$ and $M^2\mid d$. In the latter case (10) is an integral statement about the scaled coordinates and does not permit reduction of the unscaled old projector.

In particular for $q=5\bmod8$ and $\chi(q)=-1$ only the negative old Fricke sign can carry the original value, and its degree is a unit at $p$. The positive old pairing is identically zero even in characteristic zero. More generally consider a $q$-new test form having the same local type as $k$ at 2 and unramified outside $2q$, with $W_q$-sign $\epsilon$. The Rankin product involves the fixed twist by $\eta$. The local root factor at the new Steinberg prime for that twist is $\epsilon\eta(q)$. All other root factors agree with those of $k\otimes\eta$, which has root number $+1$: its central value is nonzero by the period of the actual $\eta$-weighted cusp cycle $e$. Hence the sign that forces this reference twist to vanish is $\epsilon=-u$. The old pairing on precisely that sign is already zero by (1), or by the factor $1+\epsilon u q^{1-s}$ in the unfolded old Dirichlet series. This comparison requires the stipulated local type at 2 and makes no such assertion for every newform of level $32q$.

Equation (3) accounts for a complete combination of the two increasing Fourier coefficients and retains the Bernoulli term in $h_1$. The complementary combination $h_1+w_q$ is the native scalar. Proving its quadratic coefficient nonzero for infinitely many study primes requires a further restriction on the surviving signed coefficients.

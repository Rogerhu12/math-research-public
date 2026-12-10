# Short split-ideal directions in growing kernels of the original coefficient orbits

**Proved.** Let $M=\mathbf Q(\sqrt{-3})$. Use the positive-sign coefficient families of [the cubic-support theorem](R2119-a-cubic-support-bound-for-the-actual-invariant-independent-of-the-rotation-field.md), with the same actual $x,w_x,C\asymp1+R_x$, and either splitting $\epsilon=\chi_{-3}(p)$. Put $n=p-\epsilon$, $m_0=n$ in the inert case and $m_0=n/2$ in the split case. Set, for all sufficiently large $p$,
$$
 y=\log\log(3p),\quad z=\log(3y),\quad A=\exp(y z^{3/2}).
$$
Fix a divisor $b\mid m_0$, $(b,6)=1$, with $6b\le A$. Take characters of exact order $m_0/b$ with the original specified nontrivial cubic restriction. If $w_x=+1$ and $p>c_\eta(1+C)^{1+\eta}$, this coefficient orbit has a member for which $L(\psi_{A_x}\Xi_\theta,1)\ne0$; hence the specified inverse finite character space vanishes for the whole orbit by the rank-zero argument of the cubic-support theorem. The constant is uniform in $b$. There is no exclusion from the kernel of particular short noncentral ideals. For the same bound on the conductor scale with negative sign, the derivative is nonzero for some member and the corresponding point space has dimension one for every member, as shown in §6 below.

The local proof from the cubic-support theorem still applies. In the inert case the character exponent is odd, and in the split case it is even. Removing an index prime to six preserves the full 2- and 3-primary orders and the chosen cubic restriction. At $p$ the residual order is at least $m_0/b\gg p/A$, so the product with the possible cubic tame character still has conductor one at each relevant CM prime. At two the same reference cubic is canceled before including the actual twist and at three the unramified value is $\epsilon$. This gives the same sign, rational conductor $p^2C^2$, actual low line and normalizer-trivial $p$ line. The central-value argument below does not use the sizes of any original real or finite cusp.

### 1. The normalized ideal average

Write $\Phi_\theta=\psi_{A_x}\Xi_\theta$, $u=2\pi/(Cp)$, $m=\mathrm{rad}(C^2p)$; equivalently take the radical of the common rational conductor. As in [the primitive central-value theorem, §§1–3](R2119-primitive-central-values-without-a-prime-factor-count-on-the-actual-rotation-order.md), the positive central value is twice the smoothed series on ideals prime to $m$. Choose a primitive anchor $\theta_*$ in the required orbit. Write every retained character as $\theta_*^{1+3j}$, $j\bmod t_0$, excluding one translated residue modulo each prime other than three dividing $m_0/b$. Here $t_0=(m_0/b)/3$. The varying character $\Theta=\Xi_{\theta_*}^{3}$ is unramified outside $p$ and is a character on the projective unit residue lines of size $n$, with kernel of order $a=n/t_0\le6b\le A$. In the split case omit the two nonunit lines, just as in the cited proof. All central values used in the average are for genuine retained labels of the stated sign and conductor.

The normalized mean of $\Theta^j$ on a line of order $d$ in the quotient is a weight $w$, with $|w|\le1/\varphi(d)$ (zero unless $d$ is squarefree on the exclusion set) and $\sum_L |w(L)|\le a2^{\omega(t_0)}$. These statements follow by the independent prime-coordinate calculation in the cited theorem (4)–(6). Since $a=p^{o(1)}$, the total contribution off the shortest rational line in each corresponding index-$p$ lattice is $O(a2^{\omega(t_0)}\sqrt{C/p})$; the uniform planar bound per line and the primitive four-product count below are exactly the ones proved there. In particular the first error is $O_\eta(p^{-c'_\eta})$ in the range under consideration.

We give precise coordinates for the remaining shortest-line sum. For each rational split prime $\ell\nmid m$, choose one prime ideal $\mathfrak l\mid\ell$ and a generator $\pi_\ell$, using class number one. An integral ideal prime to $m$ has the unique expression $(h)\mathfrak a_v$, with $h>0$, where $v=(v_\ell)$ is a finitely supported signed integer vector: $\mathfrak a_v$ contains $\mathfrak l^{v_\ell}$ for $v_\ell>0$ and $\overline{\mathfrak l}^{-v_\ell}$ for $v_\ell<0$. Inert primes are absorbed into $h$ and the ramified prime over three is excluded. Choose $\alpha_v$ by the corresponding product of $\pi_\ell,\bar\pi_\ell$, so
$$
 \lambda(v)=|\alpha_v|=\sqrt{N\mathfrak a_v}
        =\prod_{\ell}\ell^{|v_\ell|/2}.
$$
The map $v\mapsto[\alpha_v\bmod p]$ into the projective unit residue group is a homomorphism because $\pi_\ell\bar\pi_\ell=\ell$. Unit choices change no quotient weight. Write $d(v)$ for the order in its $\Theta$ quotient. The unitary ideal phase $\xi_\theta(v)=\Phi_\theta(\mathfrak a_v)/\lambda(v)$ is itself a character of the additive group of the $v$'s: the two values at the conjugate split prime factors are reciprocal since $\Phi_\theta((\ell))=\ell$. Thus $|\mathrm{Avg}_\theta\xi_\theta(v)|\le1/\varphi(d(v))$.

Along $h\mathfrak a_v$ the remaining sum is
$$
 \frac{\xi_\theta(v)}{\lambda(v)}
  \sum_{\substack{h\ge1\\(h,m)=1}}\frac{\chi_{-3}(h)}h
                          e^{-u\lambda(v)^2h^2}.
$$
For $\lambda(v)\le p^{1/10}$ the inner sum is $L_m(1)+O(2^{\omega(m)}\sqrt u\,\lambda(v))$, independent of $\theta$, where $L_m(1)=L(1,\chi_{-3})\prod_{\ell\mid m}(1-\chi_{-3}(\ell)/\ell)\gg1/(1+\log\log(3C^2))$. Indeed partial sums of the truncated rational character are $O(2^{\omega(m)})$ by inclusion-exclusion, and the variation of $(1-e^{-u\lambda^2 h^2})/h$ is $O(\sqrt u\,\lambda)$. Each of these primitive directions is genuinely shortest in its residue line: two generators of absolute values $\le p^{1/10}$ in the same line have determinant divisible by $p$ and of absolute value $O(p^{1/5})<p$. They are rationally proportional, and primitivity identifies their ideal directions. This also handles a choice up to the six units when enumerating ideals. There are $O(p^{1/5})$ such vectors. Since $2^{\omega(m)}\sqrt u\ll p^{-1/2}$ by the same elementary divisor bound as in the cited theorem, replacing all their inner sums has total error $O(p^{-3/10})$.

The remaining shortest directions of length $>p^{1/10}$ contribute $O((1+\log\log(3C^2))a2^{\omega(t_0)}p^{-1/10})$ by (6) and (9) there. Consequently, up to absolute errors $O_\eta(p^{-c''_\eta})$, the half-mean is $L_m(1)$ times
$$
 S=\sum_{\lambda(v)\le p^{1/10}}
                      \frac{\mathrm{Avg}_\theta\xi_\theta(v)}{\lambda(v)} .
 \tag{1}
$$

### 2. Independent directions and Poisson kernels

Put $R_1=A^{10}$. The following rank bound holds uniformly. If the projective residues of a collection of $v$'s with $\lambda(v)\le 2R_1$ belong to a subgroup of size $\le\exp(C_1 y z^{3/2})$, then their span over $\mathbf Q$ has dimension $O_{C_1}(z^{3/2})$. To prove this, suppose $r=\lceil(3C_1+3)z^{3/2}\rceil$ vectors $v_i$ are independent. Set $K=\lfloor\log p/(10r\log(2R_1))\rfloor$; then $\log(K+1)=(1-o(1))y$. Products of $\alpha_{v_i}^{e_i}$, $0\le e_i\le K$, have size at most $p^{1/10}$. Equal residue lines force rational proportionality by the determinant argument. Comparing the differences of the two split valuations at every $\ell$ then gives equal sums $\sum e_i v_i$ and all exponents agree. This gives $(K+1)^r$ distinct elements in the indicated subgroup, a contradiction.

Here are uniform estimates for any finitely generated lattice $\Lambda$ of these exponent vectors of rank $r$. Select $r$ prime coordinates whose projection is injective on $\Lambda$, by a nonzero minor of a basis. Then
$$
 \sum_{v\in\Lambda}\lambda(v)^{-7/8}
   \le \prod_{j=1}^r\frac{1+\ell_j^{-7/16}}{1-\ell_j^{-7/16}}
   \le \exp(O(1+r^{9/16})).
 \tag{2}
$$
Dropping unselected coordinates and summing over all integer tuples proves the first bound. The second follows from $\ell_j\ge j+1$ after ordering and $\log((1+x)/(1-x))\ll x$ for $0\le x\le2^{-7/16}$.

For every character $\xi:\Lambda\to\mathbf S^1$ one has the real lower bound
$$
 \sum_{v\in\Lambda}\frac{\xi(v)}{\lambda(v)}
       \ge \prod_{j=1}^r\frac{1-\ell_j^{-1/2}}{1+\ell_j^{-1/2}}
       \ge \exp(-O(1+\sqrt r)).
 \tag{3}
$$
For each participating coordinate use on its circle the Poisson probability density $(1-s^2)/|1-se^{i\alpha}|^2$, $s=\ell^{-1/2}$, with Fourier coefficient $s^{|u|}$ and pointwise lower bound $(1-s)/(1+s)$. Push the product of the $r$ selected measures to $\widehat\Lambda$ by restriction of characters. The map of tori is onto, since the integer-coordinate map on $\Lambda$ was injective; equivalently use Smith normal form. Haar probability pushes to Haar probability. This first pushforward therefore dominates the stated product times Haar. Contributions of the other prime coordinates convolve with probability measures, preserving the bound. Only finitely many coordinates occur in a basis of $\Lambda$. The resulting Fourier coefficients are $\lambda(v)^{-1}$, absolutely summable by (2). Its continuous density at $\xi$ is the left side of (3), up to complex conjugation, which does not alter the real sum. This proves (3), including the rank-zero case.

### 3. The main short directions

Put $R_0=y^{1/3}$, $D_0=\lfloor y\rfloor$. Let $\Lambda$ be generated by all $v$ with $\lambda(v)\le R_0$, $d(v)\le D_0$. Their images in the cyclic $\Theta$ quotient have order dividing $\mathrm{lcm}(1,\dots,D_0)$. The inverse image subgroup has size at most $a\exp(O(D_0))$, by the elementary Chebyshev bound for that least common multiple, so §2 gives $r=O(z^{3/2})$. Formula (2) is $\exp(O(z^{27/32}))=\exp(o(z))$. Thus the tail with $\lambda(v)>R_0$ of the sum (3) is $O(R_0^{-1/8}\exp(o(z)))$, uniformly for each $\xi_\theta$. On the other hand (3) is at least $\exp(-O(z^{3/4}))$.

All small vectors outside $\Lambda$ have $d>D_0$. The bound $\sup_{d>D}1/\varphi(d)\ll(\log\log(3D))/D$ follows from the elementary totient estimate. The disk count $O(R^2)$ gives $\sum_{\lambda(v)\le R_0}1/\lambda(v)\ll R_0$. Consequently those remaining short vectors cost $O(R_0\log\log(3D_0)/D_0)$. We have proved that the real part of the segment $\lambda\le R_0$ in (1) is at least $\exp(-O(z^{3/4}))-y^{-c}$ for an absolute $c>0$. This step retains all actual phases on the short directions, including directions in the kernel at a fixed small split prime.

### 4. The rest of (1)

Consider dyadic $R_0\le R\le R_1$. For each realized $d\le (2R)^3$, the vectors of length $<2R$ with quotient order $d$ lie in the inverse image of the subgroup of order $d$, of size $ad\le A(2R_1)^3$. Their generated lattice thus has rank $O(z^{3/2})$. By (2) the number at this fixed order is $O(R^{7/8}\exp(O(z^{27/32})))$. Using $\sum_{d\le X}1/\varphi(d)\ll\log(2X)\log\log(3X)$, their total weighted contribution in this interval is
$$
 O\big(R^{-1/8}\log(2R)\log\log(3R)\exp(O(z^{27/32}))\big).
$$
For $d>(2R)^3$, instead count all $O(R^2)$ possible vectors once and use the supremum totient bound, for $O(R^{-2}\log\log(3R))$. The geometric sum of these errors is $O(y^{-c})$, decreasing $c>0$ if necessary.

For $R_1<R\le p^{1/10}$ use the primitive four-products argument in §2 of the cited primitive central-value theorem. With the displayed kernel retained, the number of vectors at fixed order $d\le R^2$ is $O(R^{1/16}(ad)^{1/4})$: one chooses one side of each split prime, retains an $R^{-\varepsilon}$ fraction, compares primitive fourfold products of size $\ll R^4$ modulo the subgroup of size $ad$, and uses the fourfold divisor bound. The constants in that proof multiply $a^{1/4}$ and are otherwise absolute. The weighted contribution is $O(y a^{1/4}R^{-7/16})$. For $d>R^2$ the whole disk contributes $O(y/R)$. Both sums over $R>R_1=A^{10}$ are $o(y^{-c})$. Crossing dyadic intervals can be split at the specified endpoints, keeping the same bounds.

We conclude $\Re S\ge\exp(-O(z^{3/4}))-O(y^{-c})>0$ for large $p$. The absolute smoothing and planar errors in §1 are smaller than $L_m(1)\exp(-O(z^{3/4}))$. This proves the asserted central nonvanishing and the rank-zero consequence.

### 5. What may be deleted in the original toric pole test

Let $D$ be any product of complete primary factors of $m_0$ at primes $\ell\ge5$, with $6D\le A$. The central result applies simultaneously to all exact orders $m_0/b$ with $b\mid D$ in their indicated halves. Thus the marked toric first-coefficient test may require the full primary order only at primes outside $D$. More explicitly, failure on these orbits forces every Fourier character of the physical test function to be trivial on one of the prime-order subgroups at the retained primes. This uses the same parity adjustment by the quadratic norm-circle character in the inert case and the same even quotient in the split case as in the marked first-coefficient proofs. For $4\mid p+1$ shifting by the quadratic character preserves every odd-primary index; for $2\parallel p+1$ dividing the shifted even exponent by two also preserves the odd-primary indices. In either case an arbitrary missing primary factor inside $D$ is precisely one of the permitted indices $b\mid D$.

Accordingly the split-reference sign test uses $L=2^{1+\#\{\ell\mid m_0:\ell\nmid D\}}$ and $\sqrt p>2^L(L+2)$. The inert-reference test uses $L=2^{\#\{\ell\mid p+1:\ell\nmid D\}}$ and $p>2^L(L+2)$. Their original fixed $T,U,b_{\rm cusp},q$, positive sign and conductor hypotheses are preserved. This is an index condition tested directly from the level and has no short-vector exception.

In particular, for nonintegral $J$ and either of the just stated numerical tests, $w_x=+1$ implies $p\ll_\eta(1+R_x)^{1+\eta}$. Indeed the finite proof of [the two-splitting pole theorem](R2119-actual-cubic-cm-points-on-a-pole-for-both-splittings-via-quadratic-convolution.md) uses only the translations at retained primes: a frequency has all their full primary orders if and only if its missing index divides $D$. Inversion supplies both cubic halves at each such order. The same square-isolation estimates in the two residue fields then give a unit first coefficient in at least one allowed orbit; all dominant-order, parity and conductor conditions hold for that member. The zero-integral contradiction is unchanged. In particular there is no simultaneous requirement of a good coefficient for each of the deleted indices.

### 6. Negative-sign derivative on the same growing kernels

Take now $w_x=-1$ with all the same size and orbit assumptions. The change from the exponential to $E_1$ in the central formula and the signed-multiple tail estimate are those of (9)–(10) in the primitive central-value proof. The planar error is unchanged in order. For each $\lambda=\lambda(v)\le p^{1/10}$ the inner derivative sum, with the same convention of half the mean, is
$$
 L_m(1)\big(-\gamma_{\!E}-\log u-2\log\lambda\big)
          +2L'_m(1)+ O(2^{\omega(m)}\sqrt u\,\lambda).
$$
This is (10) there with $u$ replaced by $u\lambda^2$, whose error follows from partial summation and the finite variation of the scaled remainder. Thus after summation the result is
$$
          L_m(1)\{B S-2 S_{\log}\}+O_\eta(p^{-c_\eta'}),
 \quad B=-\gamma_{\!E}-\log u+2L'_m(1)/L_m(1)
                           \asymp_\eta\log p,
$$
where $S_{\log}$ is (1) with the additional multiplier $\log\lambda(v)$. Here the line tail beyond $p^{1/10}$ has an extra $O(\log p)$ factor absorbed by decreasing the saving, and the estimate for $B$ follows from $|L'_m(1)/L_m(1)|\ll 1+\log\log(3C^2)$.

The portion with $\lambda\le R_0$ costs $O(R_0\log(2R_0))$ in $S_{\log}$ even by the disk count. On the rest of the range §4 gives an **absolute** bound $O(y^{-c})$ before inserting the logarithm; thus this part of $S_{\log}$ is $O(y^{-c}\log p)$. Together these are $o(\log p\exp(-C_2 z^{3/4}))$ for every fixed $C_2$. Since $\Re S\ge\exp(-O(z^{3/4}))$, this proves positivity of the real part of the derivative mean. The modular rank-one conclusion follows from the same CM self-twist and the single coefficient orbit as in §3 of the primitive central-value proof.

This does not remove the entire factorization condition in the positive pole argument. Nor does the derivative estimate imply a second independent evaluation on the negative rows.

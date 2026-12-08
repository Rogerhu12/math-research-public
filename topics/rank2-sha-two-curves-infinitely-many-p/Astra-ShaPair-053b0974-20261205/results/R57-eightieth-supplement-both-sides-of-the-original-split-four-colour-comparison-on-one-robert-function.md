# Both sides of the original split four-colour comparison on one Robert function

Let $d=219$, $b=3$, $K=\mathbf Q(i)$ and $O_K=\mathbf Z[i]$. Use $E_j:y^2=x^3-j^2x$, $\omega_j=dx/(2y)=dz_j$, $\Omega_j=\Omega/\sqrt j$ with the positive square roots. Let $F$ be the actual Gaussian generator used for the 219 row of the [two-mark Robert formula](R57-twelfth-supplement-both-original-tame-moments-on-the-same-robert-function.md), and put $F_0=F/73$. Thus $(F_0)=((1+i)^3\cdot3\cdot137)$. Keep the given generator, old CM point $O$, differential and auxiliary angle throughout. The starting function is exactly $g=g_{219,F}$ on $E_{219}$, normalized to have value 1 at $O$. In the common model of the two-curve formula it is $(g_+/\sigma g_+)\circ\phi$, with that paper's $\phi$. No moving Mordell--Weil translate enters the comparisons below.

Factor $73=\lambda\bar\lambda$ with $\lambda=-3+8i$. Both generators are primary. Write $\chi$ for the Legendre symbol on $\mathbf F_{73}$ with $\chi(0)=0$. Use the rational residue classes to identify both $O_K/(\lambda)$ and $O_K/(\bar\lambda)$ with $\mathbf F_{73}$. On multiplicative rational functions on $E_{219}$ put
$$
 (\mathcal T_\gamma h)(Z)=
 \prod_{u\in\mathbf F_{73}^\times}
 h(Z+\Omega_{219}u/\gamma)^{\chi(u)},\qquad
 \mathcal T=\mathcal T_\lambda\mathcal T_{\bar\lambda}.
 \tag{1}
$$
On additive functions the same letters mean the corresponding signed sums of translates. Neither operation divides by a Gauss sum or an orbit size. Write $R=\mathcal T g$, $H=(dg/g)/\omega_{219}$ and $H^\sharp=(dR/R)/\omega_{219}=\mathcal T H$.

## The old function exactly

For $j=3,219$ write $\epsilon_j(t)=\psi_j((t))/t$ on units at the primitive conductor. At a full old marking $t$ the residue sign of the divisor at $-\Omega_jt/f$ is $\operatorname{Re}\epsilon_j(t)$, extended by zero to nonunits modulo $f$. This follows directly by pairing $t$ and $-t$ in the positive packet $\epsilon_j(t)=1$. Define $g_{3,F_0}$ by this divisor for $(j,f)=(3,F_0)$ and normalize at $O$. Its existence can also be checked directly. The character on the dyadic unit coordinate has a real part with sum zero, and the independent character on $O_K/(3)=\mathbf F_9$ is the nontrivial quadratic character $\chi_{-3}\circ N$ on units. The degree vanishes. In the Abel sum on each primary coordinate at least one of these other-coordinate sums vanishes (for the dyadic coordinate use the 3-sum, for the 3-coordinate use the dyadic sum). The same holds at both extra 137 coordinates. Hence the divisor is principal. It is $G_K$-stable on the native curve: at unramified primes the CM multiplier is the normalized $\psi_3$-generator, lying in $\ker\epsilon_3$, and these Galois actions determine the torsion action. Normalization at the $K$-rational point $O$ gives descent. Both native functions satisfy $g_j(-Z)=g_j(Z)^{-1}$, by inversion of the divisor and their values at $O$.

Let $\iota:E_{219}\to E_3$ send $(x,y)$ to $(x/73,y/(73\sqrt{73}))$. Thus $\iota^*\omega_3=\sqrt{73}\,\omega_{219}$ and $\iota(\Omega_{219}t)=\Omega_3t$ in complex uniformizers. Then
$$
 R(Z)=
 \frac{g_{3,F_0}(\iota Z)^{73^2}\,
                 g_{3,F_0}([73]\iota Z)}
      {g_{3,F_0}([\lambda]\iota Z)^{73}\,
                 g_{3,F_0}([\bar\lambda]\iota Z)^{73}} .             \tag{2}
$$
To verify this including the phase, decompose an old point by
$$
 \frac{t}{F}=\frac{a}{F_0}+\frac{u}{\lambda}
                              +\frac{v}{\bar\lambda}
 \pmod{O_K}.
$$
On units $\epsilon_{219}(t)=\epsilon_3(t)\chi_{73}(Nt)$, with $\chi_{73}$ the real quadratic character of conductor 73. The first factor is $\epsilon_3(a)$ since $\epsilon_3(73)=1$. The local norm symbol of the second is $\chi(u)\chi(v)$: its constant is $\chi(NF_0)\chi((2\operatorname{Re}\lambda)^2)=1$, since $NF_0=8(3\cdot137)^2$ and $(2/73)=1$. The vanishing convention on the two axes agrees with the punctured old divisor. Translating in a 73-coordinate convolves $\chi$ with itself. Its autocorrelation $\sum_{x}\chi(x)\chi(x+w)=73\,\mathbf1_{w=0}-1$ follows for $w\ne0$ by counting the $72$ solutions to $(2x+w-2y)(2x+w+2y)=w^2$, with $y^2=x(x+w)$, and at $w=0$ by direct summation. Here $\chi(-1)=1$, so reversing the translation has the same effect. The two resulting divisor operations are $73-\sum_{V\in E[\gamma]}\tau_V$ on the old $3,F_0$ divisor, for $\gamma=\lambda,\bar\lambda$. Both $\epsilon_3(\lambda)$ and $\epsilon_3(\bar\lambda)$ equal 1 by primarity and $(3/73)=1$. Thus the full kernel translate sum of that divisor is exactly its pullback by $[\gamma]$. This proves equality of divisors in (2). At $O$ all the factors in (1) are regular units, as the old dyadic component in their supports is nonzero; the pairs $(u,v),(-u,-v)$ give product 1. This proves the normalized identity.

On the original function one also has $\mathcal T^2g=g^{73^2}$. Indeed the full kernel translate in either 73 coordinate has zero divisor by its independent nontrivial quadratic weight. Its value at $O$ is 1 by inversion. Hence the square of each individual Legendre operator acts as multiplication by 73 on the original function with this normalization.

## The complete ratio-group elements

Use exactly the split auxiliary and old toric tests of the [cyclic square](R57-fifty-fifth-supplement-the-full-cyclic-square-and-the-ordinary-bound-for-the-split-four-colour-product.md). Thus $q=\beta\bar\beta$ is a rational prime, $\beta$ primary, $(3/q)=1$, $(219/q)=-1$, and $m=p^a\mid q-1$. Take either study embedding for any sufficiently large good $p$. At the chosen embedding put $z=\beta\bmod\mathfrak p$ and assume $z\ne1$. All fixed exceptions below are independent of $q,m$. In $\Lambda=O[C_m]$ write $[x]$ for the actual split ratio label on $(O_K/q)^\times$. We use the convention that the CRT value at a character is the value twisted by its inverse. If the opposite convention is chosen, apply inversion to all the group-ring elements of the cyclic square together. This also reverses $j_q$ and preserves its square.

Define on the same full punctured grid, with precisely the same measure on both sides,
$$
 \mathcal U=\frac1{2Fq}\sum_{x\in(O_K/q)^\times}
                H(\Omega_{219}x/q)[x],\qquad
 \mathcal V=\frac1{2Fq}\sum_{x\in(O_K/q)^\times}
                H^\sharp(\Omega_{219}x/q)[x].                         \tag{3}
$$
There is no division by $m$ or $q-1$. All values at both study types are integral after omitting fixed bad primes: the required prime-to-study torsion sections stay disjoint from the old poles by their dyadic components. A fixed unramified coefficient extension for the old constants is harmless. Write $K_{j,q}$ for the native integral Eisenstein--Kronecker elements of the cyclic square, with native period $\Omega_j$; these include the two omitted $q$ Euler factors at the trivial character. Put
$$
 A_\gamma=73-\gamma[\gamma]^{-1}\quad(\gamma=\lambda,\bar\lambda),
 \qquad
 E_{137}=\prod_{\mathfrak l\mid137}
 \left(1-\frac{\psi_3(\mathfrak l)}{137}
                  [\operatorname{Fr}_{\mathfrak l}]^{-1}\right).
$$
The old imprimitive Euler factors are the same for both rows: $22^2\equiv73\bmod137$ implies $\psi_3(\mathfrak l)=\psi_{219}(\mathfrak l)$ at the two primes above 137. Then
$$
 \mathcal U=E_{137}K_{219,q},\qquad
 \mathcal V=\frac{1}{\sqrt{73}}\,
       A_\lambda A_{\bar\lambda}\, E_{137}K_{3,q}.                    \tag{4}
$$
For the first identity use the exact native formula
$H(Z)+H(-iZ)=\sum_t\epsilon_{219}(\bar t)E^*(Z+\Omega_{219}t/F)$.
It follows by matching simple residues; summing translates over full integer $n$-torsion for $n\equiv1\bmod F$ makes a remaining constant satisfy $n^2c=nc$. The same proof works for $g_{3,F_0}$. The change $x\mapsto-i x$ preserves the ratio-group labels since their order is odd. CRT at the modulus $Fq$ then gives the first of (4), exactly as in the [full old rational summation](R57-eleventh-supplement-the-fixed-rational-function-for-the-original-two-tame-primes.md): the good split Gaussian coordinates at $q$ are individually punctured, and simultaneous inversion is as fixed above. The old label contributes $\epsilon_j(q)=1$ at split $q$. Also $F/\bar F$ and $F_0/\bar F_0$ lie in $\mu_4$, so multiplying by either old generator in the new ratio group has no effect. The only extra old Euler factors belong to the two primes above 137. Taking the logarithmic derivative of (2) contributes $\sqrt{73}$ from $\iota$ and the multipliers $\gamma$ from $[\gamma]$. On the full ratio sum the substitution $x\mapsto\gamma x$ contributes $[\gamma]^{-1}$. Finally the normalization is $1/(2Fq)$ for both rows, whereas the native $3,F_0$ formula uses $1/(2F_0q)$. Thus $\sqrt{73}F_0/F=1/\sqrt{73}$, proving the second identity in (4).

Since $(73-\lambda)(73-\bar\lambda)=5840=80\cdot73$, both $A_\gamma$ are units for the indicated study primes. The factors of $E_{137}$ are units after fixed exceptions, by their nonzero augmentations. The augmentation of $K_{3,q}$ is
$(1-\beta^{-1})(1-\bar\beta^{-1})L(E_3,1)/\Omega_3$; this is a unit by $z\ne1$, $q\equiv1\bmod m$ and the fixed nonzero central value in the split-row normalization. Therefore $\mathcal V$ is invertible. This argument also covers $z=-1$.

## The marked four-colour square

Keep the notation $P=P_{219}/P_3$, $M_j$ for the two finite principal-series intertwiners, $s_j$ for their fixed old conjugate-intertwiner constants and $C_{219,3}$ for the actual old Waldspurger comparison constant in the cyclic square. These use the original dyadic lines, class volumes, test on both split axes, and all 96 oriented old pairs in the numerator. In particular the rational auxiliary product $\mathcal B_q$ is the complete product of the [exceptional split row](R57-fifty-fourth-supplement-the-exceptional-split-row-and-the-complete-four-colour-product-for-the-original-curve-219.md), with its Hurwitz colour for each projective row. Combining (4) with equation (3) and its explicit $U$ in the cyclic square gives
$$
 \frac{\mathcal U}{\mathcal V}=
 73 C_{219,3}^{-1}\frac{s_{219}}{s_3}
 \frac{M_3}{M_{219}A_\lambda A_{\bar\lambda}}\,P^2.                 \tag{5}
$$
Indeed the native complex-period ratio $\Omega_3/\Omega_{219}=\sqrt{73}$ multiplies the numerator factor $\sqrt{73}$ arising from (4) to give 73. All factors other than $P^2$ on the right are units. This is an identity in the whole integral group ring, including every lower-order character and the trivial character.

Suppose in addition $\beta\equiv-1\bmod mO_K$, and set $T=1+X$ in $(O/m)[X]/(X^3)$. For this exceptional ray the relation $T^m=1$ holds in this truncated ring since $m$ is odd. The two intertwiner augmentations are $q-2$ for $j=3$ and $q$ for $j=219$, with ratio $-1\bmod m$. Also (2) of the cyclic square gives $[X]P=-(1/144)j_q(\mathcal B_q)\bmod m$ and $[X^0]P=0$. Using $73/5840=1/80$ gives
$$
 [X^2]\,\frac{\mathcal U}{\mathcal V}
 =-\frac{C_{219,3}^{-1}s_{219}}{80\cdot144^2\,s_3}
                          j_q(\mathcal B_q)^2\pmod m.                \tag{6}
$$
The valuation truncation in this square retains the precision bound of the cyclic-square theorem; a nonzero index of high valuation can have zero square at the same precision.

Finally, $R^\sigma=R^{-1}$ for the nonidentity automorphism of $K(\sqrt{73})/K$: in (2) it replaces $\iota$ by $[-1]\iota$. At a good $q$ of this comparison, $(73/q)=(219/q)(3/q)=-1$. For any $\mathbf F_q$-point where $R$ has unit reduction it follows that $R(X)^q=R(X)^{-1}$. Its reduced multiplicative value then has order dividing $q+1$, prime to $p$. The unit assertion in (4) pertains to the Néron logarithmic derivative summed over the original ratio grid and taken at the study place. Equation (6) still requires the first signed index in the numerator at the original centre.

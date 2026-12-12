# Every fixed auxiliary nebentypus with a prescribed even principal pair

**Proved.** Fix any integer $m>1$. Let $\chi$ be any even character modulo $m$, of conductor possibly smaller than $m$. For every sufficiently large prime $p$ in terms of $m$, and **each** character $\alpha$ modulo $p$ with $\alpha^2\ne1$, $\alpha(-1)=1$, there exists a normalized weight-two newform $g$ of level $tp^2$ for some $t\mid m$, with nebentypus induced by $\chi$, principal inertial pair $\alpha,\alpha^{-1}$ at $p$ and $L(g,1)\ne0$. In particular the conductor of $\chi$ divides $t$. The assertion includes complex characters and makes no self-duality assumption.

Use [the two-cusp calculation](R2119-one-steinberg-place-and-every-even-product-of-principal-types.md) with $M=p$, the auxiliary integer $m$ in place of the prime $s$, and character
$$
             \omega(d)=\bar\alpha(d)^2\chi(d)
                         \quad\text{on }\Gamma_0(pm).
$$
Let $H$ be its weight-two Poincaré series with seed $e(z)$. Write $A_j$ for its coefficients at infinity and $B_j$ for the coefficients of $H|_2\left(\begin{smallmatrix}1&0\\p&1\end{smallmatrix}\right)$ in $e(z/m)$. The translation of length $m$ at that cusp has trivial character. For $p\nmid j$ the estimates are
$$
                A_j=\mathbf1_{j=1}+O_m(jp^{-3/2}),\qquad
                B_j=O_m(jp^{-3/2}).                                \tag{1}
$$
Indeed, at infinity write each modulus $c$ divisible by $pm$ as $c_0 c_1$ with $c_1$ supported on the primes of $m$ and $(c_0,m)=1$. Summing trivially at $c_1$ and using the twisted Kloosterman estimate at $c_0$ bounds the finite sum by $c_1\tau(c_0)\sqrt{c_0}$. With the Bessel estimate the modulus sum is bounded by a constant times
$$
        \sum_{c_1\mid m^\infty} c_1^{-1}
                      \sum_{p\mid c_0}\tau(c_0)c_0^{-3/2}
                        \ll_m p^{-3/2}.
$$
At the other cusp, the bottom rows satisfy $p\mid c$, $d\equiv c/p\bmod m$, $(c,d)=1$. Thus $(c,m)=1$, and the extra character is fixed for each $c$. The second estimate follows exactly as for prime auxiliary level. The convergence argument cited there uses only the finite modulus and remains valid.

When transforming $H(a/p+iy)$, choose $d$ inverse to $a$ modulo $p$ with $d\equiv1\bmod m$. The character of the transforming matrix relative to the second cusp is $\omega(d)=\bar\alpha(d)^2$ since $\chi(d)=1$. The entire Gauss summation therefore stays the same. With $X=p\sqrt m$, writing $\eta_j=e(-jp^{-1}/m)\alpha(-jm^{-1})$ with inverses in the respective residue rings, this gives
$$
  L(H\otimes\alpha,1)
        =\sum_{j\ge1}\frac{\alpha(j)A_j-m\eta_j B_j}{j}
                                e^{-2\pi j/X}
        = e^{-2\pi/X}+O_m(p^{-1/2})
$$
by (1). No sign is used in this formula.

Decompose $H$ into old translates $f(dz)$ of normalized newforms of levels $tp$ with $t\mid m$, $d\mid m/t$. There are no other levels since $\alpha^{-2}$ is primitive at $p$. The central value of each translated twist is $\alpha(d)/d$ times that of $f\otimes\alpha$. At least one latter value is nonzero. The twist is new at exact level $tp^2$, since at $p$ the conductor-one principal series with ramified central character becomes the stated regular pair of conductor exponent two, and the twist is unramified elsewhere. Its nebentypus is $\chi$ as required.

The freedom to use a divisor $t$ is useful on the full marking. Pulling back the normalized differential with argument $z/(mp)$ gives a primitive frequency also at primes where $t$ has a smaller exponent than $m$.

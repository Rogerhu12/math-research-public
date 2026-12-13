# The sixth derivative of the original conductor-ninety function on untranslated primitive torsion is a normal basis for every unit-invariant angular row

Use the [original function $G$](2026-12-13-the-exact-symplectic-fourier-self-duality-of-the-original-elliptic-function-and-its-unit-at-every-nonzero-additive-frequency.md) on $A:y^2=x^3+225$ over $K=\mathbf Q(\sqrt{-3})$. Write $f=90$, $\Lambda=\Omega\mathcal O_K$ in the differential $dz=dx/(2y)$, and $t(d)=\overline{\epsilon(d)}$ for the old finite character of $\psi((d))=\epsilon(d)d$. Thus $t(u)=u$ for $u\in\mu_6$. If $\partial$ is the invariant derivation dual to $dz$, it is defined over $K$. The results below use the original torsion points themselves.

Let $N>1$ be supported on split rational primes outside a fixed finite set, let $F_N=K(A[N])$, and identify $H=\operatorname{Gal}(F_N/K)$ with $(\mathcal O_K/N)^\times$ through the original CM action. The full image follows from the Chinese remainder theorem on principal generators congruent to one at the fixed CM conductor. Fix a primitive label $S_0=\Omega/N$ modulo $\Lambda$, and put $S_a=[a]S_0$. Write $U=\mu_6\subset H$ and $H/U$ for its quotient.

1. The values $\partial^6G(S_a)$, one for each $a\in H/U$, form a normal basis of $F_N^U/K$. The same holds with $6$ replaced by any positive multiple of $6$.
2. The values of the **single fixed rational function** $\sum_{r=2}^{7}\partial^rG$ on all the primitive $S_a$ form a normal basis of $F_N/K$.
3. For $c:H/U\to K$ nonzero put $F_c(Z)=\sum_{a\in H}c(aU)G(Z+S_a)$. If $F_c(O)=0$, its order there is exactly six. This includes the integer representatives of nonconstant discrete logarithms, with or without subtracting their mean. For a single complex character of $H/U$ the same order assertion holds. At every good finite place outside a fixed set, the expansion in $t_0=-x/y$ belongs to $\overline{\mathcal O}_v[[t_0^6]]$ for integral weights, including residue characteristic dividing $N$.

## All complex resolvents

The old formula is $G(Z)=f^{-1}\sum_d t(d) E_1^*(Z+\Omega d/f)$ with the sum over the units modulo $f$. The completed zeta function scales by $u^{-1}$ under $u\in\mu_6$, so reindexing gives $G(uZ)=G(Z)$. For every $r\ge2$, the $r$th derivative of the zeta function is $(-1)^r r!$ times the absolutely convergent lattice sum of inverse $(r+1)$st powers. The linear completion disappears. Fix a complex character $\chi$ of $H$, not necessarily primitive. The Chinese remainder theorem in the old and new coordinates therefore gives
$$
 \sum_{a\in H}\chi(a)\,\partial^rG(S_a)
 =
 {(-1)^r r!\over f}\left({fN\over\Omega}\right)^{r+1}
 t(N)^{-1}\chi(f)^{-1}
 \sum_{(m,fN)=1}{t(m)\chi(m)\over m^{r+1}}.                 \tag{1}
$$
Here $m$ ranges over nonzero elements of $\mathcal O_K$. Indeed the lattice term with indices $d,a$ has numerator $Nd+fa$ modulo $fN$; the restrictions on the two indices are precisely coprimality to $fN$. The characters are extended by zero off the units.

The inner sum in (1) vanishes if $\chi(u)\ne u^r$ for some $u\in U$, by reindexing $m$ by $u$. If $\chi|_U=u^r$, the series is six times an imprimitive Hecke $L$-value at $s=(r+1)/2$. Its unitary ideal character on a principal ideal away from $fN$ is
$$
 (m)\longmapsto t(m)\chi(m)(|m|/m)^{r+1}.
$$
It is independent of the generator by the matching condition, and $K$ has class number one. The Euler product for $s>1$ converges absolutely and is nonzero. More precisely its absolute value is between $\zeta_K(2s)/\zeta_K(s)$ and $\zeta_K(s)$, since each Euler factor lies between $(1+\operatorname{Nm}(\mathfrak l)^{-s})^{-1}$ and $(1-\operatorname{Nm}(\mathfrak l)^{-s})^{-1}$ in absolute value. These bounds are independent of the character and all prime powers in the conductor. In particular every matching resolvent has absolute value comparable to $N^{r+1}$ for fixed $r$, uniformly in $N,\chi$. For $N=1$ the same computation with the trivial character shows $\partial^6G(O)\ne0$.

The group determinant of the conjugates of an element of an abelian Galois extension factors, up to sign, as the product of its character resolvents. This follows by taking the character basis of the complex group algebra. Its nonzero determinant is equivalent to normality, by the embeddings criterion for linear independence of the conjugates over $K$. For $r$ divisible by six, $\partial^rG$ is $U$-invariant. The quotient resolvents are $1/6$ times (1) for characters trivial on $U$, hence are all nonzero. For the second assertion each character of the full group matches exactly one of $r=2,\ldots,7$. This proves both normal-basis claims without requiring linear disjointness of an additional character-value field.

## The complete translated row at the origin

The equality $F_c(uZ)=F_c(Z)$ follows by permuting the labels. In the local parameter $t_0$ multiplication by $u$ is exactly $t_0\mapsto ut_0$, as follows from its action on $x,y$. Only powers divisible by six occur. Since $dz/dt_0$ equals one at the origin, the coefficient of $t_0^6$ equals
$$
                {1\over 6!}\sum_{a\in H}c(aU)\partial^6G(S_a).          \tag{2}
$$
Here the lower positive terms vanish and the constant is fixed under the change of parameter. The first assertion gives nonvanishing of (2) for every nonzero $K$-row; (1) gives it for an individual character. This proves the exact order claim. At a good place away from fixed old primes all the poles of $G$ are nonzero old torsion with order supported at $f$. The reduction of any $N$-torsion label has order prime to $f$, including when the residue characteristic divides $N$. Hence the section through every $S_a$ misses the pole divisor on the integral model. Translation gives integral Taylor coefficients and only finitely many integral terms are summed at each fixed level. For a formal point of parameter of valuation $d>0$ this gives a difference from the unshifted value of valuation at least $6d$.

The sixth-order coefficient concerns the variable on the original elliptic curve. Its complex resolvent has an absolutely convergent Euler product. The order of the study-prime angular measure at its trivial character and the finiteness of the whole original primary group still require control of the constant term of this translated row.

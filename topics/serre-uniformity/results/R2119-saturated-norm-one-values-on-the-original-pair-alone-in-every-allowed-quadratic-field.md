# Saturated norm-one values on the original pair alone in every allowed quadratic field

**Theorem (proved).** Let $X,w,K,n$ be as in the [simultaneous reversal theorem](R2119-complex-conjugation-and-simultaneous-reversal-on-all-oriented-cm-orbits.md), and let $P\in X(K)$ be an actual non-CM marked point with $P^c=wP$ and rational underlying curve $E$. Let $R$ be any real quadratic field, or any imaginary quadratic field ramified at some prime of $n$. Let $F$ be the third quadratic subfield of $KR$, with involution $\sigma$.

There are functions $f_i\in F(X)^\times$ with divisors supported on CM points such that
$$
                 u_i=\frac{f_i(P)}{f_i(wP)}\in R^\times,\qquad
                 N_{R/\mathbf Q}u_i=1,\qquad
                 v_{\mathfrak q_j}(u_i)=\delta_{ij}
$$
at suitably chosen primes of $R$ over distinct rational primes split completely in $KR$. In particular the [integral splitting](R2119-exact-quadratic-dichotomy-and-split-integral-evaluation-of-cm-divisors.md) can be obtained without any auxiliary comparison divisor or subtraction of an arbitrary constant on the original pair. For every $K$ one can take as coefficient field either of the two fixed fields $\mathbf Q(\sqrt{-3})$, $\mathbf Q(\sqrt{-7})$ different from $K$, giving real quadratic output.

If $R\ne K$ is imaginary unramified at the level, the same prescription of $F$ makes it totally real and unramified at the level. Then every CM-supported $f\in F(X)^\times$ has $f(P)/f(wP)=\pm1$ by the simultaneous reversal theorem. For $R=K$ this holds for rational functions over $\mathbf Q$.

## 1. Single-sided orbits

Use the local choices of §§2–3 of the integral splitting proof with the character of $R$, but omit §1 there altogether. Work over $X$, using the same underlying markings as on the twist, at primes $q$ split in $KR$. Let $x$ be a lift of the marked reduction of $P$ of order $\mathbf Z+q\operatorname{End}(E_q)$. For any element $g$ carrying $x$ to $x$ or $wx$, its action on the underlying CM curve is linear or conjugate-linear. Write $s=+1$ in the first case and $s=-1$ in the second.

At each split level prime the nonzero diagonal of $T_p$ forces the orientation change to be exactly $s$. At the possible dual-number prime $3$, the nonzero lower-left entry is preserved by units and negated by bar, so this statement holds even if $n$ is a power of three. The same determinant computation as there therefore gives
$$
                         \chi_R(g)=1.                               \tag{1}
$$
We also need to read the action on $K$, since $F$ has character $\varepsilon_K\chi_R$. Add the following local prescriptions. At each odd prime of the conductor of $K$ not yet specified use a nonzero nilpotent digit. At two when required use the normalized nilpotent congruence modulo eight. These prescriptions are compatible because $K$ is unramified at the level and the conditions elsewhere are identical for both characters. Consequently linear order units have trivial $K$-character, and bar contributes $\varepsilon_K(-1)=-1$. Hence
$$
                      \chi_F(g)=\varepsilon_K(g)=s.                 \tag{2}
$$
All prescriptions can be imposed at once by Serre openness and Chebotarev with arbitrarily deep congruences. Require $q$ large and good for all data in use.

Write $B_q$ for the effective divisor of the $F$-orbit of $x$. No element over $F$ carries $x$ to $wx$ by (2). Some element over $\mathbf Q$ does take $x$ to $wx$, by the rational case of simultaneous reversal, including for a nonmaximal order. It acts by $\sigma$ on $F$, so
$$
                           B_q^\sigma=wB_q,\qquad
                    B_q\cap wB_q=\varnothing .                     \tag{3}
$$
By the ordinary deformation argument in the linked integral splitting proof, at the chosen place over $q$ the section $P$ has intersection one with $B_q$ and zero with $wB_q$. This uses all $q-1$ primitive Serre–Tate parameters in a single inertia orbit. Thus $P-wP$ has intersection **one** with $B_q$. Using $B_q-wB_q$ instead would double this number.

## 2. Integer relations before reversing

Choose successive primes avoiding intersections of $P,wP$ with earlier orbits. The classes of the $B_q$ in $\operatorname{Pic}(X_F)$ generate a finitely generated group: take degree, and use the injection of degree-zero classes into the Mordell–Weil group. Thus each sufficiently late $B_q$ is equivalent to an integral combination of a fixed finite initial segment, including the degree requirement. Take functions over $F$ realizing the differences. For each such function (3) gives $f^\sigma=\lambda\,w^*f$ for some $\lambda\in F^\times$.

For $u=f(P)/f(wP)$ the two elements of $\operatorname{Gal}(KF/\mathbf Q)$ changing just one of $K,F$ both send $u$ to $u^{-1}$. This proves the field and norm assertions. The vertical fibre cancels between the two sections. After omitting the initial primes the valuations are triangular with diagonal one, so integral elimination using earlier functions yields the identity. In particular this works also modulo squares. No claim of bounded conductor for the functions or the values is used.

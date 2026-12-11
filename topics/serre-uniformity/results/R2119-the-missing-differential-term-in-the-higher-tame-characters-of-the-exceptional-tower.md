# The missing differential term in the higher tame characters of the exceptional tower

Keep [the two-block hypotheses and notation](R2119-two-full-cyclic-blocks-of-actual-points-at-every-depth-of-the-exceptional-prime.md). Let $n=p+1$, $K=K_m$, $L=K_{m+1}$, $B=B_m=nS$, $S=(p^m-1)/(p-1)$, $e_L=np^m$, and $\sigma=\tau^{p^{m-1}}$, $\Delta=\sigma-1$. Let $\theta$ be the character of the tame subgroup $I$ of order $n$ on a uniformizer of $L$ modulo its square. Use $\mathbf F_p$-isotypes indexed by $\{\theta^j,\theta^{-j}\}$, counting a repeated character just once.

Let $A$ be an actual completed sibling point of the two-block construction, allowing integral combinations of its tame translates, with fixed auxiliary last-edge type $W_l$. Project it onto the indicated isotype by the integral tame idempotent. Suppose its multiplicative Kummer value is the restriction of a unit class $\beta$ over $K$ of **exact depth** $j$ (unit filtration modulo $p$-th powers), where either
$$
  2\le j\le n/2,\quad m\ge1,\qquad\text{or}\qquad j=n,\quad m\ge2.
$$

**Theorem.** The unique additive lift over $L$ of $\Delta^{p-2}\kappa_p(A)$ has break
$$
               B-j\quad (2\le j\le n/2),\qquad
               B\quad (j=n).
$$
The full top operator $(\tau-1)^{d_m-1}$ is nonzero on the localized Kummer class. Thus each indicated isotype realized at depth $j$ supplies $\dim_{\mathbf F_p}\{\theta^{\pm j}\}$ further blocks of length $d_m=(p-1)p^{m-1}$ on the multiplicity space of $W_l/p$, simultaneously for inequivalent isotypes. Here the dimension means two except for $j=n/2,n$, when it means one. This is a criterion on the unit values. Its proof includes the case where the leading derivative in the cyclic iteration vanishes.

## 1. A uniformizer with a nonzero correction

The different exponent of $L/K$ is
$$
                        (p-1)(B+1)=e_L-2.
$$
Thus $\operatorname{Tr}\mathfrak m_L^a=\mathfrak m_K^{\lfloor(a+e_L-2)/p\rfloor}$ by the definition of the inverse different. At $a=n,n+1$ the exponents are $e_K,e_K+1$. Choose $\varepsilon$ of order $n$ with trace $p$ and average it over $I$. Its order is still $n$ by the second trace formula. Solve
$$
                          (\sigma-1)v=1-\varepsilon
$$
in the additive field by the trace-zero criterion and average again. We may subtract elements of $K$ until the leading order of $v$ is prime to $p$. Indeed any leading term at $p$-divisible order can be matched in $K$ by total ramification, with averaging preserving the match. This process terminates because a difference has order at least the input order plus $B$. At an order prime to $p$ the increase is exactly $B$, so $v_L(v)=-B$.

Starting with a tame eigenuniformizer, write $v=\xi u^{-B}$ for another eigenuniformizer $u$, with $\xi$ a Teichmüller unit. This is possible by taking the unique principal $(-B)$-th root, since $B$ is a multiple of $n$ prime to $p$. Eigenuniformizers exist by tame averaging. Write $\varepsilon=\varepsilon_0 u^n+\cdots$ with residue coefficient $\varepsilon_0\ne0$, and $c=-1/(B\xi)$ on reduction. Expansion of
$$
               \sigma u/u=\big(1+\xi^{-1}(1-\varepsilon)u^B\big)^{-1/B}
$$
gives for an integer $a>0$, modulo order $a+B+n+1$,
$$
    (\sigma-1)u^a
       \equiv ac\,u^{a+B}
          \left(1+
              \left(-\varepsilon_0+\mathbf1_{m=1}\frac{a+1}{2}c\right)
                                                    u^n\right). \tag{1}
$$
Residue coefficients suffice at this precision since $e_L>n$. The quadratic binomial term contributes only when $B=n$, i.e. $m=1$, and then $B=1\bmod p$. In particular at $a=-1\bmod p$ the correction relative to the first term is **always** $-\varepsilon_0\ne0$. At $a=0\bmod p$ both displayed terms vanish.

## 2. The order and tame support before iteration

Use $q:\mathcal A\to\mathcal B$ and $h:\mathcal B\to\mathcal A$ of the two-block calculation. As there, divide breaks after adjoining $\mu_p$ by the common tame index $(p-1)/2$. The break for $\beta$ on $K$ is
$$
                    p e_K/(p-1)-j=B+n/(p-1)-j<B.
$$
It stays unchanged on $L$. Normalizing $A=A_0+hT$ exactly as in §3 there gives
$$
                    v_L(A_0)=2p^{m+1}/(p-1)-(B+n/(p-1)-j)
                              =p^m+j .
$$
This is prime to $p$. The order of $\Delta A_0$ is $2pS+1+j$, **above** the threshold $2p^{m+1}/(p-1)$ for the output of $h$, so its inverse under $h$ has order $2S+j-1$. As $B+1>2S+j-1$ in the asserted ranges, the term $\Delta T$ cannot change the leading order. Thus for the actual point
$$
                     \Delta A=hY,\qquad v_L(Y)=k=2S+j-1 .        \tag{2}
$$
The inverse is unique since $\mu_p(L)$ is trivial.

Here and in the iteration use integral coordinates linearizing the tame action and the Teichmüller scalars from $\mathbf Z_p^\times$. One can average a parameter over the two commuting groups of order prime to $p$, with the inverse of the respective tangent character. For the semilinear tame action the tangent residue character lifts to the roots of unity in the unramified base, and the averaged parameter retains a unit derivative. The coordinates can be taken over $K_1$: the formal factors descend with their actions by the good integral model there, and the tame subgroup maps isomorphically to the tame action on $K_1$. The first nonlinear group-law terms have total degree at least $p$ by the scalar action. Both isogenies are odd in these coordinates.

On parameters of points the tame action has the form
$$
  X(gP)=\theta(g)^{-p^m}gX(P),\qquad
  Y_{\rm par}(gQ)=\theta(g)^{p^m}gY_{\rm par}(Q).
$$
Indeed a rational generator of the kernel of $q$ has order $p^m$ on $\mathcal A$, fixing the first weight. The second follows from the unit degree-$p$ coefficient of $q$ and $p=-1\bmod n$. In particular this coefficient is invariant under the tame action, so it belongs to the unramified base. The difference $\Delta$ commutes with $I$, hence $Y$ has the chosen isotype by uniqueness. The expansion of its parameter modulo order $k+n+1$ is additive since $pk>k+n$. Since $k+p^m=j\bmod n$, the only shifts from $k$ permitted in this expansion are
$$
                 0,\quad n,\quad n-2j\quad\text{if }0<n-2j<n.  \tag{3}
$$
Indeed each residue coefficient may be represented by an unramified lift and the action on $u$ is exactly diagonal. Formal subtraction may also be replaced by ordinary subtraction in (1) throughout the following computation. The error is divisible by the ordinary difference times terms of order at least $(p-1)k>n$, since the nonlinear part vanishes on the diagonal and begins in degree at least $p$.

## 3. The coefficient after the vanished leading term

Set $R_0=\Delta^{p-3}Y$ and
$$
                  d=k+(p-3)B=p^{m+1}-B-n+j .
$$
We calculate through order $d+n$. At each step all errors of relative order greater than $n$ remain so, measured against the expected increase $B$ per step, even when a leading coefficient vanishes. Formula (1) computes this filtered iteration over the residue field.

For $j=n$ we have $k=2\bmod p$. All $p-3$ leading factors are nonzero, so $R_0$ has order $d=p^{m+1}-B$ prime to $p$. Its additive $q$-Kummer character has break $B$ by the two-block calculation.

Suppose $2\le j\le n/2$. In characteristic $p$ the $p-3$ consecutive leading multipliers starting at exponent $a$ have nonzero product precisely when $a=1,2,3\bmod p$, since $B=1\bmod p$. A positive shift $n-2j$ in (3) starts at $2-j\bmod p$, so its leading product is zero. The shift $n$ starts at $j+2\bmod p$, also giving zero. Neither can use (1)'s correction within the required precision.

For the original term, starting at $k=j+1\bmod p$, the coefficient at order $d$ is nonzero precisely for $j=2$. At order $d+n$ there is **exactly one** nonzero contribution. It uses the correction in (1) at the step whose input exponent is $-1\bmod p$. That step occurs exactly once, including as the last step when $j=2$. Since $n=1\bmod p$, inserting the correction there skips the zero multiplier. An earlier insertion instead reaches zero before the end, and any later insertion already has a zero factor. The surviving coefficient is nonzero by $\varepsilon_0\ne0$ in (1).

For $j>2$ the first nonzero order is now $d+n=p^{m+1}-B+j$ prime to $p$. At $j=2$, $d$ is divisible by $p$ and one removes the leading term by subtracting $q(tu^{d/p})$ for an appropriate unramified Teichmüller $t$. There is no other term of this image through order $d+n$. Indeed the linear term has order
$$
              (p-1)p^m+d/p=p^{m+1}-(B+p-1)/p>d+n
$$
and the terms of degrees below $p$ have coefficients divisible by the derivative. The coefficient of degree $p$ is unramified, and above degree $p$ the first possible degree is $2p-1$ by scalar equivariance. Also $(p-1)d/p>n$. Formal subtraction has the same effect here as ordinary subtraction to this precision. Thus the additive character in this case is also measured by the prime-to-$p$ order $d+n$. The break is $B-j$ throughout the middle range, as claimed. The inclusion into full Kummer cohomology is injective and the class represents $\Delta^{p-2}\kappa_p(A)$ since $hq=[p]$.

## 4. Descent, including the critical jump

As in §3 of the two-block theorem, the additive character on $L$ is a restriction of a character $\delta$ on $K$ by the integral wild trace and the nontrivial $W_l/p$ action. Write
$$
          (a_1,a_m)=(n-j,B-j)\quad(j\le n/2),
                    \qquad (a_1,a_m)=(n,B)\quad(j=n).
$$
Its restriction has break $a_m\le B$. Any descent has break at most $B$ by Herbrand. When $a_m<B$, if necessary subtract a multiple of the character of $L/K$ to make the descent have break exactly $a_m$. Indeed on upper groups of index strictly between $a_m$ and $B$ the character factors through the same cyclic quotient of order $p$, with compatible multiples on the nested groups, and at indices below $B$ the subgroup numbering for $L/K$ has slope one. At $a_m=B$ the descent already has break $B$.

Inclusion from $K_1$ to $K_m$ induces an isomorphism of the unit graded pieces modulo $p$-th powers at depths $a_1,a_m$. Indeed $a_1,a_m$ are prime to $p$ and the common normalized Kummer break
$$
             p e_1/(p-1)-a_1=p e_m/(p-1)-a_m
$$
is positive and below $B_1=n$. It therefore does not change in the intervening tower after tame cyclotomic base change. This identifies the exact depth by the same leading-term removal as in §4 of the two-block theorem. Deeper units map to deeper units or zero by the same argument, since their nonzero Kummer breaks are smaller. Both graded pieces have the full common residue dimension. Hence the dual map, corestriction of characters, identifies the graded pieces of these breaks.

For $a_1<n$ the corestricted character is nonzero even after restriction to $L$, as the sole degree-$p$ subextension of $L/K_1$ has break $n$. For $a_1=n$ we must check the kernel. On the graded piece at $B$ the line given by $L/K_m$ maps to the line of $K_2/K_1$ at $n$. This follows by transfer in the cyclic group $\operatorname{Gal}(L/K_1)$: a generator maps to its $p^{m-1}$-st power. But the leading class of $\delta$ cannot lie on the first line, since subtraction would give a lower-break descent whose restriction still has break $B$. Thus its corestriction survives here too.

Finally $(\tau-1)^{d_m-1}$ produces exactly this restriction of the corestriction, as in §4 of the two-block theorem. On the source the tame projection was made by an integral idempotent, and all operators commute with the tame and auxiliary actions. The block assertion follows from the same multiplicity-space argument. The freedom of changing a descent by the cyclic extension character has no effect on this conclusion.

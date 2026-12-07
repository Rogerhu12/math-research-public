# The complementary coefficient reads the same complete square, and the canonical Frobenius graph recovers the native derivative

Use the [fixed quadratic CM pair](2026-12-07-two-reciprocal-complete-sources-on-the-quadratic-twists-by-plus-and-minus-506.md) and all the notation in [the full first Cartier square](2026-12-07-the-fixed-complementary-scalar-and-the-third-quartic-coefficient.md). In particular $a_0=21d,\ b=112d^2,\ d=506$, $P(t)=1+at^2+bt^4$, $h=1/w=P^{-1/2}$, $I' = h$, $\Delta=a_0^2-4b$, $D=(\partial_a\mathscr H)(a_0)$ is a unit at good large inert $p$, $q=p^2$, $M=q-1$, and $\kappa=5/(14d)$. Denote invariant differentiation by $\partial$ to distinguish it from $D$. One may use the reciprocal relation on the common model on the simultaneous ray of the preceding note. Each individual coefficient reduction and the local graph calculation apply in the respective native coordinate. Let $m_*=p-1+2M$ and $G(z)=\partial\log\Phi(t(z))=\sum f_nz^n$.

## Two coefficients on the same square

Set $K=Y(t)/t$, $K_2=-a_0/6$ and $J=\partial_t\log\phi$. Write $Y=T(t)h(t^p)+g_0(t^p)$ as in the preceding note. If $W_j=C_{p-1}(JT^j)$, define
$$
 W(u)=h(u)^2 W_2(u)+2h(u)g_0(u)W_1(u)+g_0(u)^2\sigma J(u).
$$
On either curve with $s=\dim\operatorname{Sel}_p(E/\mathbf Q)\ge3$ one has
$$
 f_{m_*}\equiv [z^{2p}](W/h)(t(z))\pmod p.                       \tag{1}
$$
The first source has rank at least two and the second rank at least three; a hypothetical infinite primary group has $s\ge4$ or $5$ respectively. Indeed the [two integral rows](../results/R1262-the-entire-selmer-determinant-and-both-integral-native-coefficient-windows.md) give $v_p(f_{p-1})\ge s$ and $v_p(f_{p-1+M})\ge s-1$. In the passage from $G(z)$ to $G(\ell(Y))$ at $m_*$ the only other source terms have precisely these two indices: the single-step denominator has valuation at most one and the double-step denominator at most two, as follows from the scaled logarithm. Both vanish modulo $p$ under the stated bound.

Now $\ell'\equiv1\bmod p$. Lagrange inversion at $m_*$ gives the coefficient of $t^{m_*}$ in $J K^{-(m_*+1)}$. Since $m_*+1=p+2q-2$, this is
$$
 \left([t^{2q+p-1}]-2K_2[t^{p-1}]\right)\frac{JY^2}{K(t^p)}
   =\left([u^{2p}]-2K_2[u^0]\right)\frac{W(u)}{K(u)} .
$$
Through degree $2p$ one has $K(u)=I(u)/u$. In the residue after $z=I(u)$ the factor $t(z)^{-2p}$ is $z^{-2p}+2K_2+O(z^{2p})$ modulo $p$; the subtracted constant cancels its second term. This proves (1). The preceding first-window third coefficient reads $[z^{3p-1}](W/h)(t(z))$ on this very same function. Replacing $g_0$ by $g_0+\lambda u^p$ changes the second-window expression by twice $\lambda$ times $[Y^{p-1+M}]G(\ell(Y))$ and $\lambda^2\sigma J(0)$. The former vanishes if $s\ge2$ by the two row bounds applied to its single lower step; the latter is zero in characteristic zero. Hence both readers permit the same choice $g_0=-Z^\natural(I)/(\Delta D)$ when their first-window lower gate also holds.

The two polynomial terms in $W_2$ remain in (1). In the simultaneous reciprocal coordinates their coefficients are
$$
 B_\pm=-c^p[t^{p-1}]J_\mp T^2,\qquad
 A_\pm=-c^{-p}[t^{3p-1}]J_\mp T^2,\qquad c^2=b .
$$
The second identity follows by comparing $u^{-2}$ in $W_{2,+}(1/(c^p u))=-c^{-p}u^{-2}W_{2,-}(u)$; the proper part on the right starts at a lower power of $u$ in this comparison. They contribute $D^2[z^{2p}]h(t(z))(A_\pm+B_\pm t(z)^2)$ to $D^2 f_{m_*}$.

## The complete characteristic-zero division by $2p$

Lift the Frobenius permutation of all the old marks to their fixed number field at an unramified place. Use its conjugate of the complete function in this paragraph, writing $F=\log\phi_a(t)$ in the normalized branch through zero, and writing $t_i(a)$ for these flat tame marks with signed coefficients $m_i$. Their velocities $v_i=\partial_a t_i$ and accelerations $v_i'=\partial_a^2t_i$ are algebraic, defined before specializing the curve. At $a=a_0$ set $\lambda=[z^p]Z/\Delta$, and extend $\lambda,\kappa$ as constants for this calculation. Put
$$
 d(z)=\kappa z+\lambda z^p,\quad
 \nabla=\partial_a\big|_z+d(z)\partial_z,\quad
 v=\nabla t=\frac{d-I_a}{h},\quad
 U=h\sum_i m_i\frac{(v-v_i)^2}{t-t_i}.
$$
At the CM fiber $v=-Z^\natural/(\Delta h)$. Thus $U$ reduces to precisely the proper part of $D^2(W/h)(t(z))$. Its coefficients through $2p$ are integral by the regularization and the integrality of the inverse of $I$ in this range; write all end terms separately as above. Differentiation in characteristic zero gives the identity
$$
 \partial_z U=(\partial_z\log h)U+
       \nabla^2 F+2(\partial_t v)\nabla F+
       \sum_i m_i\frac{v_i'-\nabla v}{t-t_i}.                    \tag{2}
$$
To check it, the $t$-independent normalization in the sum $F=\sum_i m_i\log(t-t_i)+\mathrm{const}$ has vanishing $a$ derivatives by pairing opposite roots. Apply $\nabla$ twice, then compare with $\partial_t\sum m_i (v-v_i)^2/(t-t_i)$. Both give the same negative double-pole term, with the displayed simple-pole difference. Finally $\partial_z=h^{-1}\partial_t$ at fixed $a$. In particular the $z^{2p-1}$ coefficient of the **sum** on the right of (2) is $2p[z^{2p}]U$. It is integral and divisible by $2p$. Taking its quotient first and then reducing is valid, without asserting that each summand may separately be divided integrally.

If $f_n^\sigma$ denotes the input coefficient for these Frobenius-conjugate marks, the contribution from $\nabla^2 F$ before this last division is exactly
$$
 \frac{(\partial_a+\kappa(2p-1))^2 f^\sigma_{2p-2}}{2p-1}
 +2\lambda\,\partial_a f^\sigma_{p-1}
 +\kappa\lambda(3p-1) f^\sigma_{p-1}
 + p\lambda^2 f^\sigma_0 .                                      \tag{3}
$$
This follows by acting on each $f_{n-1}^\sigma z^n/n$, allowing the operator $\lambda z^p\partial_z$ zero, one or two times. In particular $\partial_a^2 f^\sigma_{2p-2}$ alone is not the complete quotient. Under the infinite-primary hypothesis the $f^\sigma_{p-1}$ term vanishes even after dividing by $2p$, since $v_p(\lambda)\ge-1$. The derivative term and the remaining terms in (2) must still be accounted for.

## All centered sections on the canonical Frobenius graph

There is a direct global identity that decides what happens if one tries to remove $Z^\natural$ by its marked algebraic Frobenius graph. Put $S=\Delta D T/w^p$, so $dS=\Delta D\,dt/w$ and $S(Q_i)=\sigma(a_{2Q_i-B_0})$. This is the canonical marked value from the [four-pole primitive](2026-12-07-the-entire-high-quartic-coefficient-as-one-normal-derivative.md). For every $0\le k\le p-1$ one has the identity of rational functions on the whole curve in characteristic $p$
$$
 w^{-p(k-1)}\sum_{j=0}^k\binom{k}{j}(-T)^{k-j}W_j(t^p)
   =\frac{\partial^{\,p-1-k}(wJ)}{(p-1-k)!}.                    \tag{4}
$$
Use a generic point with parameter $t$ and neighbor parameter $X$. The numerator before the $w$ factor is
$$
 \operatorname{Res}_{X=t}
 \frac{J(X)(T(X)-T(t))^k\,dX}{(X-t)^p}.
$$
Indeed the $(p-1)$st Hasse derivative is $W_j(t^p)$ for each term, by Lucas's congruence, or by expanding in the translation variable. In the local invariant logarithm $\theta$ through degree $p-1$ one has $X-t=w(t)\theta+O(\theta^2)$ and $J(X)dX=(wJ)(P+\theta)d\theta$. The relation $dT=w^p\,d\theta$ gives $T(X)-T(t)=w(t)^p\theta+O(\theta^p)$; all needed denominators in this truncated logarithm are units. Also $(X-t)^{-p}=w(t)^{-p}\theta^{-p}+O(1)$. Taking the residue proves (4) at the generic point, hence in the function field. This proof includes both polynomial terms in $W_2$.

In particular the complete quadratic section after centering is $-2\partial^{p-3}(wJ)$, the complete linear section is $\partial^{p-2}(wJ)$, and $W_0(t^p)=J(t)^p$ for this logarithmic derivative. At each old mark the quadratic function has precisely the canonical negative part $m_i\theta^{2-p}$ in its local invariant parameter. There is no remaining independent contribution supported at the four ramification points. Indeed the result also follows from the local principal parts; (4) gives the entire function directly.

The relation $Y=T/w^p+g_0(t^p)$ means that substituting $t^p$ in $W/h$ gives, identically through the two prescribed orders (and in fact whenever the formal expression is defined),
$$
 (W/h)(t^p)
   =-2\partial^{p-3}(wJ)+2Y\partial^{p-2}(wJ)+Y^2(wJ)^p .        \tag{5}
$$
Here $Y$ is the strict parameter at the generic expansion through $O$. In the strict parameter $\partial=d/dY$ modulo $p$, and the relevant orders are $2q$ and $3q-p$. Both are divisible by $p$. At either order the middle term vanishes by the falling-factorial coefficient and the last term by its residue class. In the first term $-2(p-3)!=1\bmod p$ recovers precisely the original coefficient. The formal substitution reads the desired orders because $I(t)$ and the strict coordinate agree below degree $q$, and at the two orders in the substituted expression only its Frobenius through degree $3p-1<q$ is used. Thus replacing the regularized lift by this canonical algebraic graph, including its compensating terms, returns the same original test. Equation (2) retains the characteristic-zero normal comparison with the two-curve end contributions.

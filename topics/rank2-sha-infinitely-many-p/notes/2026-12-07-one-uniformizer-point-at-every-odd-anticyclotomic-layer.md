# One primitive local point at each odd layer detects every depth of the original signed second coefficient

Use $\Phi=K_p$, $K=\mathbf Q(\sqrt{-3})$, $q=p^2$, $\mathcal O=\mathcal O_\Phi$ and the local anticyclotomic layers $\Psi_n$. Take one of the rank-two curves at $37$ and sufficiently large inert $p$ in the [original integral-depth criterion](2026-12-07-the-full-second-anticyclotomic-elliptic-unit-at-every-integral-depth.md). Use BKO's dual-presentation elliptic-unit class $z_{j,n}$ and the compatible local generator $v_{+,0}$. Set $b_j=[t^2]\mathscr L_j$. At depth $n$ let $D_{2,n}=\sum_{i=0}^{p^n-1}\binom i2 \gamma^i$. Then $D_{2,n}z_{j,n}\equiv b_j\operatorname{res}v_{+,0}\bmod p^n$ locally. This note lets a single actual point test this identity at every odd layer, with a known precision loss and with no second global Euler system.

## The leading formal trace at odd layers

Write $n=2s+1$, $e=p^n$, $A=q^s$ and $b=1+(e-1)/(p-1)$. The different of $\Psi_n/\Phi$ has exponent
$$
 d=\sum_{i=1}^n(i+1)(p^i-p^{i-1})=(n+1)e-b .
$$
Indeed its characters of exact order $p^i$ have conductor $p^{i+1}$; apply the conductor-discriminant formula. For each $m$ the trace ideal of $\mathfrak m_{\Psi_n}^m$ is $p^{\lfloor(d+m)/e\rfloor}\mathcal O$, by the inverse-different definition. Note $A<b\le2A$.

For this proof one may work in the Honda Lubin–Tate frame with logarithm $\ell(X)=\sum_{k\ge0}(-p)^{-k}X^{q^k}$. The functional equation $\ell(X)=X-p^{-1}\ell(X^q)$ gives the integral Lubin–Tate formal group for $-p$ by the formal functional-equation lemma. It is integrally isomorphic to the formal group of the good CM curve at this inert prime. Thus having a uniformizer as parameter is independent of this frame. For every $X\in\mathfrak m_{\Psi_n}$ the trace-ideal bound gives
$$
 \mathrm{Tr}_{\Psi_n/\Phi}\ell(X)
 \equiv(-p)^{-s}\mathrm{Tr}_{\Psi_n/\Phi}(X^A)\pmod {p^{s+2}}.       \tag{1}
$$
For $k<s$ the valuation lower bound is at least $n-k\ge s+2$. At $k=s$ it is $n-s=s+1$. For $k=s+i$, $i\ge1$, it is $n+p^{2i-1}-(s+i)\ge s+2$. The infinite sum converges and these bounds tend to infinity. Write $X=c\varpi+O(\varpi^2)$ for a uniformizer $\varpi$, where $c$ is zero or a Teichmüller unit in $\Phi$. Then $X^A\equiv c\varpi^A\bmod\mathfrak m^b$, since $A$ is a power of $q$, $2A\ge b$, and the mixed binomial terms are divisible by $p$. Thus the residue of the left side of (1) divided by $p^{s+1}$ is $\mathbf F_q$-linear in the first parameter digit.

This linear functional is nonzero. Indeed BKO's integral local point $c_n^-=\omega_n^+v_{-,n}^{\perp}$ has trace $p^{\lfloor n/2\rfloor}c_0^-$ because $\omega_n^+(1)=p^{\lfloor n/2\rfloor}$. The point $c_0^-$ generates the formal points over $\Phi$, with logarithm generating $p\mathcal O$. See [Burungale–Kobayashi–Ota, Definition 2.4, (2.13), Theorem 2.7](https://doi.org/10.1017/S147474802300021X). It follows that **every point $Q_n$ with uniformizer as parameter** has trace generating $p^s\widehat E(\mathfrak m_\Phi)$. This gives the exact valuation at every odd $n$, independent of the choice of the uniformizer.

One algebraic choice in the original Weierstrass model is available. Take $L_n=\Phi(E[p^{n+1}])$ and a primitive Lubin–Tate division point $A_n$. Its parameter $-x(A_n)/y(A_n)$ is a uniformizer of $L_n$. Its field norm $\varpi_n$ to $\Psi_n$ is a uniformizer because $L_n/\Psi_n$ is totally ramified. On $E:y^2=x^3+B$ choose the root $X\equiv1\bmod\mathfrak m$ of $X^3-X^2+B\varpi_n^6=0$, which exists uniquely by Hensel. Then $Q_n=(X/\varpi_n^2,-X/\varpi_n^3)$ has precisely that parameter. The point is algebraic over the number field of the division points (the chosen norm is a product of their conjugates and this last equation is cubic).

## Reading the one original elliptic unit

Take the local Tate pairing, ordered as (point, dual elliptic-unit class). Projection to $\Phi$ gives
$$
 (Q_n,D_{2,n} z_{j,n})_{\Psi_n}
       \equiv b_j(\mathrm{Tr}_{\Psi_n/\Phi} Q_n,v_{+,0})_\Phi
          \pmod {p^n}.                                               \tag{2}
$$
The rightmost pairing is $p^s$ times a unit of $\mathcal O$ by (1), BKO Lemma 2.3 and the normalized opposite generators of Lemma 3.15. Thus (2) determines $b_j\bmod p^{s+1}$ after dividing its known nonzero normalization. In particular a nonzero symbol at any such layer suffices for finiteness of the whole usual primary group.

For a native smoothed elliptic-unit class, (2)'s left side can be computed over $L_n$ as one local reciprocity action. Write $z_{j,n}=\mathrm{cor}_{L_n/\Psi_n}(\mathrm{Kum}(U)\otimes v')\bmod p^n$, with $v'$ a basis of $T_j^\vee/p^n$ and $U$ the actual semilocal sum including all conjugates, as in [the six-place calculation](2026-12-07-opposite-signed-elliptic-units-and-their-six-local-brauer-invariants.md). Replace $U$ by
$$
 U^{(2)}=\sum_i\binom i2\psi_j(\tilde\gamma^i)^{-1}\tilde\gamma^i U
$$
in the multiplicative group tensored with $\mathcal O/p^n$, with any lift of $\gamma$ to $\mathrm{Gal}(L_n/\Phi)$. Evaluate the local Artin map on $U^{(2)}$ and its action on one point $W$ with $p^n W=Q_n$. Pair $(\mathrm{Art}(U^{(2)})-1)W$ with $v'$, linearly extending over the coefficients. This is the left side of (2) by the Kummer definition of the local invariant and the cup projection formula, with the Artin convention fixed by that pairing. No division by a ramification degree is involved. The full local extension $L_n(W)/L_n$ has Galois group $E[p^n]$: $Q_n$ with primitive parameter is not $p$-divisible in $E(\Psi_n)$ (the reduction has no $p$-torsion and $[p]$ raises positive parameter valuation). The restriction of its mod-$p$ Kummer class to $L_n$ is injective, since the abelian group $\mathrm{Gal}(L_n/\Psi_n)$ has a central tame unit acting without fixed vectors on $E[p]$. The nonzero Kummer image mod $p$ is stable under $\mathbf F_q^\times$ and hence equals $E[p]$. Surjectivity modulo $p$ implies surjectivity at $p^n$. What remains open is whether the particular weighted unit $U^{(2)}$ acts nontrivially for infinitely many $p$ on one of the two rank-two curves.
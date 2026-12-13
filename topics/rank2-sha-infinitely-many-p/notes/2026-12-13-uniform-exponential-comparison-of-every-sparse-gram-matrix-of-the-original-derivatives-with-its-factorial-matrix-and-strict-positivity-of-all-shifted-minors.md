# Uniform exponential comparison of every sparse Gram matrix of the original derivatives with its factorial matrix and strict positivity of all shifted minors

Use the fixed rational $J_n=\partial^nG_0(O)$ on $A:y^2=x^3+225$. In the real period convention write $b=(90/\Omega)^6>0$, and choose the fixed real nonzero $a$ so that
$$
    J_{6n}=a b^n(6n)!\mathscr E_{6n},\qquad
    \mathscr E_{6n}=\sum_{\mathfrak l=(d),\,(\mathfrak l,90)=1}
                                      t(d)d^{-6n-1}\qquad(n\ge1).
$$
This is the [original absolutely convergent derivative formula](2026-12-13-one-positive-rational-sequence-has-every-original-ordinary-order-as-an-exact-denominator-slope-and-a-simultaneous-smooth-part-threshold.md). Put $M_n=J_{6n}/(a b^n)$. There are absolute $C,c>0$ depending only on the fixed source such that, for every sufficiently large integer $s$ and **every** finite set $I$ of distinct nonnegative integers, the following inequalities of real quadratic forms hold:
$$
 (1-Ce^{-cs})\,[(6(s+i+j))!]_{i,j\in I}
 \ \preceq\ [M_{s+i+j}]_{i,j\in I}\
 \preceq (1+Ce^{-cs})\,[(6(s+i+j))!]_{i,j\in I}.                    \tag{1}
$$
Both constants are independent of the largest index and the size $m=|I|$. The determinant ratio lies between $(1-Ce^{-cs})^m$ and $(1+Ce^{-cs})^m$. In particular if two $m$-element sets have the same sum, their two genuine determinants divided by their corresponding factorial determinants give a positive **rational** relative ratio with absolute logarithm $O(m e^{-cs})$; all period powers cancel. More generally the cancellation requires just equality of $ms+2\sum_{i\in I}i$ between the two blocks of the same size.

There is one fixed $s_0$ such that for $s\ge s_0$ **all** minors $[M_{s+i+j}]_{i\in I,j\in J}$ with equally many increasingly ordered nonnegative row and column indices are strictly positive. For fixed $s\ge s_0$ the consecutive leading determinants
$$
        \Delta_m=\det_{0\le i,j<m}
             \frac{J_{6(s+i+j)}}{(6i)!(6j)!}
$$
are nonzero rational numbers. Their logarithmic heights are $O_s(m^2)$, and there is an integer $B_s$ independent of $m$ such that $B_s^{m^2}\Delta_m$ is an integer. This last denominator statement uses two actual algebraic formal parameters on $A$.

## A real integral of the original CM character

For each ideal in the derivative formula choose the unique generator with $|\arg d|<\pi/6$. The boundary rays consist of unit multiples of $\sqrt{-3}$ times rational integers and hence cannot occur for ideals prime to $90$. Conjugate ideals now have conjugate generators, and the series
$$
                  h(t)=\sum_{\mathfrak l}t(d)e^{-dt}\qquad(t>0)
$$
is real. It is $O(1+t^{-2})$ near zero by counting lattice points and using $\operatorname{Re}d\ge(\sqrt3/2)|d|$. The unit ideal contributes $e^{-t}$ and every other allowed norm is at least seven. Thus for fixed $\delta>0$ sufficiently small,
$$
                  h(t)=e^{-t}+O(e^{-(1+\delta)t})\quad(t\ge1).
$$
The Laplace integral and absolute convergence give
$$
                    M_n=\int_0^\infty t^{6n}h(t)\,dt\qquad(n\ge1).
                                                                         \tag{2}
$$
The density $h$ is permitted to have either sign on the bounded part of the line.

## A uniform estimate for every polynomial

For all $T\ge1$ and every polynomial $P$ one has
$$
       \sup_{0\le t\le T}|P(t^6)|^2
              \le e^{C_1T}\int_{2T}^{\infty}|P(u^6)|^2e^{-u}\,du.    \tag{3}
$$
Here it is essential that the constant be independent of the degree. Set $A=(2T)^6$ and consider in the upper half-plane
$$
 F(z)=\frac{z}{(z+i)^2}\exp(-2(1-iz)^{1/3}) P(A+z^2),
$$
with the principal cube root. This function decays on upper semicircles at infinity for each polynomial, since $\operatorname{Re}(1-iz)^{1/3}\gg(1+|z|)^{1/3}$. Its squared boundary norm is at most
$$
       e^{C_2T}\int_{2T}^\infty |P(u^6)|^2e^{-u}\,du.
$$
Indeed on $z=x\ge0$ change variables $u=(A+x^2)^{1/6}$. The Jacobian is $x(A+x^2)^{-5/6}/3$. The squared rational prefactor is $x^2/(1+x^2)^2$, which vanishes quadratically at zero, and $u\le2T+x^{1/3}$. The exponent provides $4\operatorname{Re}(1-ix)^{1/3}\ge 2\sqrt3\,x^{1/3}$; this absorbs all residual powers of $x$ and the Jacobian, at a cost polynomial in $T$ times $e^{2T}$. The other half-line has the same bound. Cauchy's integral and Cauchy--Schwarz bound $|F(iy)|^2$ by a constant times $y^{-1}$ times that boundary norm. For $0\le t\le T$ take $y=\sqrt{A-t^6}\asymp T^3$. The square of the reciprocal prefactor at $iy$, including the exponential, is at most $e^{C_3T}$. This proves (3).

Let $\mathcal N_s(P)=\int_0^\infty t^{6s}|P(t^6)|^2e^{-t}\,dt$. On $t\ge T$ the relative error from replacing $e^{-t}$ by $h(t)$ is $O(e^{-\delta T})$. On $0<t<T$,
$$
 \int_0^T t^{6s}|h(t)-e^{-t}|\,|P(t^6)|^2dt
                      \le e^{C_4T}2^{-6s}\mathcal N_s(P).
$$
To see this, factor $T^{6s-6}t^6$, use $\int_0^T t^6|h(t)-e^{-t}|\,dt\ll1$, then (3) and $t^{6s}\ge(2T)^{6s}$ on its comparison tail. Taking $T=\epsilon s$ with fixed $\epsilon>0$ sufficiently small proves
$$
 \left|\int_0^\infty t^{6s}|P(t^6)|^2(h(t)-e^{-t})\,dt\right|
                                      \le Ce^{-cs}\mathcal N_s(P).
$$
Apply this to $P(X)=\sum_{i\in I}v_iX^i$ to get (1). Congruence by the square root of the positive factorial matrix gives the determinant bounds. Putting back the factors $a b^n$ gives the precise rational cancellation in balanced pairs.

## Strict minors and the arithmetic of the complete leading block

For $s$ fixed sufficiently large the functional on $\mathbf R[X]$ with moments $M_{s+i}$ is strictly positive on nonzero squares and on $X$ times such squares, by (1) at $s$ and $s+1$. The Stieltjes moment theorem gives a positive measure on $[0,\infty)$ representing these moments; it has infinite support by positive definiteness in every order. For increasing distinct exponent sets $I,J$, multilinearity and antisymmetrization express the mixed minor as the integral of the product of the two generalized Vandermonde determinants divided by $m!$. Each determinant is strictly positive at strictly increasing positive nodes, by the ordinary Vandermonde factor and the Schur polynomial with nonnegative coefficients. Infinitely many support points ensure strictly positive integral. This gives strict positivity even for nonprincipal sparse minors.

Finally choose the rational algebraic parameter $t=-x/y$ at the origin, so $t(z)=z+O(z^2)$ for the chosen differential and $t(uz)=ut(z)$ for $u\in\mu_6$. Start with the algebraic function $(P,Q)\mapsto(\partial^{6s}G_0)(P+Q)$ and project to invariance under the six units separately in its two arguments. This is a regular germ at $(O,O)$; in the two parameters it is a power series in $t(P)^6,t(Q)^6$. Its coefficients $c_{ij}$ are rational, and there is a fixed $B$ with $B^{1+i+j}c_{ij}\in\mathbf Z$: equivalently use the algebraic smooth local charts over a localization of the integers and the algebraic power series denominator theorem in the two variables. The fixed algebraic germ converges on a complex bidisk, giving $|c_{ij}|\le C^{1+i+j}$. The change to additive coordinates replaces $t(z)^6$ by a series in $z^6$ with leading term $z^6$ and similarly in the other variable. Each matrix on the complete initial index set $0,\ldots,m-1$ is transformed by a lower unitriangular matrix and its transpose. Its determinant is therefore still $\det(c_{ij})$, while in additive coordinates its entries are exactly $J_{6(s+i+j)}/((6i)!(6j)!)$. Every permutation product of the $c_{ij}$ has total exponent $m^2$ in the denominator estimate, and its archimedean estimate is $C^{m^2}$. This proves integrality after the stated scaling and the height bound. Integrality in an incomplete sparse block does not follow from this triangular argument. The positivity and the factorial comparison hold in every sparse block; the marked ordinary valuations of its noncentral factors still require control to deduce finiteness at infinitely many primes.

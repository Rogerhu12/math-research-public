# Consecutive nonzero minors and polynomially weighted shifts of the original CM ratios

Use the functions $C,B$ on $E_1$, the rational numbers $R_n=C^{(n)}(0)/B^{(n)}(0)$, and the complete integral angular coordinate $F_p=D_C/D_B$ of [the infinite-rank theorem for the original rational ratios](2026-12-10-infinite-hankel-rank-on-every-native-column-of-the-original-rational-theta-ratios.md). Fix an admitted inert $p$ and a positive multiple $a$ of $p+1$. Thus $R_{an}=F_p(g^{an}-1)$ for every $n\ge0$, including $R_0=0$. Every multiple of $90$ qualifies using $p=89$.

Fix a positive stride $h$, a positive size $m$, and pairwise distinct pairs $(s_j,k_j)$ of nonnegative integers for $1\le j\le m$. For all sufficiently large integers $n$,
$$
 \det\left((n+ih)^{k_j}R_{a(n+ih+s_j)}\right)_{
               0\le i<m,\ 1\le j\le m}\ne0.                           \tag{1}
$$
Use $x^0=1$ also when $x=0$. In particular with $h=1$, $s_j=j-1$ and $k_j=0$, every sufficiently far translate of the consecutive size-$m$ Hankel minor is nonzero. The same $n$ can serve any prescribed finite collection of shapes. We also prove that the ordinary generating function of the $R_{an}$ satisfies no nonzero linear differential equation with polynomial coefficients over $\mathbf C$.

## A compact measure tested by a polynomial differential operator

Let $L=K_p$ and let $\nu$ be the pushforward under $x\mapsto y=g^{ax}$ of the bounded measure of $F_p$ on $\mathbf Z_p$. Its moments are $R_{an}=\int y^n\,d\nu$. Its compact support, contained in $Y=g^{a\mathbf Z_p}\subset L^\times$, is infinite by the linked theorem. We show that there are no $P_j\in L[T]$, not all zero, and no $N$ such that
$$
               \sum_{j=0}^s P_j(n) R_{a(n+j)}=0\qquad(n\ge N).         \tag{2}
$$
Put $\theta=y\,d/dy$, $\nu_1=y^N\nu$, and
$$
                    \mathcal D=\sum_{j=0}^s y^j P_j(N+\theta).
$$
Equation (2) says $\int\mathcal D f\,d\nu_1=0$ for every polynomial $f(y)$. If $e=\max\deg P_j$, the coefficient of $(d/dy)^e$ in $\mathcal D$ is $y^e\sum_j [T^e]P_j(T)y^j$, a nonzero polynomial.

At each point $y_0$ where this coefficient is nonzero, there is an analytic solution of $\mathcal D f=1$ on some open disc about $y_0$. Divide by the leading coefficient and include a constant coordinate to obtain $u'=A(y)u$ with analytic matrix near $y_0$. After shrinking and rescaling the disc the coefficients of $A$ are integral. For the formal solution the coefficients multiplied by $n!$ are integral for integral initial data: in the recursion for the coefficient in degree $n+1$ each multiplier $n!/j!$ is integral. The resulting Taylor series has positive convergence radius. For order zero simply invert the nonzero coefficient locally.

Polynomials in $y$ are uniformly dense on $Y$. Indeed the inverse coordinate $x=\log y/(a\log g)$ is a uniform limit of polynomials there, and the Mahler polynomials in $x$ approximate all continuous functions. For a compact open ball $D\subset Y$ (the intersection with a sufficiently small closed ambient disc), choose a polynomial $b$ uniformly within $|p|$ of its indicator. Then $b^{p^t}$ tends uniformly to $\mathbf1_D$. All its positive derivatives through order $e$ tend uniformly to zero on $Y$: every term contains a factor $(p^t)_u$ for $1\le u\le e$, times $b^{p^t-u}$ and products of the bounded derivatives of $b$. Here $(p^t)_u$ is the falling factorial and $\|b\|_Y\le1$.

Take $D$ inside the convergence disc of the analytic solution, shrinking so its Taylor truncations and their derivatives through order $e$ converge uniformly on $D$. For each fixed truncation $f_M$, taking $t$ sufficiently large approximates $\mathbf1_D f_M$ with all these derivatives by $b^{p^t} f_M$. Outside $D$ all targeted jets are zero. Boundedness of the measure and of the operator coefficients therefore gives
$$
                    0=\int_D\mathcal D f\,d\nu_1=\nu_1(D).
$$
This works for every sufficiently small ball at every regular point, and on its subballs. Additivity makes the measure zero off the finite zero set of the leading coefficient. Since $y^N$ is invertible on $Y$, that would force $\nu$ to have finite support. This contradiction proves the assertion over $L$.

It also excludes (2) with complex coefficients. For fixed degree and order, the equations for their unknown coefficients form a matrix with rational entries and finitely many columns. Its rank over any characteristic-zero extension of $\mathbf Q$ is its rational rank, even with infinitely many rows. A polynomial differential equation for $\sum_{n\ge0}R_{an}X^n$ would give such a recurrence by coefficient comparison, with nonzero recurrence polynomials: monomials $X^i(d/dX)^j$ give falling-factorial polynomials of distinct degrees for any fixed index shift. This proves non-D-finiteness and in particular transcendence of the ordinary generating function over $\mathbf C(X)$.

## The consecutive rows

Set $f_s(x)=F_p(\exp(a\log(g)(x+s))-1)$. These functions belong to the Tate algebra $L\langle x\rangle$ on the closed unit disc: the argument of $F_p$ has norm at most $|p|$ and the exponential converges on a strictly larger disc. The functions $x^{k_j}f_{s_j}(x)$ are linearly independent over $L$ by (2).

Let $\tau u(x)=u(x+h)$ on the field of fractions of the Tate algebra. Its fixed field is $L$. Indeed near an ordinary point $x_0\in\mathbf Z_p$ the values of a fixed meromorphic function at $x_0+p^j h$ equal its value at $x_0$, and these points converge to $x_0$. Analytic uniqueness applied to the numerator after subtracting the value makes the function constant.

For functions $v_1,\ldots,v_m$ in a difference field with automorphism $\tau$, the determinant $(\tau^i v_j)_{0\le i<m}$ is nonzero if the $v_j$ are independent over the fixed field. Divide the functions by $v_1$ and take row differences from the bottom up. After removal of the constant first column, the smaller determinant has columns formed by successive shifts of $\tau(v_j/v_1)-v_j/v_1$ for $j>1$. A constant-field dependence there would yield a fixed combination of the $v_j/v_1$ and hence a dependence among the original functions. This proves the claim by induction.

The determinant in (1), as a function of $n=x$, is consequently a nonzero element of $L\langle x\rangle$. It has only finitely many zeros on $\mathbf Z_p$, and the result follows. No bound uniform in the shape or in $a$ is used. The unmodified rational ratios give the same minors at each completion in which they are used. These results do not yet estimate the first angular moment at the trivial character.
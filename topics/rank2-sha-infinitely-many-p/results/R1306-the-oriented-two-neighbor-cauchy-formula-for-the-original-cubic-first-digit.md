# R1306. The oriented two-neighbor Cauchy formula for the original cubic first digit

The [source proof](../notes/2026-12-07-the-oriented-two-neighbor-cauchy-formula-for-the-original-cubic-first-digit.md) gives the full construction below.

Use the quaternion order, both fixed toric tests, and the second-coordinate product of the [dyadic annulus](../notes/2026-12-07-the-explicit-dyadic-annulus-and-one-weight-one-relative-tangent-for-the-native-cubic-derivative.md). Keep $D=K+Kj$, $j^2=-1$, $K=\mathbf Q(\sqrt{-3})$, $R=\mathcal O_K+\mathcal O_Kj$ and $\Gamma=R^\times=\mu_6\sqcup\mu_6 j$ of order twelve. Let $p\equiv5,23\bmod24$ be sufficiently large. The residue field of $K$ at $p$ is $\mathbf F_{p^2}$. The sum below is directed. We describe when imprimitive terms disappear, count the returning paths at depth two, and remove the individual first Fermat logarithms on the actual $A$ eigensystem.

## All the old terms and the directed tree

For $x=a+bj$ with $p\nmid a b$, set
$$
 \Omega_R(x)=p^{-1}\log_p(a\bar b/(\bar a b))\bmod p,\qquad
 \Omega_L(x)=p^{-1}\log_p(a b/(\bar a\bar b))\bmod p .
$$
Their values belong to the trace-zero line. Let $x^\#=\bar a-bj$. Then $\Omega_R(x^\#)=-\Omega_L(x)$ and $p^{-1}\log_p(b/\bar b)=-(\Omega_R(x)+\Omega_R(x^\#))/2$. The equality is valid on each contributing term. The divided harmonic used in the [fixed weight-two formula](../notes/2026-12-07-two-cartier-steps-and-a-fixed-weight-two-test-for-the-original-cubic-derivative.md) equals that logarithm modulo $p$ for $p$-units. On a sphere of norm $4np^{2r}$ with $p\nmid 4n$, if $b$ is a nonunit then $a$ is a nonunit as well, and the divided harmonic vanishes modulo $p$. Such imprimitive terms are thereby accounted for. The complete old weight $c$ at $2,3$, including zero and nonunit residue classes, continues to be evaluated on the actual quaternion; this argument only removes the imprimitive terms at $p$.

Given the fixed $n$, define on the unit old matrices
$$
          c_n(x)=\frac1{12}\sum_{N(y)=4n} c(yx),\qquad
          c_n^\#(x)=\frac1{12}\sum_{N(y)=4n} c^\#(yx),\quad
                       c^\#(z)=c(z^\#).
$$
These are left $\Gamma$-invariant. All quaternions in the sums are integral, with no primitivity restriction on $n$. A primitive $z$ of norm $4np^m$ can be written $z=yx$, $N(x)=p^m$. Its kernel at $p^m$ determines the left $\Gamma$-class of $x$ since the maximal definite order has class number one. Then $y=zx^{-1}$ is integral at every prime and has norm $4n$; conversely each such $y$ gives a primitive $z$. The twelve representatives of $x$ are exactly compensated by the displayed normalization when summing over all $x$. For $m\ge2$ the value $\Omega_R(z)=\Omega_R(x)$ because the common kernel determines $a/b\bmod p^2$. Thus if $A_m(h)$ is the sum over *vertices* at depth $m$ of $\Omega_R(x)h(x)$, the coefficient at $p^{2r}n$ of the actual $P=\bar P_0$ is
$$
                     -6 A_{2r}(c_n+c_n^\#).                              \tag{1}
$$
Here the factor $12$ converts vertices to actual integral elements and $-1/2$ is the angular identity above. The old weight in the adjugate term is changed by the full substitution on the integral lattice, not by a change of only one old local character.

Use the ordinary, unnormalized $T_p$ acting on the fixed old definite module by all $p+1$ neighbors. When a path is continued outward from depth at least two its first two vertices are unchanged. Thus its $\Omega_R$ is constant on all such outward continuations. At the inward contribution to $A_m(T_p h)$, $m\ge3$, each parent appears $p$ times with the same value. Its old value includes the common central $[p]$ corresponding to the removed pair of edges, and its sum is zero modulo $p$. At $m=2$ one must sum all $p$ values above a fixed depth-one vertex. To see this in the actual split representation of $D_p$, choose $\lambda\in\mathcal O_{K,p}^\times$ with $N\lambda=-1$ and represent $j$ by $\lambda$ times conjugation. A primitive kernel line with generator $u\bmod p^2$ satisfies $a/b=-\lambda\bar u/u\bmod p^2$. The lifts of a fixed line modulo $p$ are represented by $u_0(1+p t)$ with $t\in\mathbf F_{p^2}/\mathbf F_p$. Their values of $\Omega_R$ are an affine translate of the $p$ elements $-2(t-\bar t)$. Their sum is zero in characteristic $p$. The old value at the inward endpoint is common to all these lifts, since all return to the same vertex with the same central $p$. Consequently $A_{m+1}(h)=A_m(T_p h)\bmod p$ also for $m=2$. In particular (1) gives the exact coefficient of the fixed weight-two form
$$
        [q^n]G_p=-6 A_2\big((1-T_p^2)(c_n+c_n^\#)\big),\qquad p\nmid n.  \tag{2}
$$
This applies to every fixed Sturm index once $p$ exceeds the fixed bound. It uses each of the two originally oriented weights; the angle itself is never averaged over an undirected sphere.

## The original $A$ row at depth two

Let $f$ be the fixed definite vector for $A=E_{-72}$ in the native toric comparison, with its actual $\eta$ mark. The [sphere calculation](../notes/2026-12-07-the-oriented-algebraic-logarithm-on-every-even-quaternion-sphere.md) defines
$$
 S_2=\frac1{12}\sum_{N(x)=p^2,\ x\ {\rm primitive}} f(x)\,
                \frac{-\log_p(a\bar b/(\bar a b))}{2 L_\gamma}.
$$
Here and below $x=a+bj$, with the integral local tests as in that source. It gives $S_2=Q'_A(1)+O(p)$ in this normalization. In (2) its $A$ row has $T_p=a_p(A)=0$ and the original adjugate's $A$ projection is zero by the specified vanishing global left toric period of $\eta^{-1}$. The return scalar for the first term is the actual positive $k_{\rm old}$ computed on the shell at $2$. Alternatively the following computation can be made directly on $S_2$, avoiding extra use of a tame projector.

Take full sets of representatives $y=a+bj$, $z=c+dj$ of the left unit classes of integral norm $p$. A primitive two-step endpoint is $zy$, with the unique returning value $z\sim y^\#$ omitted for each $y$. The complex coefficients $a,b,c,d$ are all $p$-units, since $K_p$ is unramified quadratic and $p$ is not the norm of an element of $K$. Put
$$
         w=c/d,\quad u=-\bar a/b,\quad s=w/u\quad\bmod p.
$$
Then $Nw=Nu=-1$ and the omitted endpoint is exactly $w=u$. The multiplication rule gives $a_{zy}=ca-d\bar b,\ b_{zy}=cb+d\bar a$. In particular $a_{zy}b-b_{zy}a=-pd$. Division, conjugation and the first-order logarithm give
$$
 \begin{aligned}
 \Omega_R(zy)-\Omega_R(y)
  &=-\left(\frac1{ab(w-u)}-
                         \overline{\frac1{ab(w-u)}}\right)\\
  &=\frac1{N(a)}\frac{s+1}{s-1}\qquad (s\ne1).                           \tag{3}
 \end{aligned}
$$
For the second equality use $abu=-N(a)$ and $\bar s=s^{-1}$. Every denominator is a unit in the residue field on the indicated set.

The part of (3) involving $\Omega_R(y)$ cancels on the actual $A$ row. At fixed $y$, summing $f(zy)$ over all $z$ is $(T_p f)(y)=0$; the single omitted backtrack contributes the same $f(p)$ for each $y$, since $y^\# y=p$. Hence the remaining sum is $-f(p)\sum_y\Omega_R(y)$. The latter sum is zero: simultaneous conjugation of $a,b$ permutes the full unweighted norm-$p$ left-unit classes and reverses the sign. The summand is well defined on these classes even at depth one, since left multiplication by an element of $\mu_6$ cancels in $a/b$, and left multiplication by $j$ sends it to $-1/\overline{a/b}$, which has exactly the same angular logarithm. The original old $\eta$ is still in the constant $f(p)$ here. No assertion that $f(p)$ vanishes or that a particular old character is fixed by conjugation is needed.

As a consequence the original signed coefficient has the full first-digit formula
$$
    -2 (L_\gamma/p)\,Q'_A(1)=
       \sum_{y}\frac1{N(a_y)}
         \sum_{z\not\sim y^\#} f(zy)\,
            J\!\left(\frac{c_z/d_z}{-\bar a_y/b_y}\right)
                      \pmod p,\qquad
                  J(s)=\frac{s+1}{s-1}\quad(s\ne1),\quad J(1)=0.          \tag{4}
$$
Both sums in (4) are over vertices of the first sphere with the directed composition shown. In particular the right hand side uses only norm-$p$ quaternions, their true old values at the product, and their reductions modulo $p$. It uses no choice of lifts to calculate a Fermat quotient on that sphere or on a norm-$p^2$ endpoint. A replacement of $y$ by a left unit representative permutes the second list of paths; (3) and the original vertex sum prove invariance of (4).

For the norm-one circle of order $p+1$ the finite transforms are $\sum_s J(s)=0$ and
$$
                \sum_s s^i J(s)=p+1-2i\pmod p,\qquad 1\le i\le p.
$$
The zero mean follows by $s\mapsto s^{-1}$. The difference of consecutive sums is $\sum_{s\ne1}(s^{i+1}+s^i)$ and direct summation gives the displayed values. Only the trivial and quadratic characters have zero eigenvalue. This describes the kernel of the circle operator. Deciding when the actual old matrices $f(zy)$ in (4) have nonzero full pairing is a separate arithmetic question. In particular the Fourier rank $p-1$ does not itself establish nonvanishing at infinitely many study primes.

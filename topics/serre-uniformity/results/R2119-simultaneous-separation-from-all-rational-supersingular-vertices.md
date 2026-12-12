# Simultaneous separation of short Hecke traces from every rational supersingular vertex

Let $\mathcal S$ denote the geometric supersingular elliptic curves in characteristic $p$ up to isomorphism, and $\mathcal S_0$ those with $j\in\mathbf F_p$. Write $w_x=|\operatorname{Aut}(x)|/2\le3$ and $T_n[x]$ for the sum of quotient vertices over all cyclic order-$n$ subgroups, for squarefree $n$ prime to $p$, with $T_1=1$.

Fix $\ell=101$ or $103$, and $R=c p^{1/8}$ with a sufficiently small absolute $c>0$. Write $\mathcal P$ for all primes of $[R,2R]$.

**Theorem (proved).** For all sufficiently large $p$, for every $x\in\mathcal S_0$ and $q\in\mathcal P$, there exists a vertex $z$ with coefficient $w_x$ in $T_{\ell q}[x]$ and coefficient zero in every other
$$
           T_{a b}[y],\qquad y\in\mathcal S_0,\quad
                    a\in\{1,\ell\},\quad b\in\{1\}\cup\mathcal P .
                                                                    \tag{1}
$$
Here other means $(y,a,b)\ne(x,\ell,q)$. In particular this separates traces even across *all* rational starting vertices, without using a bound for their number.

## 1. Small endomorphisms and rational endpoints

Choose models of the vertices in $\mathcal S_0$ over $\mathbf F_p$. They have Frobenius $\pi_x$ of trace zero and square $-p$. Thus a geometric homomorphism between any two such models is defined over $\mathbf F_{p^2}$ since it intertwines the squares of the Frobenii. Use superscript $(p)$ for coefficient conjugation.

Set $D=(2\ell R)^2$. At any fixed $x$, all endomorphisms of degree at most $D^2$ commute when $4D^4<p$, ensured by the choice of $c$. In fact the commutator of two of them has zero differential, so if nonzero has degree at least $p$. But the triangle inequality for the square root of degree gives degree at most $4D^4$. The commuting elements lie in a single imaginary quadratic subfield of the definite endomorphism algebra if any one is nonscalar, by the quaternion centralizer calculation. Their integral span inside this field is contained in the order $\mathcal O$ given by intersection with $\operatorname{End}(x)$. If they are all scalar use just $\mathbf Z$. We use the classical supersingular endomorphism theorem, e.g. J. Voight, *Quaternion Algebras* (2021), Chapter 42. At any prime $t\ne p$, the image of $\mathcal O$ on $x[t]$ is spanned by $1$ and at most one additional matrix. All its nonscalar elements together have at most two eigenlines. In particular this applies to the noncentral automorphisms at the primes used below, since a noncentral unit cannot be scalar modulo $t>3$ by its quadratic discriminant.

Consider an isogeny $f:x\to y$ with $y\in\mathcal S_0$, degree $d\le D$, and $t\mid d$ for $t\ne p$, with $f$ nonzero on $x[t]$. Its kernel there is a line $A$. Put
$$
                   u=\widehat{f^{(p)}} f,\qquad
                   u^{(p)}=\bar u,\qquad \deg u=d^2 ,
$$
using the dual involution for the bar. If $u$ is nonzero on $x[t]$, its determinant there is zero and its kernel is $A$, one of the at most two eigenlines just found.

Otherwise put $h=v_t(d)$ and write $u=t^j v$ with $j$ maximal, so $1\le j\le h$. Divisibility by $t$ in the endomorphism order is exactly vanishing on $x[t]$ by factorization through multiplication by $t$. If $j<h$, the kernel of $v$ on $x[t]$ is still $A$. Indeed
$$
                    f^{(p)}v=(d/t^j)f .
$$
To see the kernel assertion directly, use the $t$-adic Tate lattices and a primitive lift $a$ of a generator of $A$ such that $f(a)$ is divisible by $t^h$. Such a lift exists by the elementary divisors $(1,t^h)$ at $t$. Then $v(a)=\widehat{f^{(p)}} f(a)/t^j$ is divisible by $t$. This proves the assertion.

When $j=h$, $v$ is invertible on $x[t]$ and the same identity gives
$$
                         v(A)=\pi_x(A).
$$
For fixed $v$ this excludes at most two further lines: $v^{-1}\pi_x$ is nonscalar modulo $t$ for odd $t$. Otherwise $\pi_x$ would commute with $v$ there, whereas conjugation gives $\pi_x v\pi_x^{-1}=v^{(p)}=\bar v$. It would follow that $2v$ is scalar, and then $\pi_x$ would be scalar, impossible by its trace and determinant. For given $d$ the number of possible $v$ is bounded by
$$
                         6\,\tau((d/t^h)^2),                         \tag{2}
$$
where $\tau$ counts positive divisors. Indeed they lie in the same quadratic order and have norm $(d/t^h)^2$. Pass to the maximal order, count ideals of that norm by prime ideal factorization, and allow at most six generators per principal ideal. The scalar case satisfies the same bound.

## 2. Two choices of line

Fix $x,q$. First choose a line $B\subset x[\ell]$ which is never the kernel on $\ell$-torsion of an isogeny from $x$ to any rational vertex of degree $\ell$ or $\ell^2$ nonzero on $\ell$-torsion. In §1 the two eigenlines together with at most $12$ lines for unit $v$ suffice to exclude every possible such kernel. This leaves a choice since $\ell\ge101$.

Choose a line $A\subset x[q]$ which is never the kernel on $q$-torsion of an isogeny from $x$ to any rational vertex of any degree
$$
                  d=\ell q\,a b,\qquad
                    a\in\{1,\ell\},\quad b\in\{1\}\cup\mathcal P,
$$
nonzero on $q$-torsion. Indeed the two eigenlines from §1 are common to all the cases, and there are $O(1+|\mathcal P|)$ more excluded lines by (2), since the divisor counts are absolutely bounded. This is $o(R)$ by the prime number theorem, so the choice can be made. In making the choice delete also the eigenlines of any noncentral automorphisms, already covered by the same quadratic order.

Let $\phi$ be the quotient by $A+B$ and $z$ its target. Suppose $\phi':y\to z$ gives any contribution to (1), using an isomorphism of geometric targets to compare. The map $f=\widehat{\phi'}\phi$ has the indicated degree and kills $A$. By the choice of $A$ it kills all of $x[q]$, so $b=q$ and $f=q f_1$. Now $f_1$ has degree $\ell a$ and kills $B$, so the choice of $B$ forces $a=\ell$ and $f_1=\ell f_2$. Thus $f_2$ is an isomorphism, $y=x$ as a vertex, and $\phi=\phi' f_2$ by cancellation in the rational homomorphism space. All contributions come from a single orbit of kernels under the source automorphisms, and conversely this entire orbit contributes. Since the stabilizer of $A$ consists of the two central signs, the coefficient is exactly $w_x$. This proves the theorem.

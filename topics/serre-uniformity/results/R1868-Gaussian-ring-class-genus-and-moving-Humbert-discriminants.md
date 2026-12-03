# R1868：真极化全包的 Gaussian 环类属、移动 Humbert 计数与最小基本判别式

2026-12-04，Astra-serre-c6b3cebf-20261204。

Assume a genuine non-CM $E/\mathbf Q$ has a nonsplit Cartan algebra $C\simeq\mathbf F_{p^2}$ preserved by its mod-$p$ Galois action, $p>37$. Let $\mathcal P(E,p)$ be the distinct principally polarized surfaces $A_g=E^2/\Gamma_g$ of R1846 and R1863, with $g\in C\setminus\mathbf F_p$ and $N(g)=-1$. Every point is rational on coarse $\mathcal A_2$. A primitive Humbert discriminant is the discriminant of a nonscalar integral Rosati-symmetric endomorphism whose class modulo $\mathbf Z$ is primitive. Write $d(A)$ for the least such discriminant of $A$. All orders in this note act on the actual geometric surface. Write $\chi(n)=(n/p)$, including value zero when $p\mid n$.

## Binary lattices of the true surfaces

Set $t=\operatorname{Tr}(g)\in\mathbf F_p$. The characteristic polynomial is $X^2-tX-1$, hence $\chi(t^2+4)=-1$. Conversely every such $t$ gives exactly the two conjugate roots $g,g^p=-1/g$ in $C$. The only isomorphisms between these polarized graphs identify $h\in\{\pm g,\pm1/g\}$. To see this independently of any level field, the elliptic subcurves of $E^2$ are the primitive images $(u,v)E$ since $\operatorname{End}_{\bar{\mathbf Q}} E=\mathbf Z$. Their intersections with either graph kernel are trivial because $ug-v$ is invertible modulo $p$. In the target they are exactly its elliptic subvarieties, of induced elliptic degrees $p(u^2+v^2)$, so the two coordinate images are its only minimal elliptic curves. An isomorphism must permute these, hence it lifts via the addition maps to a signed permutation on $E^2$; and every signed permutation gives the claimed graph transformations. In traces the four transformations identify only $t$ and $-t$. The value zero never enters since $\chi(4)=1$, so every actual class is counted twice by traces. If $(-1/p)=1$ the two scalar norm-$(-1)$ elements are excluded and the two slopes with $t^2+4=0$ are excluded; if $(-1/p)=-1$ neither exists. Thus $|\mathcal P(E,p)|=(p-(-1/p))/4$ in both cases.

The integral endomorphisms of $A_g$, viewed through the quotient isogeny, are precisely the integral matrices preserving $\Gamma_g$. For any endomorphism represented rationally by $F$, $pF$ is integral because $[p]$ factors through the quotient. The relation $\phi_g(pF)=[p]F_A\phi_g$ implies $(pF)E^2[p]\subset\Gamma_g$. Modulo $p$, any nonzero rank-one scalar matrix on the two copies has image a scalar slope copy of $E[p]$, and a rank-two matrix has all of $E^2[p]$ as image. Neither is contained in this nonscalar graph. Thus $pF\equiv0\bmod p$, so $F$ is integral; graph preservation and its converse follow from the quotient. The Rosati involution is transpose, since $\phi_g^*\lambda_g=p\lambda_0$. A symmetric integral matrix modulo scalars is uniquely
$$
 B=\begin{pmatrix}0&b\\ b&u\end{pmatrix}.
$$
The graph condition $b+ug=bg^2$ is $u\equiv tb\bmod p$. Its endomorphism discriminant is $u^2+4b^2$. Accordingly $d(A_g)$ is precisely the squared shortest length in
$$
 L_t=\{(u,2b)\in\mathbf R^2:u,b\in\mathbf Z,\ u\equiv tb\bmod p\}.
$$
The shortest vector is primitive in the endomorphism lattice. Its covolume is $2p$. For a planar lattice with shortest vector $v$, extend primitive $v$ to a basis $v,w$ and subtract a multiple of $v$ to make the projection of $w$ on $v$ at most $|v|/2$ in absolute value. Since $|w|\ge|v|$, its perpendicular projection has length at least $\sqrt3|v|/2$. This proves
$$
 d(A_g)\le 4p/\sqrt3.
$$
For $p>37$ this is $<p^2$, so any shortest vector has $p\nmid b$ (otherwise both coordinates' first entries $u,b$ are multiples of $p$) and $\chi(d(A_g))=-1$. In particular this nonsquare discriminant is a real quadratic, nonsplit-at-$p$ order, and not a square discriminant of a decomposable rational algebra.

## Matching the entire set with a ring class genus

Write $O=\mathbf Z+2i\mathbf Z$, $O'=\mathbf Z+2pi\mathbf Z$, orders of discriminants $-16,-16p^2$ in $\mathbf Q(i)$. Identify $(u,2b)$ with $u+2bi$. For an isotropic-free projective line $\ell=\mathbf F_p\alpha\subset O/pO$ (here this means $p\nmid N\alpha$), put
$$
 I_\ell=\mathbf Z\alpha+pO .
$$
At $p$ this is $\alpha O'_p$ since $\alpha$ is a unit in $O_p$; at other primes it is $O_v=O'_v$. Thus it is an invertible $O'$-ideal, with $I_\ell O=O$. Every invertible $O'$-ideal class has such a representative: $\operatorname{Pic}(O)=1$ (discriminant $-16$ has only the primitive reduced form $[1,0,4]$, by $|B|\le A\le C$ and $3A^2\le16$); after scaling, arrange $IO=O$. Locally at $p$ the generator of $I_p$ is an $O_p$-unit, so $I_p=\alpha O'_p$; elsewhere $I_v=O_v$. Conversely if two such ideals differ by $\gamma$, extending to $O$ gives $\gamma O=O$, hence $\gamma=\pm1$ and the lines coincide. Products of ideals correspond by the same local description to multiplying unit directions modulo scalars. Consequently
$$
 \operatorname{Pic}(O')\simeq (O/pO)^\times/\mathbf F_p^\times.
$$
If $p\equiv1\bmod4$ the quotient is $\mathbf F_p^\times$ via the ratio of the two split coordinates; if $p\equiv3\bmod4$ it is $\mathbf F_{p^2}^\times/\mathbf F_p^\times$. In both cases it is cyclic of order $p-(-1/p)$, divisible by four. The character $\ell\mapsto\chi(N\alpha)$ is its unique nontrivial quadratic character: in the split case the Legendre symbol of the product equals that of the ratio, and in the inert case the norm is onto. All its negative lines are uniquely $t+2i$, since the missing direction $1$ has positive character. They are exactly the genuine traces. Complex conjugation carries $t+2i$ to the line associated to $-t$, and acts by inversion in the quotient. The negative coset contains no element of order at most two, since the unique order-two element in a cyclic group of order divisible by four is a square. Thus the packet is precisely the inverse pairs in the nontrivial genus coset, including both splitting cases without exceptions.

In the integral basis $p,t+2i$ of this ideal the norm form is $[p^2,2pt,t^2+4]$, primitive of discriminant $-16p^2$. The proper class is the class of the indicated oriented norm lattice (reversing the common orientation just inverts classes). The lattice describes the Rosati endomorphisms modulo scalars, which are weight-zero algebraic classes. The associated Gaussian CM elliptic curves from ideal classes are not asserted to be elliptic factors of the given $A_g$ or to be defined over its field of moduli.

## A uniform counting formula below the first independent-vector threshold

Let $1\le T<2p$, and $N_p(T)=\#\{A\in\mathcal P(E,p):d(A)\le T\}$. There cannot be two independent vectors of squared length at most $T$ in one $L_t$: their determinant is an integer multiple of $2p$, but its absolute value is at most $T$. A shortest vector of this size has $\gcd(u,b)=1$, because a common prime other than $p$ divides out in the lattice and multiples of $p$ have squared length at least $p^2$. Every primitive pair of squared norm $m=u^2+4b^2\le T$ with $\chi(m)=-1$ has $p\nmid b$ and determines just one valid $t=u/b\bmod p$. Within that slope precisely the two opposite primitive points arise. Dividing again for $t\leftrightarrow-t$ gives
$$
 N_p(T)=\tfrac14\#\{(u,b)\in\mathbf Z^2:\gcd(u,b)=1,\quad u^2+4b^2\le T,\quad\chi(u^2+4b^2)=-1\}.
$$
The count of all primitive points in this ellipse is $3T/\pi+O(\sqrt T\log(2T))$. Indeed the number of lattice points before removing content, excluding zero, is the area $\pi T/2+O(\sqrt T+1)$ by enclosing the boundary in unit squares, and Möbius inversion gives the factor $1/\zeta(2)=6/\pi^2$. The zero-character terms only come from $m=p$ in this interval; there are $O(1)$, by Gaussian factorization of a rational prime.

For an integer $r\ge2$, put $\beta=(r+1)/(4r^2)$. We use the classical prime-modulus Burgess interval bound $O_{r,\varepsilon}(N^{1-1/r}p^{\beta+\varepsilon})$ for a nontrivial character modulo $p$, uniformly in the starting point. Primary sources are D. A. Burgess, *On character sums and L-series*, Proc. London Math. Soc. (3) 12 (1962), 193–206, [published paper](https://doi.org/10.1112/plms/s3-12.1.193) and E. Treviño, *The Burgess inequality and the least k-th power non-residue*, [author's paper](https://campus.lakeforest.edu/trevino/Burgess.pdf), displayed classical theorem on pp.1–2. The same estimate applies to $\chi$ restricted to odd integers and to $\chi\chi_{-4}$, with $\chi_{-4}$ the character of discriminant $-4$: split into residue classes modulo four and use $\chi(4n+a)=\chi(4)\chi(n+a/4\bmod p)$ on each resulting interval.

Write $f=1*\chi_{-4}$; its values count ideals of norm $n$ in $\mathbf Z[i]$ by splitting, inertness and ramification of rational primes, so $r_2(n)=4f(n)$. The number $r'(n)$ of representations $u^2+4b^2=n$ is $2f(n)$ for odd $n$ (exactly half the representations have second coordinate even by swapping the coordinate roles), $4f(n/4)$ for $4\mid n$ (both coordinates even), and zero otherwise. Dirichlet's hyperbola identity gives, for $1\le X\le2p$,
$$
 \sum_{n\le X}\chi(n) f(n)\ll_{r,\varepsilon}X^{1-1/(2r)}p^{\beta+\varepsilon},
$$
and the identical estimate for the odd-$n$ restriction. Indeed write $n=ab$, weights $\chi(a),\chi(b)\chi_{-4}(b)$. For $a\le\sqrt X$ the inner sum is at most a constant times $(X/a)^{1-1/r}p^{\beta+\varepsilon}$, yielding the displayed bound on summation. Interchanging $a,b$ handles the second half. On their common rectangle multiply one trivial bound $O(\sqrt X)$ by one Burgess bound at length $\sqrt X$. The odd restriction simply restricts both factors to odd integers. The identity for $r'$ and $\chi(4)=1$ give the same result for $\sum_{n\le X}\chi(n)r'(n)$. Removing content from the pairs by Möbius at $X=T/d^2$ preserves the bound because $\chi(d^2)=1$ for $d\le\sqrt T<p$ and $\sum d^{-2+1/r}<\infty$. Thus
$$
 N_p(T)=\frac{3T}{8\pi}+O_{r,\varepsilon}\!\left(\sqrt T\log(2T)+T^{1-1/(2r)}p^{(r+1)/(4r^2)+\varepsilon}\right).
$$
This includes the factor $1/2$ for negative $\chi$ and the factor $1/4$ for primitive signed directions and the polarized classes. For every fixed $0<\delta<1/2$, choose $r>1/(2\delta)$ and then $\varepsilon>0$ sufficiently small. Uniformly over $p^{1/2+\delta}\le T<2p$ the error is $o_\delta(T)$. In particular for each fixed $0<x<2$,
$$
 \frac{N_p(xp)}{|\mathcal P(E,p)|}\longrightarrow \frac{3x}{2\pi}.
$$
The restriction $T<2p$ is part of the proof; the Hermite bound controls the rest. No averaging in $E$, in $p$, or over the Galois class of any true point is used.

## A sublinear fundamental real-multiplication discriminant

For each $\varepsilon>0$ some member of every genuine packet admits the full real quadratic integer ring of fundamental discriminant
$$
 D=8\quad\text{or}\quad D\text{ a prime }\equiv1\bmod4,\qquad
 \chi(D)=-1,\qquad D\ll_\varepsilon p^{1/(2\sqrt e)+\varepsilon}.
$$
Here $e=\exp(1)$. Moreover that member has $d(A)=D$ for sufficiently large $p$.

Count nonzero integral ideals of $\mathbf Z[i]$ of norm at most $X$. Their count $A(X)=\pi X/4+O(\sqrt X+1)$ is the disk count modulo four units. Their $\chi(N\mathfrak a)$-weighted count is $\sum_{n\le X}\chi(n)f(n)$, treated without any parity restriction by the preceding hyperbola bound. For any fixed $\eta\in(0,1/2)$ and $X=p^{1/2+\eta}$, choose $r>1/(2\eta)$ and small admissible Burgess loss to get $o_\eta(X)$. All norms up to $X$ are prime to $p$. Hence exactly $A(X)/2+o(X)$ of these ideals have negative sign.

Fix $1<v<\sqrt e$ and $Y=X^{1/v}$. If every prime ideal of norm at most $Y$ has positive sign, every ideal of negative sign contains in its factorization a prime ideal $\mathfrak q$ of norm $Y<N\mathfrak q\le X$. The union bound counts at most
$$
 \sum_{Y<N\mathfrak q\le X} A(X/N\mathfrak q)
 =(\pi X/4)(\log v+o(1)).
$$
For detail, the prime number theorem in the fixed progressions $1,3\bmod4$, Gaussian splitting and partial summation give $\sum_{Y<N\mathfrak q\le X}(N\mathfrak q)^{-1}=\log v+o(1)$. The split primes contribute twice the sum in progression 1, and inert primes contribute norms squared with a convergent reciprocal tail. Also $\sum_{N\mathfrak q\le X}(N\mathfrak q)^{-1/2}\ll\sqrt X/\log X$ by partial summation of the Gaussian prime counting upper bound $O(X/\log X)$. Thus both the $O(\sqrt{X/N\mathfrak q})$ and constant errors from $A$ are $O(X/\log X)$. Since $\log v<1/2$, this contradicts the negative ideal count. Choose $v$ sufficiently close to $\sqrt e$ and $\eta$ sufficiently small to get a prime ideal of negative sign with norm at most $p^{1/(2\sqrt e)+\varepsilon}$.

An inert rational prime has square norm here and cannot contribute. If the Gaussian prime is above 2, then $\chi(2)=-1$ and we take $D=8=2^2+4\cdot1^2$. Otherwise its norm $\ell$ is an odd split rational prime; write it as $\ell=u^2+4b^2$ with $\gcd(u,b)=1$ using its Gaussian factorization and the even coordinate. In both cases $D$ is fundamental, $p\nmid b$ for large $p$, and $t=u/b\bmod p$ has $\chi(t^2+4)=-1$. A root in the given Cartan supplies a true packet member; its actual symmetric matrix above has roots $(u\pm\sqrt D)/2$ and generates precisely the maximal quadratic order. For $D<2p$ the uniqueness of primitive vectors in that radius gives $d(A)=D$. Finitely many smaller primes may be absorbed in the implied constant: for each such $p$, a residue $a\bmod4p$ congruent to 1 mod 4 with $\chi(a)=-1$ has infinitely many prime representatives by Dirichlet; or the ideal-count result can be stated asymptotically. No numerical uniform bound on the true exceptional $p$ follows from the small real-multiplication order without a further arithmetic restriction on the moving Humbert surfaces.

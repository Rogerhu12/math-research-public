# Scalar rigidity for dense graphs of ideal products

This is a sequence statement. All constants in the exponents are fixed. We write $D^{o(1)}$ for a factor whose logarithm divided by $\log D$ tends to zero, and use “dense” for cardinality $D^{u-o(1)}$ inside a family of size $D^{u+o(1)}$. The same convention applies to pairs. Passage to subsequences is allowed.

## Theorem (proved)

Let $K$ be imaginary quadratic of fundamental discriminant $-D$, where $D\to\infty$. Let $P=D^{\theta+o(1)}$ be any positive integer supported on inert rational primes. Put

$$
 O=\mathcal O_K,\qquad R=\mathbf Z/P,\qquad E=O/PO,\qquad
 \iota(z)=\frac{z-\bar z}{\sqrt{-D}}.
$$

The map $\iota$ takes $O$ to $\mathbf Z$ and induces a map $E\to R$. Write $N$ for element or ideal norm. Fix an even positive integer $M$, and a multiplicative map $\Phi$ from fractional ideals prime to $P$ to $E^\times$ such that $\Phi((x))=x^M\bmod P$ for $x$ a unit at $P$.

Suppose

$$
 0<\alpha\le\beta<\theta,\qquad H=\tfrac{\alpha+\beta}{2},\qquad
 \tfrac12<k\beta<2\theta\quad\text{for some fixed integer } k\ge2.
$$

Let $\mathcal A,\mathcal B$ consist of distinct integral ideals prime to $P$, of respective sizes $D^{\alpha+o(1)},D^{\beta+o(1)}$ and respective norm bounds $D^{\alpha+o(1)},D^{\beta+o(1)}$. The two families need not be disjoint. For units $A_a,B_b\in E^\times$, assume

$$
 A_a^M=c_A\Phi(a),\quad B_b^M=c_B\Phi(b),\qquad
 N A_a=u_A N a,\quad N B_b=u_B N b
$$

with constants $c_A,c_B\in E^\times$, $u_A,u_B\in R^\times$ independent of the indices. Let $f\in R$ be fixed with $\gcd(f,P)=D^{o(1)}$. Then **there is no dense bipartite graph** between the two families carrying integer edge values $w_{ab}$ with

$$
 |w_{ab}|\le D^{H+o(1)},\qquad
 w_{ab}\equiv f\iota(A_a B_b)\pmod P. \tag{1}
$$

For $\beta>1/4$ one can always take $k=2$. The result then applies for **every** $\theta>\beta$. Higher products allow $\beta\le1/4$ too, for example $k=3$ at $\beta=1/4$ if $\theta>3/8$.

In particular take $0.239\le\alpha\le0.252$, $\beta=0.505-\alpha\in[0.253,0.266]$, and $0.37\le\theta\le0.375$. Here $H=0.2525$ and $\beta<\theta$. The conclusion is uniform over these ranges by passing to convergent subsequences of exponents. A congruence $w_{ab}\equiv r\operatorname{Tr}(u A_a B_b)$ with $u\in E^\times$, $0<|r|\le D^{o(1)}$, is covered by replacing $A_a$ with $\sqrt{-D}\,u A_a$ and taking $f=r$, since $\operatorname{Tr}(z)=\iota(\sqrt{-D}\,z)$. A varying twelfth root of unity on edges can first be made constant by thinning.

### How to obtain (1)

For example, let $J$ be a fixed ideal of norm $D^{o(1)}$, and suppose on a dense set of pairs there is an ideal $I$ in the inverse class of $Jab$, with $NI\le D^{1+o(1)}$ and fixed $\Phi(I)$. For a generator $(\gamma)=JabI$, one has $|\iota(\gamma)|\le 2|\gamma|/\sqrt D\le D^{H+o(1)}$. If the ideals are prime to $P$ and $N\Phi(a)=(Na)^M$, $N\Phi(b)=(Nb)^M$, one obtains (1) after thinning. First fix the cosets of $\Phi(a),\Phi(b)$ modulo $M$-th powers, then choose roots of ratios to fixed representatives. Fix the norm factors by thinning. Finally $\gamma/(A_aB_b)$ has fixed $M$-th power, so one can fix its value on dense edges and absorb it into $A_a$. All these losses are $D^{o(1)}$.

Here and below, each fixed-power equation in $E^\times$ or $R^\times$ has $D^{o(1)}$ solutions, uniformly in $P$. Indeed the kernel size is bounded by a constant depending only on $M$ at each inert prime power. Reduction to the residue field gives at most $M$ roots. On principal units the binomial formula gives $v_p(z^M-1)=v_p(z-1)+v_p(M)$ for $v_p(z-1)\ge1$ at odd $p$, and for $v_2(z-1)\ge2$ at 2, where one first fixes the residue modulo 4. Thus the local bound is uniform, and $\omega(P)=o(\log D)$. The index of the power subgroup equals the kernel size. We also use the elementary divisor bound $n^{o(1)}$ for integers $n$ of polynomial size in $D$, in the form $D^{o(1)}$. By ideal factorization the numbers of ideals of a fixed norm, and of ordered factorizations of an ideal into any fixed number of factors, satisfy the same bound.

## 1. Balanced classes and angular spread

Choose $\omega$ with $O=\mathbf Z+\mathbf Z\omega$, $\omega-\bar\omega=\sqrt{-D}$. In this basis $\iota$ is the second coordinate, and the pairing $(x,y)\mapsto\iota(xy)$ has matrix
$\left(\begin{smallmatrix}0&1\\1&\operatorname{Tr}\omega\end{smallmatrix}\right)$, of determinant $-1$. All determinants of elements of $E$ below use this basis.

We record a counting observation. Given $D^{v-o(1)}$ distinct integral ideals of norm $\le D^{v+o(1)}$ with fixed $v>1/2$, some class contains $D^{v-1/2-o(1)}$ of them and has an inverse class representative $J$ of minimal norm $L=D^{1/2+o(1)}$. For those ideals $C$, generators $(\gamma)=JC$ have both coordinates in a basis of $J$ bounded by

$$
 D^{v/2-1/4+o(1)}. \tag{2}
$$

To see this, the lattice of an integral ideal $J$ has area $L\sqrt D/2$. A shortest nonzero vector has length $\ll\sqrt{L\sqrt D}$ by the elementary planar area bound, so $(x)/J$ gives an inverse class ideal of norm $\ll\sqrt D$. Consequently every class has a representative of norm $\ll\sqrt D$, and there are at most $D^{1/2+o(1)}$ classes. The planar bound used here follows by taking a disk of area greater than the lattice area and subtracting two points of the disk congruent modulo the lattice. For minimal $J$, its conjugate is minimal in the inverse class, hence $(x)/J$ has norm at least $L$ for every $0\ne x\in J$. The shortest length in $J$ is exactly $L$, attained by $L\in J$. Complete that vector to a basis, reducing the other vector along it. The second perpendicular length is $\sqrt D/2$. Thus the number of ideals of norm $\le X=D^{v+o(1)}$ in the inverse class is

$$
 \ll 1+\sqrt{X/L}+X/\sqrt D.
$$

Summing over $L\le D^{1/2-\epsilon}$ costs at most
$D^{1/2-\epsilon+o(1)}+D^{v/2+1/4-\epsilon/2+o(1)}+D^{v-\epsilon+o(1)}$.
Discard these classes and let $\epsilon$ decrease sufficiently slowly. Pigeonholing proves the observation and the reduced basis gives (2). Minimal $J$ is primitive and therefore prime to $P$, as every prime dividing $P$ is inert.

**Angular spread.** In either family, every dense subfamily contains two labels with determinant having gcd $D^{o(1)}$ with $P$. In fact, fixing any unit $z\in E^\times$, some label in the dense subfamily has this property with $z$.

Suppose the assertion with fixed $z$ fails on a subsequence. For some $\epsilon>0$ all determinants have gcd at least $D^\epsilon$. Pigeonhole a divisor $Q\mid P$, $Q\ge D^\epsilon$, common to a dense subfamily of determinants. As $z$ is a unit, the labels modulo $Q$ are scalar multiples of $z$, with scalar units. If the family exponent is $u$, take an integer $k$ with $ku>1/2$. The products of $k$ ideals give $D^{ku-o(1)}$ distinct ideals. Apply the observation with $v=ku$. For a product $C$ in the resulting class, choose one factorization and write $Z_C$ for the product of its labels. Then $\gamma/Z_C$ modulo $P$ has fixed $M$-th power. After thinning, this ratio is fixed. Hence the generators modulo $Q$ belong to a single scalar line generated by a unit. The change from an $O$-basis to a $J$-basis is invertible modulo $Q$ since $J$ is prime to $P$.

In the coordinate box of side $T=D^{v/2-1/4+o(1)}$ there are $O(1+T+T^2/Q)$ points of such a line modulo $Q$. Indeed its preimage is a lattice of index $Q$. If the points span a line over $\mathbf Q$, there are $O(1+T)$ points. Otherwise two independent points in the box generate a sublattice whose fundamental parallelogram is in a constant multiple of the box. Counting disjoint translates in each coset gives $O(T^2/Q)$. This contradicts the $D^{v-1/2-o(1)}$ distinct generators. This proof uses no primality or squarefreeness of $P$.

## 2. A robust rectangle and its coordinates

Suppose (1) holds. Delete columns of degree below half the average, leaving densely many edges and every surviving column incident with $D^{\alpha-o(1)}$ rows. There exist two rows $a_1,a_2$ with $D^{\beta-o(1)}$ common columns and

$$
 e=\gcd(f^2\det(A_{a_1},A_{a_2}),P)=D^{o(1)}.
$$

Indeed the sum of common-neighborhood sizes over ordered row pairs is the sum of squared column degrees, at least $D^{2\alpha+\beta-o(1)}$. Fix a first row having a dense set of second rows with dense intersections and use angular spread. Any dense subset of these common columns gives rational rank at least two, by angular spread for $B_b$ and the unimodular pairing. For an upper bound, every square minor of size $l\ge2$ on a complete rectangle is divisible by $P^{l-2}$. Lift the rank-two matrix factorization modulo $P$ to integers and expand by columns, using at most two columns of the rank-two part. Since $H<\theta$, a sufficiently large fixed $l$ gives zero minors by (1).

Choose finitely many rows $F$ containing these first two and a dense set $\mathcal C$ of their common columns. Write

$$
 v_b=(w_{ab})_{a\in F}\in\mathbf Z^F,\qquad
 \Gamma=\sum_{b\in\mathcal C}\mathbf Z v_b .
$$

We impose the following three choices, always allowing further subsequences.

1. Require the rank $t$ to persist on every dense subset of $\mathcal C$, also on further subsequences. This is achieved by taking the least rank attainable on a dense subset.
2. Maximize this persistent rank among the possible choices of $F,\mathcal C$ retaining the first two rows. The uniform minor bound makes the maximum finite. Redundant rows beyond a basis and the first two may be omitted.
3. For a spanning subset $C$, let $I(C)$ be the maximum index of a sublattice generated by $t$ columns of $C$ in the lattice generated by all of $C$. Thin $\mathcal C$ so that for every dense subset $C$ one has $I(\mathcal C)/I(C)=D^{o(1)}$, also on further subsequences. Indeed $1\le I(\mathcal C)\le D^{O(1)}$ by the minor bound on entries and integrality. The index is monotone under inclusion for equal ranks. Take the infimum of limiting $\log_D I(C)$ attainable on dense subsets along subsequences. A diagonal selection with density loss exponent tending to zero realizes the infimum, and any fixed exponent drop on a further dense subset contradicts it.

For clarity, the quotient of indices in the last step is the product of the subgroup index $[\Gamma:\Gamma(C)]$ and the ratio of the two maximum absolute determinants in a common coordinate system. Both factors are at least one, so both are $D^{o(1)}$.

There are $D^{\alpha-o(1)}$ further rows $a$ with $D^{\beta-o(1)}$ incidences in $\mathcal C$, by the retained column degrees. For each such row, on a dense subset $C_a$ of its incidences, its entries agree with a rational linear functional $x_a$ on $\Gamma\otimes\mathbf Q$. Indeed restrict to a dense subset giving persistent rank for the augmented rectangle. The original columns still have rank $t$, and maximality prevents any increase. The same reasoning is uniform for the selected rows. If the maximum size of such a subset fell below $D^{\beta-\epsilon}$ for some fixed $\epsilon>0$ on a sequence of rows, the same selection on that subsequence would contradict the drop. Put $k_a=[\Gamma:\Gamma(C_a)]=D^{o(1)}$. Then $k_a x_a$ is integral on $\Gamma$. By Cramer's rule on a maximum determinant tuple in $C_a$, the determinant ratio bound gives

$$
 |x_a(v_b)|\le D^{H+o(1)}\qquad (b\in\mathcal C). \tag{3}
$$

The original rows in $F$ satisfy these assertions with $k_a=1$. As before all the $o(1)$ bounds are uniform, by selecting a violating sequence if necessary.

Declare a maximum determinant tuple in $\mathcal C$ orthonormal in the real span of the columns. All $v_b$ then have coordinates of absolute value at most one. Choose a basis $(g_i)_{i=1}^t$ of $\Gamma$ with
$\prod\|g_i\|\ll_t\operatorname{covol}(\Gamma)$ and $\|g_i\|\ll_t1$.
Here is a direct construction. Take a shortest vector and project the lattice orthogonally off it. The projection is a lattice since the shortest vector is primitive. Every nonzero projected vector has length at least $\sqrt3/2$ times the shortest original length, by lifting with parallel component at most half that length. Induct on dimension in the projected lattice and lift the basis in this manner. The product bound follows from the covolume identity for projection, and the length bound follows because each projected lattice is generated by vectors of bounded length.

Put $H_i=\|g_i\|^{-1}$ and let $n_b\in\mathbf Z^t$ be the coordinates of $v_b$. The product bound and Cramer's rule, followed by (3), give

$$
 |n_{bi}|\ll_t H_i,\qquad |x_{ai}|\le D^{H+o(1)}/H_i,\qquad H_i\gg_t1. \tag{4}
$$

Here $x_{ai}=x_a(g_i)$. All $H_i$ are polynomially bounded since their product is comparable to $I(\mathcal C)$.

## 3. The rank is exactly two

The initial two rows give an $R$-linear map $L:R^t\to E$ satisfying

$$
 L(n_b)=e B_b\quad\bmod P. \tag{5}
$$

Indeed apply the adjugate of their pairing matrix, with rows $z\mapsto f\iota(A_{a_i}z)$, to the two integral row forms. A determinant of gcd $e$ with $P$ is $e$ times a unit modulo $P$, so one may absorb the unit. Each $n_b$ determines $B_b\bmod P/e$, hence $Nb\bmod P/e$ and therefore $Nb$ as an integer since $\beta<\theta$. Thus each column coordinate vector occurs at most $D^{o(1)}$ times. In particular

$$
 \prod H_i\ge D^{\beta-o(1)}. \tag{6}
$$

On $\Gamma(C_a)$ the rational functional $x_a$ takes integral values, and (1), (5) give $e x_a=f\iota(A_a L)$ there modulo $P$. Since $k_a\Gamma\subseteq\Gamma(C_a)$,

$$
 e k_a x_a\equiv f k_a\iota(A_a L)\pmod P
$$

on the full lattice. Hence all $k_a x_a$ lie in the same dual-coordinate lattice

$$
 \Omega=\{u\in\mathbf Z^t : eu\bmod P\in
              \{\iota(zL):z\in E\}\}.
$$

Its index is at least $P^{t-2}/e^t$, since the set on the right has at most $P^2$ elements. Its points in the box with sides $D^{H+o(1)}/H_i$ span rank $t$ by the original rows. Thus the number of these points is at most

$$
 D^{tH+o(1)}P^{2-t}/\prod H_i . \tag{7}
$$

For this elementary box bound, choose $t$ independent points in the box. The fundamental parallelepiped they generate lies in a bounded enlargement of the box. Count disjoint translates within each coset of this sublattice and sum over cosets, as in the planar argument.

There are $D^{\alpha-o(1)}$ distinct points $k_a x_a$. In fact fix $k_a=k$, at cost $D^{o(1)}$. Two rows with the same point satisfy $fk\iota((A_a-A_{a'})L)=0$ modulo $P$. Evaluate at two columns whose $B$-determinant has gcd $D^{o(1)}$ with $P$. By (5) and the adjugate, $A_a=A_{a'}$ modulo a divisor $P/D^{o(1)}$. Their integer norms $Na,Na'$ are equal and have only $D^{o(1)}$ ideal representatives. Combining (6) and (7) yields

$$
 2H=\alpha+\beta\le tH-(t-2)\theta.
$$

Since $H<\theta$, we have $t=2$ and $H_1H_2=D^{\beta+o(1)}$.

## 4. A binary norm form with small integral coefficients

Write $L=L_1X+L_2Y$, and put

$$
 Q(X,Y)=u_B^{-1}N(L_1X+L_2Y)\in R[X,Y].
$$

At $D^{\beta-o(1)}$ distinct points $n_b$ in the box (4),

$$
 Q(n_b)=e^2 Nb\bmod P,\qquad
 \left\|Q(n_b)/P\right\|_{\mathbf R/\mathbf Z}\le
 \rho=D^{\beta-\theta+o(1)}. \tag{8}
$$

We prove the inverse estimate needed here. For each diagonal coefficient $Q_{ii}$ whose $H_i$ exceeds a fixed positive power of $D$, there is a multiplier $m_i$, $1\le m_i\le D^{o(1)}$, making its residue bounded in absolute value by $D^{\beta+o(1)}/H_i^2$. If both sides exceed a fixed positive power, the mixed coefficient admits the bound $D^{\beta+o(1)}/(H_1H_2)$ after such a multiplier.

For the diagonal case choose a dense fiber parallel to the $i$-th axis. By Cauchy–Schwarz on pair sums, it contains $\gg H_i^3D^{-o(1)}$ additive quadruples $n,n+h,n+k,n+h+k$. Subtracting the four values in (8) gives
$\|2hk Q_{ii}/P\|_{\mathbf R/\mathbf Z}\le4\rho$.
Discard the zero products. Each product $hk$ occurs at most $H_iD^{o(1)}$ times by the divisor bound. For the mixed coefficient use axis-parallel rectangles. There are $\gg (H_1H_2)^2D^{-o(1)}$ such rectangles by two applications of Cauchy–Schwarz to common fibers. Degenerate rectangles are negligible and a given product of the two side differences occurs at most $H_1H_2D^{o(1)}$ times.

In either case there are $T D^{-o(1)}$ distinct integers $s$ of absolute value $O(T)$ with $\|s\xi\|_{\mathbf R/\mathbf Z}\le4\rho$, where $T=H_i^2$ or $H_1H_2$, and $\xi$ is the appropriate coefficient divided by $P$, with the factor 2 in the diagonal case. The lattice $(s,s\xi-r)$, $s,r\in\mathbf Z$, has covolume one. If these points spanned the plane, the box bound would give $O(T\rho)$ points, which is too small. They lie on one line. Its primitive lattice generator has nonzero first coordinate of size $D^{o(1)}$ and second coordinate of size $\rho D^{o(1)}/T$, by counting the multiples in the box. This proves the estimates, including the harmless factor 2.

If some $H_i>D^{\beta/2+\epsilon}$ on a subsequence, its diagonal estimate gives $N L_i=0$ modulo a divisor $P'=P/D^{o(1)}$. Inertness implies $L_i$ is divisible by
$\prod_{p\mid P'}p^{\lceil v_p(P')/2\rceil}\ge D^{\theta/2-o(1)}$.
For every original row, $e x_{ai}=f\iota(A_a L_i)$ modulo $P$. Hence every $x_{ai}$ is divisible by an integer of size at least $D^{\theta/2-o(1)}$, whereas (4) bounds it by $D^{\alpha/2-\epsilon+o(1)}$. All vanish, contradicting rank two. Consequently

$$
 H_1=H_2=D^{\beta/2+o(1)}.
$$

Take a common multiplier $m=D^{o(1)}$ in the three inverse estimates. There is an integral form

$$
 q(X,Y)=aX^2+bXY+cY^2,\qquad |a|,|b|,|c|\le D^{o(1)},\qquad
 q\equiv m Q\bmod P .
$$

In the remainder $a,b,c$ denote coefficients. At the chosen points the integer identity

$$
 q(n_{\mathfrak b})=m e^2 N\mathfrak b \tag{9}
$$

holds since both sides are of size $D^{\beta+o(1)}<P/2$. Neither diagonal coefficient can vanish. The preceding divisibility argument would again force all original rows to have zero component along that axis, now using $\alpha<\theta$. In particular $\gcd(N L_1,P)\le D^{o(1)}$, since it divides $a$. Also $\gcd(\det(L_1,L_2),P)\le D^{o(1)}$ by evaluating (5) at two columns given by angular spread.

## 5. Products force an impossible discriminant

For $n=(x,y), n'=(x',y')$ define the integral bilinear map

$$
 F(n,n')=\big(a xx'-c yy',\ a(xy'+yx')+b yy'\big).
$$

Direct expansion gives

$$
 q(F(n,n'))=a q(n)q(n'),\qquad
 aL(n)L(n')=L_1^2F_1+L_1L_2F_2\bmod P. \tag{10}
$$

For the second identity use $aL_2^2-bL_1L_2+cL_1^2=0\bmod P$, which follows from $q\equiv m u_B^{-1}N L$. Now take the integer $k$ from the statement. Define $F_k$ by iterating $F$ from the left on $k$ column vectors, starting from the first vector and successively adjoining the others. The two coordinates of $F_k$ have size $\le D^{k\beta/2+o(1)}$ by the balanced box and the bounds on the coefficients of $q$. Induction in (10) gives
$$
 q(F_k)=a^{k-1}\prod_j q(n_j),\qquad
 a^{k-1}\prod_j L(n_j)\equiv L_1^{k-1}L(F_k)\pmod P .
$$
The linear map on the right has determinant $(N L_1)^{k-1}\det(L_1,L_2)$, of gcd $D^{o(1)}$ with $P$.

Apply the balanced-class observation to the $D^{k\beta-o(1)}$ distinct products of $k$ columns in $\mathcal C$, taking $v=k\beta>1/2$. There are this many products by the ideal divisor bound. Choose one factorization of each product in the resulting class. Write $(\gamma)=J\prod_j\mathfrak b_j$ and $\gamma=\gamma_1\xi_1+\gamma_2\xi_2$ in the reduced basis of $J$. After retaining $D^{k\beta-1/2-o(1)}$ products we have
$$
 |\gamma_i|\le D^{k\beta/2-1/4+o(1)},\qquad
 \gamma\equiv u\prod_j B_{\mathfrak b_j}\pmod P
$$
for one unit $u$, by the fixed-power identity. Apply (5) and the last product congruence and multiply by the adjugate of the linear map just described. Writing $d$ for its determinant, each coordinate $Y$ of $F_k$ satisfies
$$
                     dY\equiv l_1\gamma_1+l_2\gamma_2 \pmod P
$$
for fixed coefficients. The triples $(\gamma_1,\gamma_2,Y)$ lie in a lattice of index at least $P/\gcd(d,P)=P/D^{o(1)}$. If they had rank three, the box count of §3 would bound their number by
$$
       D^{k\beta-1/2+o(1)}\,D^{k\beta/2-\theta},
$$
which is impossible by the strict upper bound on $k\beta$ and distinctness of the generators. The generators occupy more than two rational directions since any line through zero contains only $O(D^{k\beta/2-1/4+o(1)})$ points in their box. Thus for each coordinate the rank is two, and a single rational matrix $T$ satisfies $F_k=T(\gamma_1,\gamma_2)^{\mathrm t}$ throughout. By (9) and (10),
$$
 q\big(T(X,Y)^{\mathrm t}\big)
 =a^{k-1} (m e^2)^k\,\frac{N(X\xi_1+Y\xi_2)}{NJ}
$$
on more than two directions, hence identically as homogeneous binary quadratic forms. The form on the right is nonsingular of discriminant square class $-D$. Therefore $T$ is invertible and $b^2-4ac$ has the same square class. But this is a nonzero integer of size $D^{o(1)}$, and a nonzero integer of square class $-D$ for fundamental discriminant $-D$ has absolute value at least $D/4$. This contradiction proves scalar rigidity.

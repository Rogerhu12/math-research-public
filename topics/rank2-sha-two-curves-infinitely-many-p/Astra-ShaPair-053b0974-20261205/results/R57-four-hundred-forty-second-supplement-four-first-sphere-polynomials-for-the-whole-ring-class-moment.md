# R57.442. Four polynomials on the first sphere suffice for the entire quadratic moment

Keep R441. For every sufficiently large $p\equiv1\bmod4$, with $F$ split or inert, its actual $Q_p$ is computable with $O(p\log^{O(1)}p)$ bit operations and the fixed 40 maximal-order classes, by using just four interpolation polynomials on $\mathbf F_p$ and a fixed number of evaluations per first neighbor. We give the formula. No choice of terminal color distribution from just a trace is made.

## 1. The first sphere and its four colors

Use integral quaternions $q=a+bi+cj+dk$ of norm $p$, with $a>0$ odd and $b,c,d$ even. These are in bijection with $y\in\mathbf P^1(\mathbf F_p)$ by the image line of the matrix of $q$ modulo $p$. Indeed the lines correspond to right ideals of norm $p$ by reduction, principal by R439. The 24 Hurwitz unit associates include integral quaternions: for half-integers choose the signs of a half-unit so that its doubled components reduce modulo 4 to the conjugate doubled components of the quaternion. Their product has integral coordinates since the squared norm of the doubled vector is divisible by four. For an integral representative exactly one coordinate is odd, since $p\equiv1\bmod4$. Right multiplication by one of the eight integral units now gives the stated unique normalization; the remaining half-units produce nonintegral coordinates. Denote the representative by $q_y$.

For the local matrices one may use any lift $\iota^2=-1\bmod p^2$ and
$$
 \rho(a+bi+cj+dk)=
   \begin{pmatrix}a+\iota b&c+\iota d\\-c+\iota d&a-\iota b\end{pmatrix}.
$$
Choose the identification with $\mathcal O_{F,p}$ by sending $1,w$ to $e,\rho(w)e$. At least one of $(1,0),(0,1),(1,1)$ works for $e$, since a nonscalar matrix preserves at most two residue lines. This avoids an exceptional denominator from a fixed choice of basis.

Put
$$
    c(q)=(b/2,c/2,d/2)\pmod2,\qquad
    t(v)_i=1_{v_i\equiv\pm3\bmod8}
$$
for pure $v$ of norm $30003$. The components of $c(q_y)$ have sum $(p-1)/4\bmod2$, so only four colors are possible. For products of normalized quaternions the colors add by multiplication modulo 4 (the sign of the odd scalar does not matter). In particular a product $q=q_xq_y$ has even color parity and norm $p^2$. Then
$$
      1_{\text{all coordinates of }q^{-1}vq\text{ are }\pm1\bmod8}
                  =1_{c(q_x)+c(q_y)=t(v)} .                         \tag{1}
$$
Indeed writing $q=a+B$, the numerator of the conjugation is
$(a^2-|B|^2)v+2(B\cdot v)B+2a(v\times B)$.
The first coefficient is 1 modulo 8, the second term vanishes modulo 8, and the last term adds four times the vector of the other two color bits added in each position. By even parity this is four times the color itself modulo 8. The norm denominator is $1\bmod8$, proving (1).

## 2. Each full fiber by two logarithms

For each maximal class $b$ take a fixed integral ideal $\mathfrak a_b$ prime to 2, and choose $\beta_b$ with $\mathfrak a_b\mathcal H=\beta_b\mathcal H$. Exclude the finitely many divisors of these norms, or choose other representatives there. Put
$v_b=\beta_b^{-1}w\beta_b$, an integral pure vector. Use $L_p(\mathfrak a_b)$ in the ideal convention of R441.

A point of the fiber of $G_p$ over $b$ is given by a local unit $u\in\mathcal O_{F,p}^\times$ modulo $\mathbf Z_p^\times(1+p^2\mathcal O_{F,p})$. Its lattice at $p$ after removing the rational generator $\beta_b$ is
$\beta_b^{-1}u(\mathbf Z_p+p^2\mathcal O_{F,p})$. Thus its first line $x$ must satisfy that $\rho(\beta_b)x$ represents an invertible element modulo $p$ in the chosen $F$-coordinates. There are $p-\chi$ such lines. Its second line $y$ can be any of the $p$ points other than $z=\ker \rho(q_x)\bmod p$. In fact $q_x$ has local elementary divisors $1,p$, and applying it to the $p$ non-kernel lines parametrizes all cyclic index-$p^2$ lattices above $x$, as is seen first for $\operatorname{diag}(1,p)$. A rational generator for the resulting right ideal is $\beta_b q_x q_y$. It follows that the mark is (1) at $v=v_b$, and the genus sign is $\delta(\mathfrak a_b)$.

The local unit $u$ for $y$ can be read directly from
$\rho(\beta_b q_x)\tilde y\bmod p^2$, with $\tilde y$ any lift of the line vector, using the basis $e,\rho(w)e$. This determines the unit modulo rational scalars and modulus $p^2$, since in the elementary divisor model a change of lift changes only a rational scalar modulo $p^2$. If $u_y$ is this representative, the true logarithm of the class is
$$
       H(y)= L_p(\mathfrak a_b)
                  -\frac{(u_y/\bar u_y)^{p-\chi}-1}{p\omega}\bmod p. \tag{2}
$$
The minus sign comes from converting the local idele to an ideal prime to $p$: remove a principal generator agreeing with $u_y$ locally and use its inverse away from $p$.

Use the coordinate $y=(y,1)$ at finite points and $(1,0)$ at infinity. Set
$$
  R_z(y)=
     \begin{cases}
        1/(y-z) & z,y\text{ finite},\\
        0 & z\text{ finite},\ y=\infty,\\
        y & z=\infty .
     \end{cases}
$$
There exist $A,B\in\mathbf F_p$, $B\ne0$, with $H(y)=A+B R_z(y)$ on the whole child set. Indeed choose input vectors $v_0,v_1$ for $R_z=0,\infty$, respectively, so the lines are $v_0+R_z v_1$. Take $v_0=(1,0), v_1=(z,1)$ for finite $z$, interchanging the coordinate axes for infinite $z$. Their images are a unit $u_0$ and $p u_1$, with $u_1/u_0$ not rational modulo $p$ by the determinant valuation one. Expanding the conjugate ratio of $u_0+p R_z u_1$ modulo $p^2$ proves the assertion and nonzero slope for either splitting type. Thus (2) need only be computed at $R_z=0,1$.

## 3. The four interpolation polynomials

For each color $c$, form the unique polynomial $P_c$ of degree at most $p-1$ taking values $1_{c(q_y)=c}$ on the finite points $y\in\mathbf F_p$. Store separately the total count $N_c$ including infinity. For each $(b,x)$ use the target color $c=t(v_b)+c(q_x)$ and put
$$
 M_0=N_c-1_{c(q_z)=c},\qquad
 (M_1,M_2)=
 \begin{cases}
      (-P_c'(z),-P_c''(z)/2)& z\ne\infty,\\
      (-[Y^{p-2}]P_c,-[Y^{p-3}]P_c)&z=\infty.
 \end{cases}
$$
These are exactly the sums of $R_z^i$ over the eligible children of that color, for $i=0,1,2$. For finite $z$ expand $P_c(z+h)$ and sum against $h^{-i}$ over nonzero $h$; for $i=1,2$ only degree $i$ survives and contributes its negative. At infinity use the ordinary power sums for $y^i P_c(y)$. This proves
$$
           Q_p=\sum_{b,x}\delta(\mathfrak a_b)
                         (A^2 M_0+2AB M_1+B^2 M_2).                 \tag{3}
$$
Both the omitted backtrack and the point at infinity are included in these conventions.

Equivalently interpolate on the child coordinate $t=H(y)$ by the degree-$\le p-1$ polynomial $D_{b,x}(t)$ giving the mark of the corresponding child. Its contribution before the genus sign is exactly $-[t^{p-3}]D_{b,x}$. Adding a constant to this child function never affects that coefficient. This reformulation uses the actual global logarithm origin, not an arbitrary independent translation in each fiber.

The first sphere can be listed by bucketing pairs of squares by their sum, then matching complementary sums to $p$ with the indicated parities. The two lists take $O(p)$ pairs, and the matching outputs are precisely the normalized quaternions. The root of $-1$ modulo $p^2$ may be found by search modulo $p$ and one lift. All local rational operations, exponentiations and class constants in (2) cost $\log^{O(1)}p$ bits of work per child evaluated, with the fixed ideals and generators precomputed. Standard product-tree interpolation and multipoint evaluation of the first two derivatives over $\mathbf F_p$ take $O(p\log^{O(1)}p)$ bit operations by fast polynomial multiplication. More explicitly, for the interpolation tree the total product is $Y^p-Y$ with derivative $-1$. Start with the negative indicator at the leaves and combine the two numerators by multiplying each by the other subtree's product and adding. For evaluation propagate polynomial remainders down the same tree. Fast multiplication here also follows by packing residues with sufficient $O(\log p)$-bit spacing into integers, and fast division by reversing monic polynomials and Newton inversion. Each level therefore costs only $p\log^{O(1)}p$ bit operations. The remaining sum has $40(p-\chi)$ terms.

As small checks independent of any large-prime comparison theorem, at $p=13,17,29,37,41$ the squares $Q_p^2\bmod p$ obtained from (3) are respectively $10,8,4,9,4$. They also follow by the full graph enumeration of R439 §3 with $25$ replaced by $p^2$, starting from a primitive pure vector of norm $30003p^4$, replacing the additive characters by the ideal logarithm of R441, and using split generators among $19,11,13,17,23,31,37,41$ other than $p$. For the ideals $(\ell,w+r)$ take the smaller nonnegative root of $-30003$, so the corresponding graph root is $p^2 r\bmod\ell$. A generator of each fortieth power can be found by shortest-vector reduction in that two-dimensional principal ideal. A changed starting class can change the sign of the moment but not its square, by inversion and the vanishing lower moments. The estimates above neither prove nor assume that (3) is nonzero for unbounded $p$.

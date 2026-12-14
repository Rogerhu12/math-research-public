# R4507 — The original Fermat wild digit on the first inert sphere and a transverse derivative of its three color polynomials

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-the-original-fermat-wild-digit-on-the-first-inert-sphere-and-a-transverse-derivative-of-its-three-color-polynomials.md)。以下保留全部证明正文。

# The original Fermat wild digit on the first inert sphere and a transverse derivative of its three color polynomials

Let $p$ be a sufficiently large inert study prime, $q=19$ or $37$, and use the [one-sphere reading](../notes/2026-12-14-one-inert-sphere-and-fixed-rational-functions-with-disjoint-divisors-read-both-original-fermat-digits.md), with old vector $v$, functional $\ell$, and matrix coefficient $\phi=\ell\rho(\cdot)v$. Its sphere of radius two can be evaluated on $p+1$ representatives of norm $p$ without constructing any norm-$p^2$ quaternions. The constant part of the reading is exactly twice the [fixed signed first Fourier coefficient](../notes/2026-12-14-the-first-unprojected-coefficients-of-the-two-original-fermat-rows-are-the-logarithms-of-two-explicit-independent-rational-numbers.md), with the sign specified below. The remaining sum uses the derivative of the interpolation polynomial of three actual old vectors. Even after removing the entire known component at each label, the derivative has a transverse direction at some label of each of the three colors.

## The first sphere and its derivative

Let $\mathcal D=\{y\in\mathbf F_{p^2}^\times:y^{p+1}=-1\}$. For $h=a_h+b_hJ$ running over the primitive norm-$p$ left classes, label the class by $y_h=b_h/a_h\bmod p$. This is the same cyclic-kernel bijection as at depth two. Set $V_{y_h}=\rho(h_3^{-1})v$. Use the fixed lattice of the old local representation, with $p$ away from its denominators. Then $\sum_y V_y=0$ by $a_p(f_0)=0$. Let $Q(Z)$ be the vector polynomial of degree at most $p$ interpolating these values after reduction, and set $L(x)=xQ'(x)$.

For every $x\in\mathcal D$ one has
$$
                L(x)=\sum_{\substack{y\in\mathcal D\\y\ne x}}
                            V_y\,\frac{y/x}{1-y/x}.                      \tag{1}
$$
To see this test on $Q(Z)=Z^k$, $0\le k\le p$. On the group of order $p+1$ put $b_j=\sum_{s\ne1}s^j/(1-s)$. Pairing $s,s^{-1}$ gives $b_0=p/2=0$ in characteristic $p$ and $b_1=b_0-p=0$. For $1\le j\le p$ the difference $b_{j+1}-b_j$ is one, because the full nontrivial character sum is zero. Consequently $b_{k+1}=k$, including the endpoints. This proves (1).

Write $o_h=b_h/a_h$ before reduction, let $\hat y_h$ be the Teichmüller lift of $y_h$, and put
$$
    \Delta_h=(o_h/\hat y_h-1)/p\bmod p,\qquad
    x_h=a_h/\bar b_h\bmod p,\qquad
    M_h=(Nb_h)^{-1}\rho(h_3^{-1}) L(x_h)-\Delta_h v.                   \tag{2}
$$
The label $x_h$ is the kernel label of the actual conjugate quaternion $h^\#=\bar a_h-b_hJ$, since $N b_h=-N a_h\bmod p$. In particular $\rho(h_3^{-1})V_{x_h}=v$. This uses the trivial central action and the invariance of $v$ under the left units when choosing a representative for $h^\#$.

For a neighbor $l$ of norm $p$, the product $lh$ moves forward exactly when $y_l\ne x_h$. Its depth-two label is given modulo $p^2$ by the exact quaternion identity
$$
 \frac{b_{lh}}{a_{lh}}
     =o_h+\frac{p\,o_l}{a_h^2(1-o_l\bar b_h/a_h)} .
$$
On forward edges all the denominators are units. Thus
$$
  M_h=\sum_{l:\,y_l\ne x_h}
          \frac{(b_{lh}/a_{lh})/\hat y_h-1}{p}\,
                               \rho(h_3^{-1}l_3^{-1})v\pmod p.           \tag{3}
$$
Indeed the forward vectors sum to $-v$ by the adjacency identity and the excluded neighbor. The rational part of the sum equals the first term of (2), by (1) and $x_h/(y_h a_h^2)=1/Nb_h$. In particular this whole vector is independent of the choice of representative of the first vertex. Changing that representative permutes the forward edges and leaves the depth-two labels unchanged.

## The original signed sum

Write $c_g=\chi_q(g)/3$ for the real cubic weight on the fixed nonhorizontal norm-$q$ left classes and use the Laurent polynomial $D_g(Z)=(a_g-Z\bar b_g)(\bar a_g+b_g/Z)$. All quantities on the right of the following identity use either those fixed representatives or the first norm-$p$ sphere:
$$
 u_p U_{q,p}/p
   =-2a_1(F_{q,p})+
       \sum_g c_g\sum_h
            \frac{y_h D_g'(y_h)}{D_g(y_h)}
                         \ell\rho(g_3^{-1})M_h\pmod p .                 \tag{4}
$$
At a depth-two label $z=\hat y_h(1+p\tau)$, the Fermat quotient in the one-sphere reading is $Q_p(D_g(\hat y_h))-\tau y_h D'_g(y_h)/D_g(y_h)$ modulo $p$. The expression is integral because $D_g(\hat y_h)$ is a rational unit at $p$ and $D_g$ has no zero at the reduction in question. Summing the constant over the forward neighbors gives the factor $-\phi(g_3^{-1})$. For all $p+1$ first vertices the Teichmüller labels are exactly the roots of $Z^{p+1}=-1$. Hence
$$
                   \prod_h D_g(\hat y_h)=
                      N(a_g^{p+1}+\bar b_g^{p+1}).
$$
All entries of the fixed active old $g$ are units for sufficiently large $p$. Write $a^p/\bar a=1+p e(a)$ locally. Then $e(a)+e(\bar a)=Q_p(Na)\bmod p$. Using $Na_g+Nb_g=q$ gives
$$
 Q_p\!\left(N(a_g^{p+1}+\bar b_g^{p+1})\right)
       =2Q_p(q)-\frac{Na_g\,Q_p(Na_g)+Nb_g\,Q_p(Nb_g)}q\bmod p .
$$
The term involving $Q_p(q)$ drops out by the zero signed scalar mass. The remaining expression with weights $c_g\phi(g_3^{-1})$ is $-2a_1(F_{q,p})$ by the actual first-coefficient formula. The overall signs in (4) use $u_p U_{q,p}/p=-S^*_{q,p^2}(Q_p(Na))$. The variable part is (3) with the displayed logarithmic derivative.

## The three colors and the trace-zero input

Take an invariant positive Hermitian metric for the fixed unitary local representation. Its $\langle\Gamma,\sqrt{-3}\rangle$-fixed space is one-dimensional; thus $\ell$ is its normalized inner product with $v$. All the norm-$p$ vectors have norm one, and every pair has inner product $1$ or $-1/2$. Indeed $\phi(h'_3h_3^{-1})$ can be computed on the integral representative $h'h^\#$ of norm $p^2\equiv1\bmod3$, by the two old norm shapes at $3$. The value one means equality. Since $\sum V_y=0$, the color class of any one vector has size exactly $s=(p+1)/3$ by pairing with it. Thus the three vectors form a regular triangle with sum zero. In their plane one can use any two as a rational basis and reduce it at large $p$. In this basis each $V_y$ belongs to $\mathbf F_p^2$. Formula (1) now gives
$$
                   L(x)+L(x)^{(p)}=V_x .
$$
Here Frobenius acts on the scalar coordinates in this rational basis. Indeed $(y/x)^p=(y/x)^{-1}$ and the two corresponding kernels sum to $-1$. In the transported plane choose the transported rational basis when using this identity. One also has $\Delta_h+\Delta_h^p=-1/Na_h=1/Nb_h$ by taking the norm of $o_h/\hat y_h$. Consequently the entire deterministically nonzero trace $V_{x_h}$ cancels in (2). Formula (3) gives the actual first wild moment, in its trace-zero coordinates.

There is nevertheless an unconditional transverse contribution, one that no choice of the first-vertex lift can cancel. Let $A_0,A_1,A_2$ partition $\mathcal D$ according to the three vectors, and put
$$
             P_i(Z)=\prod_{y\in A_i}(Z-y),\qquad
                   P_0P_1P_2=Z^{p+1}+1 .
$$
If $x\in A_i$, collinearity of $L(x)$ with $V_x$ is equivalent to equality of the two other color coefficients in (1). These coefficients are $xP'_j(x)/P_j(x)-s$ and $xP'_k(x)/P_k(x)-s$. Suppose this collinearity holds at every point. Since $(P_0P_1P_2)''=0$, at $x\in A_i$ it follows that $P_i''P_j+4P_i'P_j'=0$ for either other color $j$. Thus
$$
                D_{ij}=P_i''P_j+4P_i'P_j'+P_iP_j''
$$
vanishes on $A_i\cup A_j$. Its degree is less than $2s$, so it vanishes identically. For all distinct $i,j,k$, subtracting $P_jD_{ik}$ from $P_kD_{ij}$ gives
$$
            \big(P_i^4(P_j'P_k-P_j P_k')\big)'=0 .
$$
The polynomial inside has degree at most $6s-2=2p$. Its Wronskian factor is nonzero since $P_j/P_k$ has simple zeros. A nonzero polynomial of degree at most $2p$ with zero derivative has at most two distinct geometric zeros. The factor $P_i$ alone has $s>2$, a contradiction.

Finally multiplication on the right by $\omega\in\mu_3$ rotates the three colors. In fact the Gram value between $V_h$ and $V_{h\omega}$ is $\phi(h\omega h^{-1})=-1/2$. For $Nh=p\equiv2\bmod3$ both $a_h,b_h$ are units at $\delta$, while the $J$-coordinate of this conjugate is $a_h b_h(\bar\omega-\omega)/p$ of exact $\delta$-valuation one. This rotation multiplies the first kernel label by $\bar\omega/\omega$ and acts linearly on the old vectors, so collinearity of $xQ'(x)$ with $V_x$ is invariant under rotation. The preceding contradiction supplies a transverse label in each color. The inverse label of every such vertex is realized by a conjugate norm-$p$ representative, and (2) at that vertex retains its transverse direction under any first-level unit lift. This pointwise statement leaves the full signed sum in (4) to be controlled.

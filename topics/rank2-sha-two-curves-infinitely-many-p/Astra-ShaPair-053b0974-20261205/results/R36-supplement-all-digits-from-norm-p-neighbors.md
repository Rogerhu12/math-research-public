# All digits of the original second coefficient from the norm-$p$ Hurwitz neighbors

Fix either original row and a sufficiently large split study prime $p=\pi\bar\pi$ in the place $(\pi)$. **Proved intermediate result.** Use the fixed definite function $V=V_d$, its old-level normalization, and the ordinary stabilized toric series $\theta$ of [R36](R36-fixed-definite-form-and-integer-potentials-for-the-original-series.md). Set $s=[T^2]\theta$. Its nonvanishing is equivalent to finiteness of the full usual primary group at this particular prime. The following computation of $s\bmod p^h$ at any precision requires the $p+1$ first neighbors, represented by integral Hurwitz quaternions of norm $p$, and a linear system with $O_d(ph)$ variables over $\mathbf Z/p^h\mathbf Z$. The finite set of old level states is independent of both $p$ and $h$. No norm-$p^j$ quaternions for $j>1$ are required. The procedure gives no uniform precision at which a nonzero digit must occur as $p$ varies.

### An integral measure on the full local projective line

Let ${\cal T}_p$ be the tree of homothety classes of lattices in $\mathbf Q_p^2$, with standard base vertex $o$. Identify its boundary with $\mathbf P^1(\mathbf Q_p)$. A vertex $x$ at distance $j\ge1$ from $o$ specifies the closed-open set $B(x)$ of ends whose path from $o$ passes through $x$. Write $x^-$ for its parent. Keep a compact old adelic representative $c$ outside $p$; the possible states lie in the quotient of the local Hurwitz compact groups at the fixed old places by an open subgroup. More explicitly, one may choose the subgroup to be normal, inside the compact stabilizer of the fixed function $V$. This makes the set of states finite and permits all the left multiplications by integral units below. All other spherical factors and the definite weight-zero factor at infinity are fixed. In the order of the original finite old sum, $V(g)=\sum_u\tau(u)\Phi(g\,u_{\rm old}\,g_d)$, an old state $c$ is to the left of all the original translates. Put $V_c(x)=V(cg_x)$ for any $p$-component carrying $o$ to $x$, with $V_c(o)=V(c)$. The center acts trivially and $V$ is spherical at $p$, so this is well defined.

There is a bounded $\mathbf Z_p$-valued measure $\mu_c$ with
$$
       \mu_c(B(x))=\bar\pi^{-j}
                 \big(V_c(x)-\bar\pi^{-1}V_c(x^-)\big).              \tag{1}
$$
Indeed $V_c$ takes integer values and $\bar\pi$ is a $p$-unit. Sum over the $p$ children of $x$: their unweighted $V_c$-sum is $a_p(E_1)V_c(x)-V_c(x^-)$, while $a_p(E_1)-p\bar\pi^{-1}=\bar\pi$. Thus the child masses sum to the parent mass. At the root define the total to be the sum over its $p+1$ neighbors. This defines all the bounded measures directly, independently of any choices of primitives on a finite cycle.

For $c=1$, restrict (1) to the unit slopes $\mathbf Z_p^\times\subset\mathbf P^1(\mathbf Q_p)$. Its pushforward by $\ell(z)=\log\langle z\rangle/\log(1+p)$, multiplied by $1/2$, is the original $\theta$. Indeed, at a finite depth $j$, summing $V(x)$ over all unit lifts with prescribed principal logarithm gives $2\Theta_j$, by the class-number-one presentation with its common Gaussian-unit divisor. The corresponding parent term gives twice the unnormalized lift of $\Theta_{j-1}$ (in depth one its base value vanishes by the unweighted old toric period). Equation (1) is exactly the ordinary stabilization, including $\bar\pi^{-j}$. As $\theta\in T^2$, its zeroth and first moments vanish. Consequently
$$
                       4s=\int_{\mathbf Z_p^\times}\ell(z)^2d\mu_1(z).
                                                                    \tag{2}
$$

### The branch substitutions and their integral coefficients

Label the $p+1$ first balls by $a\in\mathbf P^1(\mathbf F_p)$, writing $B_a$. Let $\alpha_a$ be a primitive norm-$p$ Hurwitz generator for the right ideal of elements with image lattice the neighbor $x_a$. Existence follows from the index $p^2$ of that right ideal and norm-Euclidean principality. It is harmless to take all the primary integral generators in the preceding first-layer calculation. Let $a^*\in \mathbf P^1(\mathbf F_p)$ be the kernel line of $\alpha_a\bmod p$. The image under $\alpha_a$ of the complement of $B_{a^*}$ is $B_a$, and the $p$ sets $\alpha_a B_b$, $b\ne a^*$, are its children. In fact the edge from $o$ to $\alpha_a o$ has distance one, and the direction based at $\alpha_a o$ going back to $o$ is exactly the image of $B_{a^*}$. Equivalently $\alpha_a\bmod p$ is a rank-one matrix with image line $a$; its adjoint interchanges kernel and image. The resulting bijections preserve all subsequent relative depths.

Write $c_a=\alpha_a^{-1}c$ on the factors away from $p$, taking its state modulo the fixed compact level. The finite-place components away from $p$ are integral units since $N(\alpha_a)=p$. Left invariance of $V$ under the rational quaternion gives $V_c(\alpha_a x)=V_{c_a}(x)$, including $x=o$. Formula (1), on every descendant in the complement of $B_{a^*}$, now gives the exact identity
$$
    \mu_c|_{B_a}
       =\bar\pi^{-1}\sum_{b\ne a^*}
                   (\alpha_a)_*\big(\mu_{c_a}|_{B_b}\big).            \tag{3}
$$
Both terms in (1), including the evaluation at the parent of the first child, have been transported.

Use integral affine coordinates $w_b:B_b\to\mathbf Z_p$. For $b\ne0,\infty$ choose $w_b(z)=(z/\omega(b)-1)/p$, for $b=0$ choose $w_0(z)=z/p$, and for the infinity ball choose $w_\infty(z)=1/(pz)$ with $w_\infty(\infty)=0$. If $G_b$ denotes the inverse fractional linear chart, then $v_p(\det G_b)=1$ for its displayed natural representative. Put $T_{a,b}(w)=w_a(\alpha_a G_b(w))$ for $b\ne a^*$. Its fractional linear matrix can be written
$$
              \begin{pmatrix}A&B\\C&D\end{pmatrix},
       \qquad A,B\in\mathbf Z_p,\quad D\in\mathbf Z_p^\times,\quad
                 C\in p\mathbf Z_p,\quad AD-BC\in p\mathbf Z_p^\times .
$$
For clarity, write a finite ball as $G_b(w)=(s_b+p u_bw,1)$ in homogeneous coordinates with $u_b$ a unit, and the infinity ball as $G_\infty(w)=(1,pw)$. Its reduction is a nonzero vector on line $b$, so its image under $\alpha_a$ has a nonzero pivot on line $a$. In an affine chart for $a$, the pivot gives the denominator, unit at $w=0$, with linear term in $p\mathbf Z_p$. The other component minus the scalar multiple prescribed by $a$ is divisible by $p$ identically, so division by $p$ in $w_a$ leaves an integral numerator. For $a=\infty$ take the first component as the pivot instead. The determinant of $G_a^{-1}\alpha_a G_b$ has valuation $-1+1+1=1$ with these very pivots. In particular
$$
       T_{a,b}(w)=\frac BD+\frac{AD-BC}{D^2}
                                   \frac{w}{1+(C/D)w}.
$$
For all $k,r\ge0$ the coefficients $c_{a,b}(k,r)=[w^r]T_{a,b}(w)^k$ are integral with $c_{a,b}(k,r)\in p^r\mathbf Z_p$. This follows from the geometric expansion and multiplication, and holds uniformly in $k$, including the constant case.

### The finite integral system at any precision

Let $m_{c,a,k}=\int_{B_a}w_a^k\,d\mu_c$. The $k=0$ entries are the directly known first-neighbor masses (1). All other entries are integral and (3) gives
$$
 m_{c,a,k}=\bar\pi^{-1}\sum_{b\ne a^*}
                 \sum_{r\ge0} c_{a,b}(k,r)\,m_{c_a,b,r}.              \tag{4}
$$
The sums converge since the coefficients in column $r$ belong to $p^r\mathbf Z_p$. The operator on the positive-index columns has sup norm at most $p^{-1}$ on the Banach module of bounded arrays. Thus (4) has exactly one bounded solution for any prescribed zeroth-column masses, by the convergent geometric inverse $1+K+K^2+\cdots$.

Modulo $p^h$, all columns $r\ge h$ vanish. Restricting (4) to $1\le k<h$ gives a square linear system $I-K_h\equiv I\bmod p$, of dimension at most $(p+1)(h-1)$ times the fixed number of old states. Its inverse modulo $p^h$ is $\sum_{u=0}^{h-1}K_h^u$. For $k\ge h$, any desired $m_{c,a,k}\bmod p^h$ is now obtained by the same row of (4), using only the solved columns and the known zeroth column. At $h=1$ the positive-index block is empty.

On every unit first ball the weight in (2) has the same expansion,
$$
  \ell(z)^2=\frac{\log(1+pw_a)^2}{\log(1+p)^2}
    =\sum_{k\ge2}
       \frac{2(-1)^k H_{k-1}\,p^k}{k\log(1+p)^2}\,w_a^k,
               \qquad H_n=\sum_{i=1}^n\frac1i .                     \tag{5}
$$
The coefficient has valuation at least
$k-2-\lfloor\log_p k\rfloor-\lfloor\log_p(k-1)\rfloor$. For $p\ge5$, $2\lfloor\log_p k\rfloor\le k/2$ for $k\ge4$; keeping $k\le2h+6$ is sufficient for precision $p^h$. Equations (2), (4), and (5) therefore recover the true second coefficient modulo $p^h$ from the claimed finite data. Teichmüller representatives and the chosen Gaussian unit root can be Hensel lifted in $\mathbf Z_p$; no varying division field is required for these arithmetic operations. In a direct implementation one may retain extra guard digits for the explicit denominators in the rational coefficients of (5), or use the displayed valuation bounds and compute $\log(1+p)/p$ as a unit. No signs of the old packet and no nonbacktracking branches have been omitted.

This is an integral contraction for the original all-depth study-prime reading. It proves that one can work with the fixed definite set and its first-neighbor generators even at high precision. It does not force the sequence of computed digits for at least one of the two rows to leave zero for infinitely many different study primes.
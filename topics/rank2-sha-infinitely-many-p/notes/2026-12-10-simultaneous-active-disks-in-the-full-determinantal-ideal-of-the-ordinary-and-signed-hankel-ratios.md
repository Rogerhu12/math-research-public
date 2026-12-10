# Simultaneous active disks in the full determinantal ideal of the ordinary and signed Hankel ratios

Use the physical ratio, the positive-tail ideal $J_m(L)$ outside the fixed normalization set, and the good marked prime $p>3$ of [the endpoint residue theorem](2026-12-10-the-residues-of-the-hankel-pade-matrices-and-the-full-quadratic-limit-at-an-active-first-layer.md). Suppose the entire usual primary group is infinite. Let $h$ be the least positive integer for which at least one residue disk has nonzero mass or first moment for the bounded original ratio measure $\mu$. Put
$$
 d=p^{h-1},\qquad b=v_p(d!)=(d-1)/(p-1),\qquad \tau=1+v_p L.
$$
Call a parent disk modulo $d$ active if some child modulo $pd$ has nonzero mass or first moment in characteristic zero; write $s$ for the number of active parents. Thus $1\le s\le d$. We prove, on the same original integral grid,
$$
 \limsup_{m\to\infty} \frac{v_{\mathfrak p}J_m(L)}{m^2}
                   \le \frac{d\tau+b}{s}.
 \tag{1}
$$
If all $d$ parents are active and $p-\chi_K(p)\mid L$, the [native lower bound, (2)](2026-12-10-the-residue-disks-of-a-twice-integrated-physical-measure-and-the-two-local-hankel-bounds.md) makes this a limit equal to $\tau+b/d$. The hypothesis uses the actual child sums on each specified parent. Existence of an individual nonzero raw coefficient on a finer layer need not make that child sum nonzero. In (1) even one active parent yields an upper bound for every large matrix size.

## Interpolation on all parent disks

Use $y=(\exp(\lambda t)-1)/\lambda$, with the native subgrid multiplier when necessary, and $Z=\exp(\lambda t)$. For $0\le A<d$ set $y_A=y(A)$ and
$$
 v=P(y)=\frac{\prod_{A=0}^{d-1}(y-y_A)}{d!},\qquad
 K(Z)=\lambda^d d!\,P(y)=\prod_{A=0}^{d-1}(Z-\exp(\lambda A)).
$$
On the disk $t=A+du$ the coordinate $v$ has an integral analytic inverse $u=T_A(v)$ converging on a slightly enlarged disk, with $T_A(0)=0$ and with reduction a nonzero scalar times $v$. The reduction of $v$ on this disk really labels its $p$ children by $\mathbf F_p$. Indeed $y(t)-y(A)$ divided by $d$ reduces to $u$, and $(y_A-y_B)/(A-B)$ is congruent to one for $A\ne B$. The remaining slope is the reduction of the rational unit $d\prod_{B\ne A}(A-B)/d!$. Write $Y_A(v)=y(A+dT_A(v))$. The inverse of the Vandermonde matrix with entries $Y_A(v)^e$, $0\le e<d$, has entries convergent on a fixed slightly enlarged disk in $v$. The proof and the nonvanishing valuation of every difference are given in the [disk algebra of the original double primitive](2026-12-10-the-residue-disks-of-a-twice-integrated-physical-measure-and-the-two-local-hankel-bounds.md). In particular, for each parent, active or otherwise, the function $\mathbf1_A$ on the disjoint union is represented there by
$$
                 \mathbf1_A=\sum_{e<d} y^e \sum_{j\ge0}\alpha_{A,e,j}v^j,
 \qquad |\alpha_{A,e,j}|_p\le C R_0^{-j},\quad R_0>1 .
 \tag{2}
$$
Both constants are fixed with $p,L,h$. The denominators in this inverse Vandermonde are allowed.

Because each parent has zero mass and first moment, $\nu(Q)=\int I^2Q\,d\mu$ is the sum of its separate disk functionals $\nu_A$. In $u=(t-A)/d$ the latter is $d^2$ times the functional defined by taking two primitives in $u$. For $0\le e\le2d$, following the change of coordinate in each such primitive gives the useful linear bound
$$
                  |\nu_A(y^e v^n)|_p\le C_1(n+1),\qquad n\ge0 .
 \tag{3}
$$
In fact in the integral of $(u-u')Y_A(v')^e(v')^n\,du'$ the coefficients of $Y_A(v')^e T_A'(v')$ and of $T_A(v')Y_A(v')^e T_A'(v')$ decay geometrically. The term of degree $\ell$ is divided only by $n+\ell+1$. Its reciprocal has norm at most $n+\ell+1$, and $u,v$ are integral on every child. The two basepoint constants disappear by the separate moment equalities. This proves (3) with $d^2$ included.

For $\mathbf1_A$ let $\Phi_{A,J}(y)$ denote the finite truncation of (2) at $j=J$. For any fixed integer $a\ge1$ write $R=a+p-1$ and $q=p^H$. Given any fixed extra precision $c$, one may choose $J$ independent of $H$ so that, for every pair of parents and $n<(R+a)q$,
$$
 q\Big(\nu(\Phi_{A,J}\Phi_{B,J}v^n)
                  -\mathbf1_{A=B}\,\nu_A(v^n)\Big)\in p^c\mathcal O .
 \tag{4}
$$
To check this, expand the difference of products using both full series (2). Each omitted summand has at least one of $j,j'$ greater than $J$. By (3) its norm after the factor $q$ is at most
$C_2 R_0^{-(j+j')}(n+j+j'+1)/q$ in ordinary real notation. The bound tends uniformly to zero as $J$ grows, since $n/q<R+a$. The series converge for the primitive, and the full product is exactly $\mathbf1_{A=B}\mathbf1_A$. This pays the approximation on every inactive parent as well as every active one.

## Left inverses and minors of the common integer grid

On the $A$-th parent and for $j\in\mathbf F_p^\times$, define
$$
 B_{A,j}=\int_{\bar v=j}d\mu_A,\qquad
 A_{A,j}=\int_{\bar v=j}u\,d\mu_A,
$$
where $\mu_A$ is the actual restriction expressed using $u$. On every active parent at least one of these quantities for $j\ne0$ is nonzero, since both sums including $j=0$ vanish. Let $\kappa_A$ be their minimum valuation. In the Gauss field on a new variable $W$ form
$$
 w_{A,j}(W)=\frac{T'_A(W)\bigl(A_{A,j}-T_A(W)B_{A,j}\bigr)}{p^{\kappa_A}} .
 \tag{5}
$$
These weights are integral, and at least one is a unit for each active $A$: the reduction of $T_A$ is a nonconstant linear function and its derivative is a unit. The endpoints $\omega(j)$ have distinct residues. The Padé residue argument therefore gives an integral left inverse of the $(a+p-1)$-by-$a$ matrix with $(i,j')$ entry $\sum_{j\ne0} w_{A,j}(W)\omega(j)^{i+j'+1}/(i+j'+1)$, in the completed Gauss valuation ring, and of any sufficiently accurate polynomial truncation.

More explicitly, order the $Rq$ local rows and $a q$ columns by their indices modulo $q$, with the column residues reversed. The matrix of $(q/(d^2 p^{\kappa_A}))\,\nu_A(v^{i+j'})$ is the nilpotent-shift evaluation of such a polynomial matrix modulo an integral multiple of $p$ and a perturbation of rank bounded independently of $H$. This is the [endpoint residue theorem, (5)–(7)](2026-12-10-the-residues-of-the-hankel-pade-matrices-and-the-full-quadratic-limit-at-an-active-first-layer.md) in the coordinate $T_A$. Its expansion has coefficient series $T'_A(W)(u-T_A(W))$ in place of $(t-\vartheta(W))/(1+\lambda W)$. Its coefficients are again integral and decay geometrically. For $q\nmid n+\ell+1$ use the trivial factor $q/(n+\ell+1)$ until the valuation of $n+\ell+1$ is greater than $H-\kappa_A-1$. Beyond that threshold the endpoint integrand can be replaced by its Teichmüller value to precision exceeding $\kappa_A+1$; the sums $A_{A,j},B_{A,j}$ then pay $p^{\kappa_A}$. For $n+\ell+1=kq$ the same replacement, to the fixed precision $\kappa_A+v_p(k)+1$, gives the coefficient of (5) divided by $k$. Geometric coefficient decay handles the entire remaining tail. This checks the normalization even when every nonzero actual child moment is nonunit.

Take the direct sum over the $s$ active parents. Apply (4) with $c>2v_p(d)+\max_A\kappa_A$. The resulting direct-sum matrix can be replaced, modulo an entrywise multiple of $p$, by the *actual* rectangular matrix with rows $(A,i)$, columns $(B,j')$, and entries
$$
             \frac{q}{d^2p^{\kappa_A}}
                   \nu(\Phi_{A,J}\Phi_{B,J}v^{i+j'}) .
 \tag{6}
$$
Use the integral polynomial left multipliers from the endpoint theorem on its diagonal blocks. Their products on the approximating diagonal blocks are multiplications by polynomials with nonzero reductions in the nilpotent-shift module. Their total residual rank is $s a q-O_{p,L,h,a}(1)$, even after clearing the finitely many wraparound rows. The perturbation in (4) is a multiple of $p$ after every left multiplier. Saturating the annihilator of the bounded-rank correction and applying Cauchy–Binet therefore shows that (6) has a minor of size $m=s a q-O_{p,L,h,a}(1)$ and valuation at most zero. Undoing the row factors costs $O_{p,L,h,a}(m\log(2m))$ in absolute value.

For each $A$, multiply $\Phi_{A,J}$ by a fixed nonzero scalar to make it a polynomial in $Z$ with integral coefficients. This is possible since it already is a finite polynomial in $y=(Z-1)/\lambda$ and $v=K(Z)/(\lambda^dd!)$. It costs a fixed valuation per selected row or column, independent of $H$. The tests used on the physical integer grid are now the products of these fixed integral polynomials and $K(Z)^i$ in the rows and $K(Z)^{j'}$ in the columns. All their pairings are integral linear combinations of integer-grid entries, including the common $\lambda^2$ factor. Thus (6) controls the *original* determinantal minimum; no local projection has been applied to $J_m(L)$.

Each index among $0,\ldots,Rq-1$ can occur at most $s$ times in the selected rows, and likewise in the columns for $0,\ldots,aq-1$. The sum of the selected indices is at most
$$
                m^2/s+(p-1)qm+O_{p,L,h,a}(m).
$$
Indeed the largest possible row indices occupy the final $a q$ indices, each repeated $s$ times, up to a bounded number of omissions; the columns use the full interval up to a bounded number of omissions. Since $v_p(\lambda^d d!)=d\tau+b$, the analytic determinantal minimum at this $m$ is at most
$$
          \frac{d\tau+b}{s}\left(1+\frac{p-1}{a}\right)m^2
                         +O_{p,L,h,a}(m\log(2m)).
$$
To get all sizes, choose $A_0\le m/(s q)<p A_0$ and $a=\lfloor m/(s q)\rfloor+2$, then use monotonicity of the analytic determinantal minima and let $A_0$ tend to infinity. Shifting both lists of arguments to the positive tail transfers the bound, including the decaying ordinary inner-ball term. This proves (1).

An active parent count at this first depth can be smaller than the number of disks on which the measure has support. If the measure is known to be entirely supported on a single disk of depth $h-1$, one instead factors out $\exp(\lambda A(x+y))$ and changes scale to $d\lambda$ on that disk. The endpoint theorem then gives the all-size coefficient $\tau+h-1$ on its native analytic grid. The quantity in (1) uses the complete physical distribution even in the absence of this support hypothesis.
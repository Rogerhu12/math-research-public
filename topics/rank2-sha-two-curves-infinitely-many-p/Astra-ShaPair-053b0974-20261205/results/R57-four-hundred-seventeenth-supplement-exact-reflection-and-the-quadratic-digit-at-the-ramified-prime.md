# R57.417. Exact reflection on the ramified disk: a forced double zero and the first possible digit

Use R413–416 and keep the full rank-two problem. In the choice of basis specified below there is a principal unit $U_d$ of norm one at the ramified place such that
$$
 \mathcal D_d(-W)=U_d^W\mathcal D_d(W),\qquad
 \sigma\mathcal D_d(W)=-\mathcal D_d(-W).
$$
Thus
$$
               \mathcal J_d(W)=U_d^{W/2}\mathcal D_d(W)
                   \ \in\ \pi^3 W^2 O^{\sigma}\langle W^2\rangle .       \tag{1}
$$
Here $\sigma$ is inertia as in R416, $O^\sigma$ means the unramified integers, and $\pi=\sqrt{-q}$. In particular $a_{d,q}$ of R416 is **even and at least two**. The sufficient test at the end of R416 for order one is never met on the two original rows. This changes the quantitative comparison with the actual strict depth $n$ of R415.

For every $k=q^{n-1}u,\ q\nmid u$, one has
$$
          v_q\mathcal D_d(k)\ \ge\ 2(n-1)+3/2 .                         \tag{2}
$$
We compute the residue deciding equality at every depth at once. Equality is a statement about the normalized periods; an integral cohomological comparison is still needed.

## Endpoints and transport

Work on the same formal disks as R416. Put $\omega_a^+=\omega_a$, and let $\omega_a^-$ be the horizontal transport to $P_a$ of $\sigma\omega_a$ at $\sigma P_a$. These are eigenvectors with eigenvalues $\pi,-\pi$, respectively. They are congruent modulo $\pi$ since horizontal transport is the identity on the reduction. Moreover
$$
               v_\pi\langle\omega_a^+,\omega_a^-\rangle=1:
$$
relative to any R416 basis the line of $\omega_a^-$ has $t$-coordinate $-1/c_a$, and its first coordinate is a unit. Hence we may take
$$
 c_a=-1/\langle\omega_a^+,\omega_a^-\rangle,\qquad
 u_a=c_a(\omega_a^+-\omega_a^-).
$$
This is an integral basis with cup product 1, and $u_a-c_a\omega_a^+=-c_a\omega_a^-$ as required. This normalization need only be local: it does not change the Hodge generator at the center or the unique conjugate eigenvector of cup product 1 with it. Thus the marked $G_a$ and $Z_d(k)$ of R416 are unchanged. The change in the $c_0^{-k}$ normalization is a principal unit to power $k$, since two integral complementary vectors differ by an integral multiple of $\omega_0$.

For every ideal representative we have
$$
             \phi_a^*\omega_a^\pm=\omega_0^\pm,\qquad c_a=m_a c_0 .
$$
Indeed the first equality for the negative sign follows from the positive one at the conjugate point by functoriality of horizontal transport, as the two isogenies have identical reduction. The second follows by cup products. This works also for products of representatives before returning to a chosen class representative.

Use $v=-c_at$, so that the moving Hodge line is
$$
               (1-v)\omega_a^++v\omega_a^- .
$$
The residue disk now has coordinate $v\in O$; its two marked points are $0,1$. Write $f_a(v)=\Phi_a(-v/c_a)$ for the local primitive, with notation only in this proof. Inertia interchanges the two endpoint vectors under horizontal identification, and the original rational modular differential is invariant, so
$$
                    (\sigma f_a)(v)=f_a(1-v)-f_a(1).                  \tag{3}
$$
On the left $\sigma$ acts on coefficients, with the disk identified by the ordered conjugate basis. To see the coordinate change directly, the conjugate chart starts at $\sigma P_a$ with endpoint vectors $\omega_a^-,\omega_a^+$. A line of coordinate $v$ in that chart has coordinate $1-v$ in the original one. Both primitives are based at the first point of their own chart. These arguments can be made on fine marked charts even if a reduction has extra automorphisms.

## A transform of local primitives

For such functions define
$$
         \mathcal L_W(f)=\sum_{r\ge1}(-1)^r [v^r]f
                                      \binom{W-1}{r-1}.
$$
The coefficients $[v^r]f$ have valuation at least $r-2v_q(r!)$ in the $\pi$-scale by R416. We have
$$
 \mathcal L_W(f(1-v))=-\mathcal L_{-W}(f),\qquad
 \mathcal L_W(f(S_z(v)))=z^W\mathcal L_W(f),\quad
           S_z(v)=\frac{zv}{1-v+zv},\quad z\in1+\pi O .             \tag{4}
$$
For the first formula check $v^r,\ r\ge1$, by
$\sum_{i=1}^r\binom ri\binom{W-1}{i-1}=\binom{W+r-1}{r-1}$.
Both sides kill constants. For the second, at positive integers $W=k$ the transform is $[X^k]f(-X/(1-X))$, and composing by $S_z$ replaces $X$ by $zX$. Both substitutions preserve convergence: with $b=1-2/(q-1)$ the input coefficients in degree $r\ge1$ have valuation at least $br$; translating and reflecting retain this bound, and in $S_z(v)^r$ every extra degree costs at least one. The binomial polynomials lose at most $2v_q((r-1)!)$, leaving uniform convergence also for the transformed tails. This proves (4) on the entire disk by continuity and the identity theorem.

By R416 (3), $\mathcal D_d(W)=\sum_a\rho(\mathfrak a)^{-W}\mathcal L_W(f_a)$. Inertia inverts the norm-one character values, so (3) and (4) give $\sigma\mathcal D_d(W)=-\mathcal D_d(-W)$.

## Fricke on every class at once

Put $N=N_d$ and write $w_N$ for the Fricke involution on $X_0(N)$. Let $\varepsilon_d$ be its eigenvalue on the modular differential, so $\varepsilon_d=-1$ since the weight-two sign is $+1$ (R392). There is an ideal $\mathfrak b$ prime to $qN$ with
$$
           w_N P_0=\sigma P_b,\qquad
           w_N P_a=\sigma P_{b\bar a}.                               \tag{5}
$$
In fact the Fricke quotient by the $\mathfrak N$-kernel carries the dual $\bar{\mathfrak N}$-marking, and conjugating by $\sigma$ restores the initial CM type and the $\mathfrak N$-marking. All such oriented CM points are the ideal orbit, giving the first assertion. The isogeny by an ideal prime to $N$ commutes with this Fricke quotient, and $\sigma$ conjugates that ideal. This proves the second, and also proves the compatibility of the maps of elliptic curves: choose the initial quotient
$\lambda_0:A_0\to\sigma A_b$, then induce $\lambda_a:A_a\to\sigma A_{b\bar a}$ by quotienting the commutative square with $\phi_a$ and the conjugate of the $\bar{\mathfrak a}$-isogeny from $A_b$. We can use these actual product ideals throughout the target sum by R416 (5) and independence of the marked toric terms of representatives (BDP Lemma 4.5). At the series level the same independence follows by evaluation at positive integers.

Define $A\in O^\times$ by $\lambda_0^*(\sigma\omega_b)=A\omega_0$. Then
$$
                  \lambda_a^*(\sigma\omega_{b\bar a})=A\omega_a .
$$
This follows by pulling back to the initial square and using inverse transport of the differentials; the scalar is **independent of the class**. At the other endpoint the scalar is $\sigma A$. In horizontal frames the pullbacks of the target negative and positive endpoint vectors are thus $A\omega_a^+$ and $(\sigma A)\omega_a^-$, respectively. Here we use that the degree-$N$ isogeny extends over the source residue disk with the marked kernel, so its pullback is horizontal. On a fine chart we choose the target markings by lifting the chosen special-fiber labels on the quotient; the conjugate lift has the same reduction and the same labels by uniqueness for prime-to-$q$ torsion. Equivalently, take the quotient family on the fine source chart and transport the target labels by the isomorphism at the first endpoint. Its reduction at the second endpoint agrees using the conjugate isomorphism, since $\sigma$ fixes all residue data. Thus the change of charts is valid even when the underlying $X_0(N)$ chart has stack stabilizers.

The target coordinate $v'$ satisfies
$$
 \frac{v'}{1-v'}=\frac{\sigma A}A\frac{1-v}{v},
            \qquad v'=S_z(1-v),\quad z=\sigma A/A\in1+\pi O.
$$
Indeed the pullback of $(1-v')\omega_{b\bar a}^++v'\omega_{b\bar a}^-$ spans the source Hodge line. Since $w_N^*\omega_{f_d}=\varepsilon_d\omega_{f_d}$,
$$
          f_{b\bar a}(S_z(1-v))=\varepsilon_d f_a(v)+\text{constant}.
$$
Apply (4), obtaining
$\mathcal L_{-W}(f_{b\bar a})=-\varepsilon_d z^W\mathcal L_W(f_a)$.
As $\rho(\mathfrak b\bar{\mathfrak a})=\rho(\mathfrak b)\rho(\mathfrak a)^{-1}$, summing proves the reflection with $U_d=z\rho(\mathfrak b)$. Its conjugate is its inverse. Consequently $\mathcal J_d$ is even and anti-invariant under $\sigma$. R416 (6),(7) now give (1): the coefficients are in $\pi^2 O$ and anti-invariance raises this to $\pi^3 O^\sigma$. This proves (2).

## Quadratic digit

With $h_{a,r}$ taken in the new frame of (2) in R416 and $L_a=\log\rho(\mathfrak a)$, set
$$
 T_d=\frac12\sum_{[a]}
       \left(\frac{h_{a,1}}{c_a}L_a^2
            -2\frac{h_{a,2}}{c_a^2}L_a
            +\frac{h_{a,3}}{c_a^3}\right).
$$
Then
$$
              \mathcal D_d(W)/W^2\equiv T_d
                    \pmod{\pi^4 O\langle W\rangle}.                    \tag{6}
$$
Indeed R416 (4) is at least four for $r\ge4$ for all the large $q$ here. The remaining three terms in (3) of R416 are the respective factors $h_{a,r}c_a^{-r}$ times $1,W-1,(W-1)(W-2)/2$, each multiplied by $e^{-L_a W}$. Terms of degree at least three have valuation at least four by $v_\pi L_a\ge1$ and the factorial estimate. Keeping only degree two modulo $\pi^4$ gives $T_d$; lower degrees vanish exactly by (1). Since $U_d^{W/2}\equiv1\bmod\pi$, the same congruence holds for $\mathcal J_d(W)/W^2$. Thus equality in (2) at even one positive integer $k$ is equivalent to $v_\pi T_d=3$ and implies equality at all positive integers. None of this asserts equality for infinitely many $q$.
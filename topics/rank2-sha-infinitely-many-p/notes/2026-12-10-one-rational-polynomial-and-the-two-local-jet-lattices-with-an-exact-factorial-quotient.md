# One rational polynomial and the two local jet lattices with an exact factorial quotient

**Proved.** The two usual-primary tests can be retained in one rational lattice of coefficient vectors, with input a *single fixed polynomial*, padded by zeros. We compute both the cost of imposing ordinary unit moments and the additional exact index at both types. No evaluation of nonzero reference quotients of growing weight enters the definition of the integral inert lattice.

Use $K=\mathbf Q(\delta)$, $\delta^2=-3$, on $E_1:y^2=x^3+1$ in the Néron coordinate $z$, $w=x^{-1/2}=z+\cdots$, $U=(\sigma/w)^{90}$. In the fixed rational model
$$
         C=s_{225}=U P(w^6),\qquad P(0)=0,\qquad \deg P\le15.
$$
Clear the fixed denominators of $P$ once, writing $P_*=cP$ with $c$ a fixed positive integer. Let $N=6d$, $W_N=\bigoplus_{j=1}^d\mathbf Z X^j$; the coordinate vector $f$ means $U f(w^6)$ through degree $N$ in $w$. For such a jet let $h_n$ mean its $n$th derivative at zero in $z$. For $6\mid n$, the triangular diagonal is $n!$.

Omit a fixed finite set $S$ including $2,3,5$, primes of $c$, and the exceptional primes in the original comparisons. At primes in $S$ both conditions below mean $W_N\otimes\mathbf Z_p$. Else put
$$
    r=p-\chi_K(p),\qquad D_p(n)=\lfloor n/r\rfloor,\qquad
    e_p(n)=D_p(n)+v_p(D_p(n)!).
$$

## Split: the cost of requiring unit moments

At a split prime define $\mathcal M_{p,N}$ by asking that the following values, including the zeroth value, are moments through $N$ of an integral measure on $\mathbf Z_p^\times$ over the completed maximal unramified integers $R$:
$$
   m_0=0,\qquad m_n=\Omega_p^n E_{C,n}h_n(Uf(w^6))
                    \qquad(0<n\le N,\ 6\mid n).                      \tag{1}
$$
Here the same physical scalar $E_{C,n}=1-\kappa b^n$ is used for **every** vector, with $\kappa=\eta_C/a$ a unit, $b=\pi/a$ of valuation one. We are not asserting an eigenproperty for the other vectors. We use this diagonal linear transformation, with the constants of the actual section, only. By the [ordinary connected trace identity](2026-12-10-ordinary-euler-separation-algebraic-independence-and-full-support-of-the-physical-inert-ratio.md), $P_*$ satisfies (1) using the actual unit restriction at every degree.

This condition is a sublattice of the original integral jets. Indeed average a representing measure $\nu$ by the sixth roots of unity. The sum
$$
                         \sum_{j\ge0}\kappa^j[b^j]_*\nu
$$
is a bounded integral measure on $\mathbf Z_p$: $\nu$ has mass zero and the terms are eventually zero on each locally constant test function. The positive moments are exactly $\Omega_p^nh_n$ in (1) with $E_{C,n}$ removed. Its Amice series in the ordinary formal parameter therefore agrees through the specified degree with the reduced section. The ordinary isomorphism is an integral coordinate change with invertible linear coefficient, and $U$ is an integral unit there, by the same ordinary sigma calculation. Thus all the $w$-coefficients of $f$ are integral.

Conversely every integral mass-zero unit measure averaged as above supplies an integral jet by that construction. In the moment coordinates $m_{6j}$ the determinant index of the mass-zero moment lattice has valuation $\sum_{1\le j\le d}e_p(6j)$. In fact this is the dual of integer-valued polynomials on the sixth powers of the units, modulo constants; the ordered products in the [rational lattice proof (3)](2026-12-10-one-rational-ordinary-lattice-with-an-exact-global-logarithmic-denominator.md) give these leading indices. To see actual representability, the evaluations at the first $d+1$ nodes pair with the normalized products by a triangular matrix with units on the diagonal. Thus finite linear combinations of these evaluations suffice, and killing the constant gives mass zero. The determinant of (1) on the original coefficient lattice has valuation $\sum_{j=1}^d v_p((6j)!)$. Descent to $\mathbf Z_p$ uses the same unit-rescaling invariance and unramified descent as in that proof. Consequently
$$
 v_p[W_{N,p}:\mathcal M_{p,N}]
             =\sum_{j=1}^d\big(e_p(6j)-v_p((6j)!)\big),\qquad
             W_{N,p}=W_N\otimes\mathbf Z_p.                          \tag{2}
$$
The projections onto preceding degrees are onto: extend using the same measure, then descend surjectivity by faithful flatness.

The second condition $\mathcal B_{p,N}$ on this lattice is that
$$
        \lambda_{p,N}(f)=
          \int\frac{\log_p(t^{p-1})}{\log_p(1+p)}\,d\nu(t)
                              \equiv0\pmod{p^{e_p(N)}}.               \tag{3}
$$
It is intrinsic: the [optimal multiplicative polynomial (2)](2026-12-10-the-exact-second-difference-lattice-and-its-factorial-index-for-the-original-ordinary-jets.md) computes it at that precision. Its residue descends to $\mathbf Z_p$ because changing the formal isomorphism scales the measure argument by a unit and its mass is zero. The condition gives one cyclic quotient of order $p^{e_p(N)}$: before descent the measure $\delta_{1+p}-\delta_1$ gives a unit for the integral, and the map descends by the same invariance. On $P_*$ the value is $c A_p$ at every precision.

## Inert: the cyclic companion matrix

At an inert prime take $\mathcal M_{p,N}=W_{N,p}$. Extend to $\mathcal O=\mathbf Z_p[\delta]$ and first include constant coefficients. The norm-one operators $\rho(v)$ preserve the integral $w$-jet filtration and have diagonal $v^n$ in degree $n$. Put
$$
      g=(1+p\delta)/(1-p\delta),\qquad T=\rho(g)-1,\qquad
      e=\frac1r\sum_{\epsilon\in\mu_r}\rho(\epsilon).
$$
Use the [cyclic tame-invariant module and actual ratio](2026-12-10-global-theta-sections-for-every-torsion-translated-weight-of-the-physical-ratio.md), with generator $eV$ of constant value one. In (4)–(5) use $V^{\circ}=U$ instead: it is a rational formal frame vector of constant value one. Indeed $eV^{\circ}=h(T)eV$ with $h(0)=1$, so this is still a generator. This argument can first be made over the integral coefficient extension of the marked reference and then descended by faithful flatness, since the new vector and all operators are defined over $\mathcal O$. The invariant full formal module surjects onto the invariant truncated jets, by lifting and applying $e$.

Put $D=D_p(N)$. The invariant jets have rank $D+1$, since in characteristic zero their holomorphic indices are precisely $0,r,\ldots,Dr$. On them the operator $T$ has characteristic polynomial
$$
                 Q(T)=T\prod_{j=1}^{D}(T-(g^{rj}-1)).
$$
Cayley–Hamilton and cyclicity give an **integral** isomorphism
$$
               \mathcal O[T]/Q(T)\xrightarrow{\sim}
                 e(\text{jets through }N),\qquad b\longmapsto b(T)eV^{\circ}.
                                                                    \tag{4}
$$
Indeed $Q$ is distinguished, so passing from integral power series to polynomials in this quotient is allowed. The map is onto between free modules of the same rank. Constant value zero corresponds exactly to $b(0)=0$. If $e(Uf)=b(T)eV^{\circ}$, put
$$
             \lambda_{p,N}(f)=\delta^{-1} b'(0)
                                    \pmod{p^{e_p(N)}}.              \tag{5}
$$
This is well-defined since $v_p(Q'(0))=D+v_p(D!)$, by $v_p(g-1)=1$ and $p\nmid r$. Conjugation acts on the variable by $T\mapsto(1+T)^{-1}-1$ and preserves $eV^{\circ}$; the factor $\delta^{-1}$ makes (5) rational over $\mathbf Z_p$. The map on mass-zero vectors is onto, since $T$ gives derivative one over $\mathcal O$ when $D>0$, and a rational value can be lifted then averaged with its conjugate. For $D=0$ the target is zero.

Let $\mathcal B_{p,N}$ be its kernel. On $P_*$ the value is exactly $c\delta^{-1}F'_p(0)$ reduced to this precision: the coordinate is $cF_p(T)/h(T)$, and $F_p(0)=0$. The coordinate is tested modulo $T^2$ in the companion quotient, not by deleting the eigenvalue at zero from its characteristic polynomial.

## The same fixed vector

Let $\mathcal M_N,\mathcal B_N$ denote the rational intersections of these two collections of lattices. For large split primes $p>N+1$ the moment condition costs zero, by (2). Thus they are full sublattices of $W_N$, assembled by ordinary CRT. Put
$$
 J(n)=\prod_{p\ {\rm split},\,p\notin S}p^{e_p(n)-v_p(n!)},
 \qquad B(N)=\prod_{p\notin S}p^{e_p(N)} .
$$
Then
$$
 \begin{aligned}
 [W_N:\mathcal M_N]&=\prod_{j=1}^d J(6j),\\
 \mathcal M_N/\mathcal B_N&\simeq\mathbf Z/B(N)\mathbf Z,\\
 \operatorname{ord}_{\mathcal M_N/\mathcal B_N}(P_*\bmod X^{d+1})
       &=\prod_{p\notin S} p^{\max(0,e_p(N)-v_p(a_p^*))},
 \qquad
 a_p^*=
 \begin{cases}
     A_p & p\text{ split},\\
     \delta^{-1}F_p'(0)&p\text{ inert}.
 \end{cases}                                                       \tag{6}
 \end{aligned}
$$
Indeed the CRT coordinate is simply (3) or (5) at each prime, with its own reduction map. Both commute with passage to smaller jets.

In fact both lattice projections onto the preceding degree are onto. For the kernels one must check a lift without losing the new digits. At an inert prime where $D$ increases, the preceding polynomial $Q_{\rm old}(T)$ from (4) is zero through the preceding jet, and its derivative generates $p^{e_p(N-6)}\mathcal O$. This pays every new digit. At a split prime the ideal of logarithmic integrals of measures annihilating all preceding moments including degree zero is exactly $p^{e_p(N-6)}R$. Containment is (3). For the reverse, choose the same integral evaluation basis as for (2); interpolate the logarithm on the nodes, using its value as a function of $t^6$ on the sixth powers. Subtract from each point mass the unique integral combination of the nodal masses with the same preceding moments. If all these differences integrate the logarithm to at least one extra digit, the interpolating polynomial approximates it to that precision everywhere. This contradicts the upper bound in the [optimal second difference calculation](2026-12-10-the-exact-second-difference-lattice-and-its-factorial-index-for-the-original-ordinary-jets.md). Thus arbitrary new digits can also be supplied at split primes. Surjectivity descends as before, and when $D$ is unchanged no correction is needed. Taking successive indices now gives
$$
 [X^d]\mathcal M_N=J(N)\mathbf Z,\qquad
 [X^d]\mathcal B_N=J(N)\frac{B(N)}{B(N-6)}\mathbf Z.                \tag{7}
$$

For clarity the sizes admit a factorial comparison with error below linear order. With $\chi=\chi_K$,
$$
 \begin{aligned}
 \log J(N)&= N\sum_{p\ {\rm split},\,p\notin S}
                     \frac{\log p}{(p-1)^2}+O_S(\sqrt N\log(2N)),\\
 \log B(N)&=\log(N!)+
     N\left(\sum_{p\notin S}\frac{\chi(p)\log p}{(p-\chi(p))(p-1)}
                  -\sum_{p\in S}\frac{\log p}{p-1}\right)
                    +O_S(\sqrt N\log(2N)).
 \end{aligned}                                                      \tag{8}
$$
For $p\le\sqrt N+2$ compare floors with real numbers in Legendre's sums, losing $O(\log(2N))$ after weighting at each prime. For larger primes both sums have only their first floor. A nonzero difference requires an integer $j\le\sqrt N+1$ such that $p$ is within one of $N/j$, giving the stated error by counting integers. The real sums over the same tail are bounded by $O(N\sum_{m>\sqrt N}\log(m)/m^2)$. This proves (8).

The ordinary comparison (1) in the rational lattice proof and the inert comparison of R1561 identify the nonzero $a_p^*$ with finiteness of the entire usual primary group. Thus the order of the **same fixed polynomial** in (6) must have infinitely many prime divisors in the union over $N$ to prove the desired assertion by this criterion. The ambient quotient in (6) and its size in (8) are not the order of that polynomial.

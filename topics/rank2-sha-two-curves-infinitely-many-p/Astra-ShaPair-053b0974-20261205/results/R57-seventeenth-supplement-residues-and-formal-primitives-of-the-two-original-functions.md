# R57. Seventeenth supplement: residues and formal primitives of the two original functions

**Status: proved intermediate result.** The required mixed values at the origin remain unresolved. The integral residue comparisons and the ordinary formal statements below concern the actual original functions.

Let $E=E_{137}$ with $\omega=dx/(2y)$. Use the common old marking of [R160](R160-one-fixed-miller-function-for-both-original-wild-derivatives.md) and the actual tame angles of the [twelfth supplement to R57](R57-twelfth-supplement-both-original-tame-moments-on-the-same-robert-function.md). The argument works at either type of sufficiently large good study prime. It distinguishes the two full translated rational functions, even after quotienting by specified rational dilations. Their values at the origin are separate arithmetic data.

## The old residues

Put $K=\mathbf Q(i)$, $K'=K(\sqrt{137\cdot219})$, $d_1=137,\ d_2=219$, $F=f_1d_2$, with $f_j$ the original generator of $((1+i)^3d_j)$. Write $B=(\mathbf Z[i]/F)^\times,\ Q_F=\Omega_{137}/F$. Use the original characters $\epsilon_j$ and $\tau=\epsilon_2/\epsilon_1$. If
$$
 {\cal P}_t=\{[a]Q_F:\epsilon_1(a)=1,\ \tau(a)=t\},\qquad t=\pm1 ,
$$
the unique $g=g_+$ of R160 has $g(O)=1$ and ${\rm div}(g)=\sum_{P\in{\cal P}_+}([-P]-[P])$. The function $\sigma g$ has the opposite packet ${\cal P}_-$ with the same divisor convention, for $\sigma$ the nontrivial element of ${\rm Gal}(K'/K)$. The curve and $\omega$ are defined over $\mathbf Q$. Set $H=(dg/g)/\omega$, exactly the function in R57 supplement 12, (2). On $E[F]$ define
$$
 v(T)={\rm ord}_Tg,\quad v'(T)={\rm ord}_T(\sigma g),\qquad
 w_1=v+v',\quad w_2=v-v'.
$$
These are functions on the entire indicated kernel, with zero off their actual divisors. The two functions $H_1=H+\sigma H,\ H_2=H-\sigma H$ have residue rows $w_1,w_2$ after multiplication by $\omega$. The first is $D_1\log g_{1,F}$; on $E_{219}$, $D_2\log g_{2,F}=r^{-1}H_2\circ\phi$, where $r=\sqrt{137/219}$, $\phi^*\omega=r^{-1}\omega_2$. There is no scaling in $H$.

For a positive rational integer $n$ prime to $2N(F)$, both $\epsilon_j(n)$ equal $\eta(n)=\chi_{-4}(n)$. Indeed the odd factors are quadratic symbols of $n^2$, and the primary Gaussian unit of $n$ is its sign modulo four. Thus $\tau(n)=1$; multiplication by $n$ either preserves ${\cal P}_t$ or takes it to $-{\cal P}_t$, according to $\eta(n)$. In particular $w_j([n]T)=\eta(n)w_j(T)$. The characters $\epsilon_1,\tau$ have joint image $\mu_4\times\{\pm1\}$ by R160's old CRT description. The supports of $v,v'$ are disjoint and each has size $|B|/4$, with entries of absolute value one. Consequently
$$
    \sum_{T\in E[F]} w_i(T)w_j(T)
     =M\,\delta_{ij},\qquad M=|B|/2=16\cdot72^2\cdot136^2.       \tag{1}
$$

## Weights on rational division points

Fix $m=p^a,\ a\ge1$, and a set $S$ of rational primes $q\nmid2pN(F)$ such that $p\nmid q+\eta(q)$. All the inert primes $q\equiv-1\bmod m$ are allowed. Choose for every $q\in S$ a $\mathbf Z_{(p)}$-valued function $d_q$ on $E[q]\setminus\{O\}$, invariant under $\mathbf F_q^\times$, with sum zero. Taking $d_q=0$ is allowed. For a point $U$ of exact order $q^h$ put
$$
 b_q(O)=1,\qquad
 b_q(U)=\left(\frac{\eta(q)}q\right)^{h-1}
 \left(\frac{\eta(q)}{q+\eta(q)}+d_q([q^{h-1}]U)\right)
 \quad(h\ge1).
$$
Every point in $E[F]+\sum_{q\in S}E[q^\infty]$ has a unique decomposition $T=T_0+\sum T_q$ with $T_0\in E[F]$ and finitely many nonzero $T_q$. Set $W_i(T)=w_i(T_0)\prod b_q(T_q)$ there and zero elsewhere. All other old groups, including higher dyadic levels, receive zero. We claim
$$
              \sum_{[q]U=T} W_i(U)=q\, W_i(T)\qquad(q\in S).     \tag{2}
$$
Outside the stated subgroup, none of the preimages lies in it. Inside it, the old component of each preimage contributes $\eta(q)w_i(T_0)$. Multiplication by the rational unit $q^{-1}$ on every other primary component preserves the weight by its scalar invariance. If $T_q=O$, the remaining sum is $1+(q^2-1)\eta(q)/(q+\eta(q))=q\eta(q)$. If $T_q$ has exact order $q^h>1$, all $q^2$ preimages have order $q^{h+1}$ and the same bottom point $[q^{h-1}]T_q$. Their weights sum to $q\eta(q)b_q(T_q)$. This proves (2), also for infinite $S$, since each fibre sum is finite.

Work over the integers $A$ of the maximal unramified extension of a good local completion containing the old coefficients. On the smooth elliptic model let $\mathcal L$ be the union of $H^0(\mathcal E,\mathcal O(D))$ over effective divisors $D$ supported on finitely many prime-to-$p$ torsion sections, with arbitrary multiplicities. Distinct such points give disjoint sections by good reduction. In particular the residue of $f\omega$ at each section belongs to $A$. The normalizations at $O$ give $g,\sigma g$ vertical order zero, so $H,H_i\in\mathcal L$. Define
$$
          L_i(f)=\sum_T W_i(T){\rm Res}_T(f\omega).
$$
Only poles contribute. The pullback $[q]^*\omega=q\omega$ and (2) give $L_i(f\circ[q])=L_i(f)$, also for poles of higher order. Thus $L_i$ descends to the $A$-module obtained by quotienting $\mathcal L$ by the span of $f\circ[q]-f$ for all $q\in S$, and to its reduction modulo $p^a$. Composite dilations supported on $S$ follow by telescoping. The ordinary total-residue relation kills a constant weight. The values $L_i(H_j)=M\delta_{ij}$ from (1) show directly which rows survive here.

## The original two angular translates

Let $s,\ell\in S$ be distinct primes on the original inert ray with $m\mid (s+1,\ell+1)$. Write $j_q(P)$ for the surjective original projective angle on $E[q]\setminus\{O\}$ in R57's physical marking, and choose any integral lifts $J_q(P)$ of its values. In (2) choose
$$
 d_q(P)={\bf1}_{j_q(P)=1}-{\bf1}_{j_q(P)=0}\quad(q=s,\ell),
 \qquad d_q=0\quad(q\ne s,\ell).
$$
Each angle fibre has $n_q=(q^2-1)/m$ points. These weights have sum zero, are unchanged by rational units including $-1$, and satisfy
$\sum J_q\equiv0,\ \sum J_qd_q\equiv n_q\bmod m$. The first congruence uses odd $m$, and the second retains the sign of the actual angle in the choice of the fibre $1$.

Take the full functions
$$
  V_j(Z)=\sum_{P\in E[s]^\times,\ Q\in E[\ell]^\times}
     J_s(P)J_\ell(Q)\,H_j(Z+P+Q).
$$
Here the superscript $\times$ means all points except $O$. The lift of $\sigma$ fixes the two grids, as in R57 supplement 12. Each pole lies at a unique $T_0-P-Q$, with residue of $V_j\omega$ equal to $w_j(T_0)J_s(P)J_\ell(Q)$; zero entries contribute zero. The support disjointness follows from the coprime old, $s$, and $\ell$ orders. The definition of $W_i$ gives the exact product of the old pairing and the two sums $\sum J_q(P)b_q(-P)$. Their constant parts contribute zero modulo $m$. Hence
$$
                   L_i(V_j)=M\delta_{ij} n_s n_\ell\pmod {p^a}.    \tag{3}
$$
If $v_p(s+1)=v_p(\ell+1)=a$, both factors $n_q$ are units. For $p\nmid M$, the two original translated functions then span a split free rank-two module modulo $p^a$ in the indicated quotient, with left inverse supplied by (3). Each has additive order $p^a$. The unprojected translate with $H$ has half of each diagonal reading. For deeper auxiliary valuations (3) retains its actual two multiplicities.

In the original problem the required numbers are $V_j(O)$. They are $2Fs\ell\, e_1\epsilon_m\mathscr H_{137}$ and $2rFs\ell\,e_2\epsilon_m\mathscr H_{219}$ modulo $m$, respectively, with the fixed old Euler factors of R57 supplement 12, (3). Evaluation at $O$ on the functions regular there also annihilates rational dilation differences between such functions. Identity (3) computes two residue functionals; it supplies no equality of either with evaluation at $O$, and gives no horizontal lower bound on those two specified numbers.


## The two fixed original sources in the ordinary formal disk

Fix a sufficiently large split ordinary study prime $p$ and the good original models of [R160](R160-one-fixed-miller-function-for-both-original-wild-derivatives.md). On the curve $E_j$ with parameter $d_j$ use $U_j=(dg_{j,F}/g_{j,F})/\omega_j$, for the unsmoothed whole old packet with $g_{j,F}(O)=1$. On the common curve $E_{137}$ these give $H_1=H+\sigma H$ and $H_2=H-\sigma H$ of the residue pairing, with $U_1=H_1$ and $U_2=r^{-1}H_2\circ\phi$. Formula (4) and the final origin calculation in [R57 supplement 12](R57-twelfth-supplement-both-original-tame-moments-on-the-same-robert-function.md) give $2U_j(O)=4F L_{(F)}(\psi_j,1)/\Omega_j=0$ exactly for both $j$.

Choose a rational prime $t\equiv1\bmod(F)$ that generates $(\mathbf Z/p^2)^\times$. Such primes exist by the Chinese remainder theorem and Dirichlet's theorem, using the rational modulus $(F)\cap\mathbf Z$ and removing the fixed bad primes. The element $t$ generates $(\mathbf Z/p^n)^\times$ for every $n\ge1$; it is prime to the original old level. For $p\ge5$, $t\not\equiv\pm1\bmod p$, so it also satisfies the integrality condition $p\nmid t+\chi_{-4}(t)$ in the residue pairing. The choice may depend on $p$.

Let $A$ be the integers of the completed maximal unramified extension at the chosen prime. In the ordinary formal disk of $E_{137}$ there exist $Y_i$ with integral coefficients such that
$$
                   H_i=Y_i\circ[t]-Y_i,\qquad Y_i(O)=0
                   \quad (i=1,2).                                  \tag{1}
$$
In contrast, the two old rational functions admit the integral global readings $L_j(H_i)=M\delta_{ij}$ of the residue pairing, where $M=16\cdot72^2\cdot136^2$. These functionals annihilate every rational $[t]^*-1$ difference in the specified integral torsion-pole space. In particular (1) gives a local solution for the actual original functions even when the obstruction to a rational solution in this space is a unit.

To prove (1), take the integral ordinary formal isomorphism $\theta_j:\widehat{\mathbf G}_m\longrightarrow\widehat E_j$ over $A$, as in the ordinary calculation of [R57 supplement 13](R57-thirteenth-supplement-high-critical-values-for-the-original-tame-moments.md). The series $U_j\circ\theta_j$ is integral because the old poles reduce away from the origin. It is the Amice transform of a bounded $A$-valued measure $\mu_j$ on $\mathbf Z_p$, with kernel $(1+X)^x$. Let $\beta_j=\psi_j(\mathfrak p)$ generate the connected prime at this embedding and $\alpha_j=p/\beta_j$. Multiplication by $\beta_j$ preserves the positive old packet since $\epsilon_j(\beta_j)=1$. The complete old norm identity of R160 and its whole-packet logarithmic version of R57 supplement 13 give, for every $k\ge1$,
$$
 \sum_{W\in E_j[\beta_j^k]} U_j(Z+W)=\beta_j^k U_j([\beta_j^k]Z).
$$
Indeed the product of the $g_{j,F}(Z+W)$ and $g_{j,F}([\beta_j^k]Z)$ have the same divisor: the old marked set is permuted by $\beta_j^k$, and preimages are precisely its full translates by the kernel. Their ratio is constant; logarithmic differentiation gives the displayed factor. The groups $\theta_j(\mu_{p^k})$ in multiplicative coordinates are precisely $E_j[\beta_j^k]$. Finite additive character orthogonality in characteristic zero now gives
$$
 \mu_j(p^k\mathbf Z_p)=p^{-k}\sum_{W\in E_j[\beta_j^k]}U_j(W)
       =\alpha_j^{-k}U_j(O)=0 .
$$
The case $k=0$ is the total mass $U_j(O)$. Thus the mass on every annulus $p^k\mathbf Z_p^\times$ vanishes as well. No division by $p^k$ is made after reduction, and there are no auxiliary angular reindexings in this calculation.

For completeness fix $a\ge1$ and put $A_a=A/p^aA$. The reductions of the measure are compatible elements $z_n\in A_a[\mathbf Z/p^n]$. Multiplication by $t$ permutes the elements of every fixed nonzero valuation transitively and fixes zero. Each orbit sum of the coefficients of $z_n$ is zero by the mass formulas, including the zero orbit. For a cyclically permuted basis of any length, the differences of successive basis vectors span exactly the zero-sum module over an arbitrary ring. Consequently $(t_*-1)y_n=z_n$ is solvable at every level.

To pass to the inverse limit in $n$, the kernel of $t_*-1$ at each level is freely spanned over $A_a$ by the sums of basis vectors over the individual orbits. From level $n'\ge n+a$, each nonzero orbit that maps to a nonzero orbit at level $n$ pushes forward to $p^{n'-n}$ times its orbit sum, hence to zero. Each remaining orbit pushes to a multiple of $[0]$, and $[0]$ itself always lifts by $[0]$. Thus the images of the kernels stabilize to $A_a[0]$. The nonempty sets of solutions are translates of those kernels, so their images at every fixed level stabilize as well. The stable solution sets have surjective transition maps, and choosing compatible elements gives a solution measure. Its ambiguity is exactly $A_a\delta_0$, by the same stabilized kernel computation. Requiring total mass zero removes that ambiguity. The uniquely normalized solutions commute with reduction in $a$, and taking their inverse limit gives the bounded integral solution measure over $A$. Its Amice transform has constant term zero; pushforward by $x\mapsto tx$ substitutes $(1+X)^t-1$. This proves the claimed integral difference equation for $U_j$ on its own disk. Transport through the fixed $\phi$, which commutes with $[t]$, and multiply the second identity by the unit $r$ to obtain (1).

This argument concerns the fixed sources before either auxiliary translation. For those very sources the complete formal solution and the nonzero global residue obstruction occur simultaneously. Reading the signed values of the doubly translated sources at $O$ requires additional information.


## Algebraic independence of the two formal solutions for the fixed sources

Use the two normalized formal solutions $Y_1,Y_2$ on $E=E_{137}$ constructed above. Let $k$ be an algebraically closed coefficient field in characteristic zero containing the local constants, or the algebraic closure of the residue field in characteristic $p$. In the second case reduce both integral solutions and both sources modulo $p$. In either case set $h_i=H_i$ over $k$. The base field is $K_0=k(E)$, embedded by expansion in a local parameter of $E$ at $O$. The claim is
$$
                   {\rm trdeg}_{K_0}K_0(Y_1,Y_2)=2 .
$$
It concerns the geometric function field of the marked elliptic curve. The multiplicative formal coordinate used to construct the solutions supplies no rational coordinate identification of that curve.

Write $S=[t]^*$, where $t$ is the chosen rational prime, coprime to $pN(F)$. Then $SY_i=Y_i+h_i$ and $K_0^S=k$, the latter by taking degrees of rational functions under the degree-$t^2$ map. Suppose there is a polynomial relation. Use the graded lexicographic order on monomials in two indeterminates, choose a nonzero relation $P\in K_0[X_1,X_2]$ with least possible leading monomial, and scale its leading coefficient to one. For a polynomial $Q$, let
$$
                 \mathcal S Q(X)=(S Q)(X_1+h_1,X_2+h_2),
$$
with $S$ on coefficients in the right member. Both $P$ and $\mathcal SP$ vanish at the pair of solutions. Translation adds only terms of smaller total degree to each monomial. Thus $\mathcal SP-P$, if nonzero, is a relation with strictly smaller leading monomial. It follows that $\mathcal SP=P$.

Choose a fixed polynomial $Q=\mathcal SQ$ of least positive total degree among all such polynomials; $P$ ensures this collection is nonempty. Every positive-order Hasse partial derivative of $Q$ is fixed too, as is seen by comparing coefficients of $Z^\nu$ after the translation $X\mapsto X+Z$. Its degree is smaller, so each such derivative is either zero or a constant in $K_0^S=k$. A monomial involving both indeterminates is impossible: differentiate by its entire exponent in one indeterminate, leaving the other untouched. For a fixed differentiation index, distinct original exponent vectors leave distinct monomials and cannot cancel that term. In characteristic zero this also rules out all pure degrees above one by ordinary differentiation. In characteristic $p$, a positive pure degree $n$ other than a power of $p$ has a nonzero base-$p$ digit in some position $b$ with $p^b<n$; the intermediate Hasse derivative has coefficient $\binom n{p^b}\ne0\bmod p$. Taking the full Hasse derivative of each remaining term shows that its coefficient belongs to $k$. Thus $Q=a+\sum_i c_iX_i$ in characteristic zero, and $Q=a+\sum_{i,b}c_{i,b}X_i^{p^b}$ in characteristic $p$, with $a\in K_0$ and some coefficient $c\ne0$.

Invariance gives $a-Sa=h$, where $h$ is the same nontrivial additive polynomial evaluated at $h_1,h_2$. Its poles are confined to $E[F]$ and it has a pole. For the latter assertion take the greatest occurring exponent $D$ (one in characteristic zero), with corresponding coefficient pair $(c_1,c_2)$. On the support of $v={\rm div}(g_+)$ the simple-pole coefficients of $h_1,h_2$ agree. On the disjoint support of $v'={\rm div}(\sigma g_+)$ they are opposite. Every such coefficient is nonzero, since the local differential is a unit and the divisor coefficients are $\pm1$. The leading terms at the two supports therefore test $c_1+c_2$ and $c_1-c_2$, respectively; $D$ is odd. These tests cannot both vanish. Good reduction preserves all those old sections, and $p$ is odd with $p\nmid M$ as in the preceding statements.

Finally put $\mathcal T=E[F]+E[t^\infty]$ inside $E(k)$. A pole of $a$ outside $\mathcal T$ has all its $t^2$ distinct preimages outside $\mathcal T$; every one would have to be a pole of $a$, since $a-Sa$ is regular there. Applying this to the full finite set of outside poles gives an impossible cardinality if the set is nonempty. Among the remaining poles of $a$ choose one of maximal $t$-primary order $t^k$. It has a preimage of $t$-primary order $t^{k+1}$, also when $k=0$, by choosing a nonzero $t$-torsion component. At that preimage $Sa$ has a pole while both $a$ and $h$ are regular. A constant $a$ likewise cannot give $h$. This contradiction proves algebraic independence in both characteristics. The conclusion concerns the two fixed undifferenced sources and does not determine either of the original mixed values at the origin.

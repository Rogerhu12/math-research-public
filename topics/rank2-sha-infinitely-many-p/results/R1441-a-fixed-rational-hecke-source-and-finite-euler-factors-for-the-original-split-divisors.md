# R1441 — 同一有理Hecke源与原分裂除子的有限Euler关系

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-08-a-fixed-rational-hecke-source-for-the-hamilton-products-and-the-finite-euler-factors-of-their-split-divisors.md)。以下保留全部证明正文。

# A fixed rational Hecke source for the Hamilton products and the finite Euler factors of their split divisors

We use the original finite function from the Hamilton model for $E_{225}$ with reference $E_{400}$. It gives an arithmetic quantity in the fixed field $K=\mathbf Q(\sqrt{-3})$ from every primitive norm shell. This note constructs one rational function on a fixed finite set of projective lines whose Hecke transforms give all these quantities. A second formula gives a finite Euler equation for each split valuation when the norms of the two Eisenstein coordinates are kept separate. Both constructions use the complete original old function.

## The old data

Write $B=K+bK$ with $b^2=-2$ and $b t=\bar t b$. The Hurwitz order $\mathcal H$ has class number one and $24$ units. Use a Hamilton presentation with $b$ normalizing this order, as in the construction of the physical products. Write $\mathcal P_N$ for *all* elements $q=x+by$ of $\mathcal H$ of norm $N$ which are primitive with respect to rational integer divisibility. At a prime $\ell$ dividing $N$, the local right ideal has elementary divisors $(1,\ell^{v_\ell N})$. We take $N$ prime to the fixed old places. There are twenty-four generators per right ideal. All projective statements below are invariant under central rational scaling.

Use the fixed Hilbert–90 normalization and clear one fixed integer in the original imaginary coefficient. Thus $w(s)$ is the integer coefficient of $\sqrt{-3}$ in the original old function $f(s)$, with the same common factor at every $s$. The original weight is $W(q)=w(q_{\rm old}^{-1})$. Old evaluations are on elements integral and invertible at the old places. They factor through a finite group $G$ of reductions modulo a fixed old integer, divided by the image of the center. Indeed $f$ is smooth, and an open normal congruence subgroup in the old compact stabilizes it on the right. In expressions with $b_{\rm old}$ outside the compact we simply use the original representation. The normalization $R(b_{\rm old}) f=\bar f$ and the rationality of the global $b$, whose components away from the old places preserve the test, give
$$
 W(bqb^{-1})=-W(q).
 \tag{1}
$$
The old functions at $s=q_{\rm old}^{-1}$ for $q\in K^\times$ or $bK^\times$ vanish. This follows from the original two full toric lines for $f,\bar f$ and $f(1)=0$. In particular the following products at $0$ and $\infty$ never require an evaluation of $0$ or $\infty$ with a nonzero exponent. Set
$$
 r(q)=\frac{x\bar y}{\bar x y},\qquad U_N=\prod_{q\in\mathcal P_N,\;xy\ne0}r(q)^{W(q)}.
$$
Clearing an additional common fixed integer replaces all the products by that fixed power, and can equally be avoided by working in the multiplicative group tensored with $\mathbf Q$.

## A rational Hecke transform before evaluation

On the finite disjoint union $G\times\mathbf P^1_K$ take the rational function $F(s,t)=t^{w(s)}$. Use the following $K$-rational projective action for $q=x+by$:
$$
 q t=\frac{x t-2\bar y}{y t+\bar x},\qquad
 (R_qF)(s,t)=F(s q_{\rm old}^{-1},q t).
$$
The matrix has determinant $Nx+2Ny=N$. For these conventions $R_qR_{q'}=R_{q'q}$, and a rational scalar supported outside the old places acts trivially on both factors. Write rational functions additively only when taking an element of the group of nonzero rational functions tensored with $\mathbf Q$. The operator
$$
 \mathcal T_N=\frac1{24}\sum_{q\in\mathcal P_N}R_q
$$
is independent of choices of generators because they are all included. More precisely $\mathcal T_1$ is the projector for the $24$ units, and $\mathcal T_N\mathcal T_1=\mathcal T_1\mathcal T_N=\mathcal T_N$. On this unit-invariant subspace the cyclic Hecke relations hold. For $(m,n)=1$ one has $\mathcal T_m\mathcal T_n=\mathcal T_{mn}$. For a good prime $\ell$ one has
$$
 \mathcal T_\ell^2=\mathcal T_{\ell^2}+(\ell+1)\mathcal T_1,\qquad
 \mathcal T_\ell\mathcal T_{\ell^a}
 =\mathcal T_{\ell^{a+1}}+\ell\mathcal T_{\ell^{a-1}}\quad(a\ge2).
 \tag{2}
$$
Indeed factorization of the corresponding right ideal into two steps is independent at relatively prime places, and intermediate choices of its generator give the factor $24$. At $\ell$, identify the ideals up to homothety with the usual lattice tree. For a distance $a+1$ endpoint there is one path through a distance $a$ vertex. For a distance $a-1$ endpoint there are $\ell$ such preceding vertices when $a>1$, and $\ell+1$ when $a=1$. The backtracking scalar $\ell$ has no effect on $G$ or on $t$. This proves (2) with the displayed multiplicities also in the finite old variable.

In ordinary multiplicative notation let
$$
 F_N(t)=\prod_{q\in\mathcal P_N}(qt)^{W(q)}
       =\left.(24\mathcal T_N F)\right|_{s=1}.
$$
The right side denotes the rational function represented by the indicated sum in multiplicative notation. Zero exponents mean a factor $1$. One has $(q\infty)(q0)=-2r(q)$ for $xy\ne0$. Equation (1) gives $\sum W(q)=0$, so
$$
 F_N(\infty)F_N(0)=U_N,\qquad
 F_N(-2/t)=F_N(t),\qquad\bar F_N(t)=F_N(t)^{-1}.
 \tag{3}
$$
For the second equality substitute $q'=bqb^{-1}$, use $b t=-2/t$, and use (1) on the whole shell. For the last equality, conjugation of both coefficients $x,y$ is exactly conjugation of the quaternion by $b$. The functions in (3) thus descend uniquely:
$$
 F_N(t)=R_N(t-2/t),\qquad R_N\in K(u)^\times,\quad
 \bar R_N=R_N^{-1},\qquad U_N=R_N(\infty)^2.
 \tag{4}
$$
With the orbit convention $V_N=\prod_{\{q,bqb^{-1}\}}r(q)^{W(q)}$, omitting fixed elements (whose weights are zero), there is no sign choice: the pair's two contributions to $F_N(\infty)$ multiply to $((x/y)/(\bar x/\bar y))^{W(q)}=r(q)^{W(q)}$, independently of the representative. Thus $V_N=F_N(0)=F_N(\infty)\in K^1$. If a square root is instead specified solely by $V_N^2=U_N$, this fixes its sign. The function is regular and nonzero at each of these points, including when the shell contains a quaternion on an axis.

The auxiliary projective line here is the split form over $K$ of the conic for the definite quaternion algebra. Finite quotients of components of this kind, with their algebraic Hecke correspondences, are described by K. Khuri-Makdisi, *On the Curves Associated to Certain Rings of Automorphic Forms*, Sections 3–4, [Canadian Journal of Mathematics 53 (2001)](https://doi.org/10.4153/CJM-2001-005-5). Equations (2)–(4) use the marked finite variable $s$ and give their own direct generator counts.

## The full octahedral quotient and its divisor

There is a further symmetry of (4) coming from the fact that all $24$ generators are used. For $\epsilon\in\mathcal H^\times$, automorphy on the left gives $W(q\epsilon)=W(q)$. To see this, the left factor $\epsilon_{\rm old}^{-1}$ in the argument of $f$ can be removed by the global rational unit. At every good place it then acts by a unit on the spherical vector, and the weight-two definite archimedean vector is trivial. Therefore
$$
 F_N(\epsilon t)=F_N(t).
$$
The projective Hurwitz units form the tetrahedral group $A_4$. The projective class of $b=i-j$ in Hamilton coordinates normalizes this group by interchanging the $i$- and $j$-axes up to signs and preserving the $k$-axis. Its rotation about a face-diagonal axis is outside $A_4$. Together they give the octahedral $S_4$ acting on this marked projective line. Equivalently this is the full orientation-preserving rotation group of the three perpendicular coordinate axes. Its three ramification orbits have stabilizer orders $2,3,4$ and sizes $12,8,6$, respectively. The order-three orbit contains $0$ and $\infty$, which are the two $K$-torus eigenlines. Normalize the quotient coordinate $J_B$ by assigning the value $\infty$ to the order-three orbit, $0$ to the order-four orbit and $1$ to the order-two orbit. The quotient has genus zero, and each orbit determines a rational divisor point on the quotient over $K$. The three distinct points give the required coordinate. Conjugating the coefficients of the action is the same as conjugating the group by $b$. The three labelled orbits are preserved, so uniqueness of the normalization gives $J_B\in\mathbf Q(t)$. There is a unique $\mathcal R_N\in K(X)^\times$ with
$$
 F_N(t)=\mathcal R_N(J_B(t)),\qquad
 \overline{\mathcal R_N}=\mathcal R_N^{-1},\qquad
 V_N=\mathcal R_N(\infty).
 \tag{5}
$$

The divisor of $F_N$ can be determined without cancellation for $N=p^{2m}$, $m\ge1$, with $p$ good and inert in $K$. A summand indexed by $q$ contributes
$$
 W(q)\big([q^{-1}0]-[q^{-1}\infty]\big).
$$
The two eigenlines of $K$ correspond to the two coordinate axes. A rational quaternion fixing one of them is in $K^\times$, and a rational quaternion exchanging them is in $bK^\times$. Equality of two zero labels at the same level implies $q'q^{-1}\in K^\times$, of norm one and integral away from $p$. Indeed $q^{-1}=\bar q_{\!B}/p^{2m}$, where the bar with subscript $B$ is quaternion conjugation, and $\mathcal H[1/p]\cap K=\mathcal O_K[1/p]$. Since $p$ is inert this norm-one element is in $\mu_6$. Conversely left multiplication by any $\zeta\in\mu_6$ preserves the label. It preserves its weight as well, because the old toric character on the full tuple $\zeta_{\rm old}$ is $1$ by the principal idele relation, the trivial archimedean toric weight, and sphericity off the old places. Pole labels with each other satisfy exactly the same statement. A zero label never coincides with a pole label, since such an equality would require $2N_{K/\mathbf Q}a=1$ for $a\in K^\times$, impossible at the inert prime $2$. Thus every nonzero coefficient of the divisor comes in a group of six equal contributions, with multiplicity $6W(q)$ or $-6W(q)$. The degree of the function is $\sum_{q\in\mathcal P_N}|W(q)|$.

The same labels at different exponents $2m,2m'$ cannot meet: in the same orientation the quaternion ratio would have to lie in $K^\times$, be an $S$-unit for $S=\{p\}$ and have norm $p^{2(m'-m)}$. It is therefore $p^{m'-m}\zeta$; unequal exponents violate primitivity. In opposite orientations the norm equation again fails at $2$. Here integrality away from $p$ for the ratio and its inverse follows from the two explicit quaternion denominators. Each divisor is invariant under $S_4$, so their images on the quotient also have pairwise disjoint support at different $m$.

There is no ramification on any of these nonzero divisors for $m\ge1$. A nontrivial projective stabilizer in $S_4\setminus A_4$ would make a quaternion of norm in $2\mathbf Q^{\times2}$ fix a $K$-rational eigenline $q^{-1}0$ or $q^{-1}\infty$. Its conjugate by $q$ would then belong to $K^\times$, contrary to its norm at $2$. A projective involution in $A_4$ has eigenfield $\mathbf Q(i)$, different from $K$. A projective element of order three has its eigenlines in the tetrahedral orbits of $0,\infty$, since the four subgroups of order three are conjugate in $A_4$. If $q^{-1}0$ or $q^{-1}\infty$ belonged to one, a right Hurwitz unit would turn $q$ into an element of $K^\times$ or $bK^\times$. The second possibility fails at $2$, and the first gives $p^m\zeta$, which is imprimitive. Consequently
$$
 \deg\mathcal R_{p^{2m}}=\frac{1}{24}\sum_{q\in\mathcal P_{p^{2m}}}|W(q)|.
 \tag{6}
$$
In particular functions from different pure levels with nonempty divisor have disjoint nonzero divisors and are multiplicatively independent modulo constants. This is a statement about rational functions before the single value in (5) is taken.

The local accuracy away from their poles is also direct. Put $q=x+by$ of primitive norm $p^{2m}$. Both $x,y$ are $p$-units since otherwise the inert norm congruence would force both divisible by $p$. In the Gauss valuation on $K_p(t)$,
$$
 \frac{qt}{q\infty}
 =1-\frac{p^{2m}}{xy(t+\bar x/y)},\qquad
 p^{-2m}d\log F_{p^{2m}}
 =\sum_{q\in\mathcal P_{p^{2m}}}
 \frac{W(q)\,dt}{(xt-2\bar y)(yt+\bar x)}.
 \tag{7}
$$
Thus $F_{p^{2m}}(t)/V_{p^{2m}}\equiv1\bmod p^{2m}$ in this valuation, unconditionally. Every individual summand on the right of the differential formula has integral Gauss norm and the reductions of its two linear denominator factors are proportional. These formulas retain the scalar $V_{p^{2m}}$, whose physical logarithm is precisely what the differential no longer records.


## The finite Euler source at a split valuation of the original endpoint

Fix a good $\ell=\lambda\bar\lambda$ split in $K$, with the same symbols for the primes and, when indicated, their generators. The previous rational source also has a finite Euler description for the valuation
$$
 v_\lambda r(q)
 =\big(v_\lambda x-v_{\bar\lambda}x\big)
  -\big(v_\lambda y-v_{\bar\lambda}y\big).
$$
This equality applies when $\ell\mid N$ as well. Choose a fixed old rational integer $d$ clearing the coordinate lattice, so $X=dx,Y=dy$ are Eisenstein integers. On integral coordinates the integrality of $q$, its old norm-unit requirement, and $W(q)$ with extension by zero can be represented by one function of $(X,Y)$ modulo a sufficiently divisible fixed old integer $M$. This follows from commensurability of the two full lattices and local constancy on the resulting finite quotient. The norm equation is $NX+2NY=d^2N$. Dividing the coordinates by the nonzero rational scalar $d$ does not affect either orientation difference. In this section we may require $\ell\nmid M$.

First allow imprimitive $q$ and use $X,Y\ne0$. To recover the primitive sum for $N$ coprime to all old places apply the finite rational Möbius sum with $k^2\mid N$ and coefficients $\mu(k)$ to the unrestricted sums at $N/k^2$. Divisibility by $k$ means membership in $k\mathcal H$ and the weight is unchanged by such a central factor. Axial summands have original weight zero, so treating positive coordinate norms throughout is legitimate.

Stratify each coordinate by the ideal $(X,M)$ or $(Y,M)$, divide by a fixed generator of that ideal, and expand the resulting two-variable finite function on the two groups of units of the remaining residue rings. This produces finitely many products of two ray characters, with fixed norm dilations. A character nontrivial on units of $\mathcal O_K$ makes its unary sum vanish, both with and without the orientation weight. For the remaining characters the ideal-label convention is $\chi((a))=\chi_{\rm res}(a)$ for the prime-to-conductor coordinate $a$, with any fixed Euler omissions for the old nonunit conditions retained throughout. We write $\Theta_\chi(q)$ for this positive-norm unary sum; multiplying by a fixed rational normalization to pass from elements to ideals makes no change to the following identity. For $a=\chi((\lambda)),\,b'=\chi((\bar\lambda))$ and $V_\ell h(q)=h(q^\ell)$, the single-coordinate orientation sum is precisely
$$
 E_{\ell,\chi}\Theta_\chi,\qquad
 E_{\ell,\chi}=\sum_{r\ge1}(a^r-b'^r)V_\ell^r
 =\frac{(a-b')V_\ell}{(1-aV_\ell)(1-b'V_\ell)}.
 \tag{8}
$$
Indeed $v_\lambda u=\sum_{r\ge1}1_{\lambda^r\mid u}$ and division by a generator of $\lambda^r$ preserves primeness to the old modulus. Its norm dilation is $\ell^r$ and its actual character factor is $a^r$. The conjugate prime works identically. This reasoning includes every prime-power divisibility depth.

Keep the norms of $X,Y$ in *two separate formal variables* $q_1,q_2$. In each fixed finite term the orientation-weighted bivariate series is
$$
 (E_{\ell,\chi}\Theta_\chi)(q_1)\Theta_\psi(q_2)
 -\Theta_\chi(q_1)(E_{\ell,\psi}\Theta_\psi)(q_2),
 \tag{9}
$$
with the norm dilations and coefficients of that term retained. Let $e$ be a common exponent for all of the finite ray character groups in this expansion. When $a=b'$ the operator is zero. Otherwise its two denominator factors are distinct and divide $1-V_\ell^e$ jointly. Consequently multiplication of the **whole** bivariate series by $(1-V_1^e)(1-V_2^e)$, where $V_i$ acts by $\ell$-dilation in its own coordinate alone, leaves a finite sum of shifted original unary products. The exponents in the two shift operators are at most $e$, and all numerator coefficients range in one fixed finite set as $\ell$ varies. Finally take $q_1=q, q_2=q^2$, the coefficient of $q^{d^2N}$, and the indicated primitive Möbius sum to obtain $v_\lambda U_N$. In particular it vanishes for every $N$ whenever all of the active characters take the same values at the two split primes. Complete splitting in the normal closure of a fixed ray class field suffices. No simultaneous one-variable dilation has been substituted for the independent $V_i$ in (9).

## The endpoint from $\mathbf Q(\sqrt{-2})$

There is a parallel finite source for the second branch studied in the Hamilton construction. Its two representatives in the present $t$ coordinate are $t=\pm\sqrt{-2}$, the fixed points of $b$. A Hurwitz unit conjugates $b$ to $-b$ (for example the Hamilton unit $k$ with $b=i-j$), interchanging these points. Hence the value $Y_N=F_N(\sqrt{-2})=F_N(-\sqrt{-2})$ is in $K$ whenever it is regular and nonzero. Each point has eigenfield $J=\mathbf Q(\sqrt{-2})$ and does not belong to $\mathbf P^1(K)$, so it is never a zero or pole of an individual factor. Set $h_q=x^2+2\bar y^2$. Direct multiplication, in the projective convention used here, gives
$$
 (q\sqrt{-2})(q(-\sqrt{-2}))=
 \frac{2(x^2+2\bar y^2)}{\bar x^2+2y^2}
 =2\,\frac{h_q}{\bar h_q},\qquad
 Y_N^2=\prod_{q\in\mathcal P_N}(h_q/\bar h_q)^{W(q)} .
 \tag{10}
$$
The reciprocal slope coordinate used for a source with $F_N(\infty)=V_N^{-1}$ inverts both endpoint values. Formula (10) uses the same orientation as (3)–(5).

There is a single fixed relative norm lattice for (10). Write $A=K(\sqrt{-2})$, $F=A^+=\mathbf Q(\sqrt6)$, $s_0=\sqrt{-2}$, and let $c$ denote complex conjugation of $A$, sending *both* $s_0$ and $\sqrt{-3}$ to their negatives. For $z=x+s_0\bar y$ one has
$$
 N_{A/K}z=h_q,\qquad
 z z^c=N_Kx+2N_Ky+s_0(\bar x\bar y-xy),\qquad
 Nq=\tfrac12\operatorname {Tr}_{F/\mathbf Q}(zz^c).
 \tag{11}
$$
The two real embeddings of $zz^c$ are positive for $q\ne0$. The map from the four-dimensional rational quaternion space to $A$ is a rational linear isomorphism, so after multiplying by one old rational integer its integral lattice and its old test are again a fixed congruence function $\mathcal W(z)$ on $\mathcal O_A$. We retain that scaling in the norm coefficient. It does not affect oriented prime valuations at a good split prime.

Suppose $\ell$ splits completely in $A$. For each $\mathfrak l$ of $F$ over $\ell$, let $\mathfrak L$ be the prime of $A$ over $\mathfrak l$ and the chosen $\lambda$ of $K$. Its complex conjugate lies over the same $\mathfrak l$ and $\bar\lambda$. Factorization of the relative ideal norm gives
$$
 v_\lambda h_q-v_{\bar\lambda}h_q
 =\sum_{\mathfrak l\mid\ell}
 \big(v_{\mathfrak L}z-v_{c\mathfrak L}z\big).
$$
Use a formal Hilbert theta series indexed by the totally positive relative norms $\alpha=zz^c$. For $r\ge0$, let $C_r$ be the formal sum of $\mathcal W(z)\,[zz^c]$, taking the difference of the conditions $\mathfrak L^r\mid z$ and $(c\mathfrak L)^r\mid z$. Each Fourier coefficient is finite, since all such $z$ with given positive trace belong to a bounded positive definite norm shell. Choose a common exponent $h$ of the ray class group of $A$ at a sufficiently divisible fixed old modulus. Then $\mathfrak L^h=(\pi)$ with $\pi\equiv1$ at that modulus, and $(c\mathfrak L)^h=(\pi^c)$ with the same congruence. For the positive dilation $D_\beta[\alpha]=[\beta\alpha]$, $\beta=\pi\pi^c$, one has
$$
 C_0=C_h=0,\qquad C_{r+h}=D_\beta C_r,\qquad
 (1-D_\beta)\sum_{r\ge1}C_r=\sum_{r=1}^{h-1}C_r.
 \tag{12}
$$
This is verified before applying the absolute trace: division by $\pi$ or $\pi^c$ preserves the old function, and in both cases the scaling of the relative norm is the **same** $\beta$. It is unnecessary for the ideals of $A$ or $F$ themselves to be principal. The finite-depth statement may use the individual order of $\mathfrak L$ in the ray class group in place of $h$. Complete splitting in a fixed normal closure over $\mathbf Q$ of the corresponding ray class field gives $h=1$ for all the primes in question. The two contributions then cancel at every relative norm, and $v_\lambda Y_N=0$ at every $N$, also after primitive extraction. More generally the same cancellation holds if $\mathfrak L/(c\mathfrak L)$ is generated by an element of relative norm exactly one which is congruent to one on the old lattice.

If $\ell$ splits in $K$ and stays inert in $J$, then for $\ell\nmid N$ neither valuation of $h_q$ over $\ell$ is positive. Indeed, in either $K$-coordinate mod $\ell$, the equation $x^2+2\bar y^2=0$ forces both entries to vanish because $-2$ is a nonsquare. In the Hamilton matrix this would give a zero row and force $\ell\mid N$. This places a second restriction on the split denominator of $Y_N$, independent of the complete-splitting test in (12).

The Euler equations control the support and the separate local contributions to the original global denominators. The rational Hecke relations control a function whose value at the order-three branch gives the original global number. Recovering the value of its logarithm at the precision needed by the original primary-group test still requires an estimate on that value or on the remaining denominator.

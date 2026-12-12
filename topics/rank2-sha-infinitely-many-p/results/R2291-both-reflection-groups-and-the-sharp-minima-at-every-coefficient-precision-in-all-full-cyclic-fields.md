# R2291 — Both reflection groups and the sharp minima at every coefficient precision in all full cyclic fields

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-both-reflection-groups-and-the-sharp-minima-at-every-coefficient-precision-in-all-full-cyclic-fields.md)。以下保留全部证明正文。

# Both reflection groups and the sharp minima at every coefficient precision in all full cyclic fields

Let $E:y^2=x^3+225$, $F=\mathbf Q(\sqrt{-71})$ or $\mathbf Q(\sqrt{-239})$, $E^-$ the quadratic twist by $F$, and $p$ sufficiently large split in $F$ and $\mathbf Q(\sqrt{-3})$. Use
$$
 T=\Sha(E/\mathbf Q)[p^\infty],\quad
 T/T_{\rm div}=\bigoplus_{i=1}^h(\mathbf Z/p^{a_i})^2,\quad
 1\le a_1\le\cdots\le a_h,\quad s_i=\sum_{l\le i}a_l,\quad s_0=0,\quad
 \delta=\operatorname{corank}T,\quad d=\delta+2+2h .
$$
Take a full-spectrum acyclic split cyclic ring class field of degree $p^B$ over $F$ in the [square index formula](../notes/2026-12-12-a-square-index-formula-and-sharp-growth-for-the-finite-twist-primary-in-every-full-reflection-field.md). Write $L_m$ for the reflection field at degree $p^m$ over $\mathbf Q$, for $1\le m\le B$. Put
$$
  P_m=\Sha(E/L_m)[p^\infty]/\mathrm{div},\quad
  Z_m=\Sha(E^-/L_m)[p^\infty],\quad
  u_i(m)=\min(m,s_i),\qquad v_i(m)=a_i+\min(m,s_{i-1}).
$$
The positive usual group has divisible corank $\delta$, the negative one zero.

**Theorem.** For every $k\ge1$ the exact minima over the full cyclic fields are
$$
 \begin{aligned}
  \min\ell P_m[p^k] &= 2\sum_{i=1}^h\min(k,v_i(m)),\\
  \min\ell Z_m[p^k] &= \delta\min(k,m)+2\sum_{i=1}^h\min(k,u_i(m)).
 \end{aligned}                                                       \tag{1}
$$
One [tridiagonal bicyclic field](../notes/2026-12-12-simultaneous-optimal-cyclic-point-norms-and-a-permutation-of-all-divisible-directions.md) attains all these bounds on every cyclic row and at every depth. On each such tower one has
$$
       P_m\simeq\bigoplus_{i=1}^h(\mathbf Z/p^{v_i(m)})^2,\qquad
       Z_m\simeq(\mathbf Z/p^m)^\delta\oplus
                    \bigoplus_{i=1}^h(\mathbf Z/p^{u_i(m)})^2.      \tag{2}
$$
On $P_m$ the maps in one compatible set of pair coordinates, for $m<j$, $b=j-m$, $c_i=v_i(j)-v_i(m)$, are
$$
   \operatorname{res}_{m,j}=\bigoplus_i\operatorname{diag}(p^b,p^{c_i}),
   \qquad
   \operatorname{cor}_{j,m}=\bigoplus_i\operatorname{diag}(1,p^{b-c_i}),
                                                                    \tag{3}
$$
read in the respective target groups. The negative maps are those of the [finite twist computation](../notes/2026-12-12-all-elementary-divisors-and-capitulation-maps-of-the-finite-twist-in-the-minimal-cyclic-towers.md). In particular $v_i(m)=\min(s_i,m+a_i)$ and $u_i(m)=\min(s_i,m)$ agree after $m\ge s_h$. For **any** full cyclic field and $k\le m$ the entire original $T[p^k]$ has order at most $|Z_m[p^k]|$.

## One complementary matrix for both signs

Use the notation $z=(\sigma-\sigma^{-1})/2$, $t=z^2$, $\mathcal O=\mathbf Z_p[[t]]$, $\nu_m$ the symmetric norm of length $p^m$, and the signed graph of the finite twist computation. We first work on a tridiagonal row with a fixed formal lift.

The linear mixed column has a unit on the free positive block. Split off a free mixed pivot with entry $z$ times a unit as in the finite twist computation. This pair contributes no torsion in either sign. The remaining positive constant alternating block has rank $2h$ and radical rank $\delta+1$. The residual quadratic form on the remaining $d-1$ coordinates has rank $d-2$, and its restriction to the reduction of this integral radical has rank $\delta$. These are the full and free-suffix nonzero initial Pfaffian conditions of the tridiagonal prescription, by expansion along the pivot.

Choose a hyperplane containing neither of the two residual radical lines of these quadratic blocks, by avoiding two proper subspaces in the dual. Choose the omitted vector free, with value one under a lift of the functional, and use a basis of its integral kernel. The complementary constant block retains all pairs and has radical rank $\delta$. In a constant basis adapted to these pairs the remaining matrix has the form
$$
               \begin{pmatrix}H&x\\-x^{\rm t}&0\end{pmatrix},
       \qquad H=A+tC(t),\quad x=t b(t),\quad s=\operatorname{size}H=d-2 .
                                                                    \tag{4}
$$
Here $A$ has the original pairs and a zero block of rank $\delta$. Both $C(0)$ and its restriction to that zero block are invertible. The positive torsion cokernel of (4) is taken over $\mathcal O/(t\nu_m)$ and the negative over $\mathcal O/(\nu_m)$. For the positive sign the finite-kernel boundary gives the reduced usual group: reduction of compact Selmer gives the torsion at that precision in the divisible part of discrete Selmer, whose quotient is the reduced usual group. Restriction and trace on the torsion cokernels are multiplication by the subgroup sum and projection by the same compatible presentations as for the negative group. Empty blocks have the zero-module interpretation below.

## Two isotropic lattices

Recall the free $\mathbf Z_p$-lattice $S=\mathcal O^s/H\mathcal O^s$ of rank $s$, with $\tau$ the action of $t$, $\tau S\subset pS$, and perfect alternating form
$$
       \langle u,v\rangle=\operatorname{res}_{t^{-1}}(u^{\rm t}H^{-1}v)
$$
from (4) of the finite twist computation. The residue means the coefficient of $t^{-1}$ in the $p$-adically completed Laurent ring. The operator $\tau$ is self-adjoint. In the constant basis $\tau S=A\mathbf Z_p^s$: the columns of $C(t)$ form a basis by reduction modulo $p$ and $\tau C(t)=-A$ on columns. Let $W$ be the saturation of $\tau S$. It is a unimodular symplectic summand. In fact the form on constants modulo $p$ is $C(0)^{-1}$, whose block on the paired coordinates is invertible by the complementary minor identity and invertibility on the zero block of $A$. Thus
$$
                 S=W\perp\ker\tau,\qquad
            W/\tau W\simeq\bigoplus_i(\mathbf Z/p^{a_i})^2 .
$$
Here $W^\perp=\ker\tau$ by self-adjointness and $\tau$ is rationally invertible on $W$.

Set $V=\mathcal O\cdot[x]\subset W$ and let $X$ be its saturation. It is isotropic for $\langle\ ,\ \rangle$ by self-adjointness. We claim that $X$ has rank $h$ and $X/V$ has lengths $s_1,\ldots,s_h$. To justify this even for small $B$ we use the fixed formal lift modulo **every** $\nu_j$ as an algebraic calculation.

On a tridiagonal row the formal Pfaffian ideal of the full graph in $z$ is exactly
$$
                  (p^{s_i}z^{d-1-2i}:0\le i\le h),                 \tag{5}
$$
by equation (4) of the simultaneous tridiagonal construction. The vectors of coefficients of least cost at each specified degree have a unit minor. This proves the equality by factoring out the monomials and using that minor, independently of higher coefficients. Nontrivial characters at every level have nullity one. The negative determinant calculation of the square index formula is a calculation on the matrix alone. Its torsion cokernel length is twice the even length of $I/I\mathfrak f$, by bordering and dualizing the Pfaffian line. The only requirements are the signed block structure, the zero last scalar at the origin and fullness off the origin. Thus (5) gives length $\delta j+2\sum_i\min(j,s_i)$ algebraically at every $j$, by the same truncation in degrees below $d<p$.

On the other hand the symplectic quotient calculation (5) of the finite twist computation applies to (4) for every $j$, giving the orthogonal quotient by the image of $V$ in $S/p^j S$. Its half-length is the sum of the lengths of $X/V$ truncated at $j$, plus $j(s/2-\operatorname{rank}X)$. Taking successive differences for all $j$ proves the claim. No arithmetic field above $B$ has been assumed.

Write $D=\tau|_X$. Its determinant valuation is $s_h$ because the action on $W/X$ is dual to that on the Lagrangian $X$, and their determinant valuations add up to $2s_h$. The lattice
$$
                    V_0=D^{-1}V
$$
lies in $X$. Indeed $[x]=\tau[b]$ and the projection of $[b]$ to $W$ is integral and belongs to $X$ since $\tau^{-1}X_{\mathbf Q_p}=X_{\mathbf Q_p}$ inside $W_{\mathbf Q_p}$. This projected vector generates $V_0$ over $\mathcal O$. Therefore $V_0/V=V_0/\tau V_0$ is cyclic of length $s_h$. It follows that the $h$ lengths of $X/V_0$, padded with zeros, are precisely $s_0,\ldots,s_{h-1}$. Indeed quotienting $X/V$ by one cyclic subgroup removes at most one generator in each successive $p$-layer, since the kernel on the layer is an image of the intersection of that cyclic subgroup with the corresponding power of $p$ times the original group. The sorted lengths at positions $i$ are thus at least $s_{i-1}$. Their sum is $\sum_i s_i-s_h$, forcing equality.

## Simultaneous bases for the two filtrations

View $\tau$ as a skew map $W^\vee\to W$ by the perfect form. Its alternating elementary lengths are $a_i$. Relative to a basis of $X$ followed by complementary vectors dual, for the original symplectic pairing, to a possibly different basis of $X$, its skew matrix is
$$
                 \begin{pmatrix}E_0&D\\-D^{\rm t}&0\end{pmatrix}     \tag{6}
$$
up to a fixed sign convention. The columns of this $D$ give $\tau$ on the second basis of $X$ expressed in the first. Every size-$k$ minor of $D$ is divisible by $p^{s_k}$ since it is up to sign a size-$2k$ principal Pfaffian of (6), by the zero block. In a Smith basis this divisibility holds for every such Pfaffian and is preserved by integral congruence by the exterior minor expansion.

Take the domain basis of $D$ adapted to $V_0$, with lengths $s_0,\ldots,s_{h-1}$. The columns of $D$ multiplied respectively by $p^{s_{i-1}}$ generate $V$, of lengths $s_1,\ldots,s_h$. The least valuation of a size-$k$ minor of this multiplied matrix is
$$
                    \sum_{i=1}^k s_i
                         =s_k+\sum_{i=1}^k s_{i-1}.
$$
Since $s_0,\ldots,s_{h-1}$ are strictly increasing, the bound on the minors of $D$ can be attained here only by using its first $k$ columns. Thus the least valuation for those columns is exactly $s_k$. Row operations and additions of earlier columns to later ones now diagonalize $D$ with entries $p^{a_i}$ in order. Put its first column on the first row with entry $p^{a_1}$ and clear the rest of that row by the allowed column operations using the one-minor bound. In the remainder every $k$-minor is divisible by $p^{s_{k+1}-a_1}$ by adjoining the pivot, with equality in the first $k$ columns. Induct. These domain operations preserve the description of $V_0$ since its lengths increase. Codomain operations change the basis of $X$ and the domain basis determines the complementary duals. In the new basis $e_i$ of $X$, $V$ is generated by $p^{s_i}e_i$.

For $i<j$ the entry $(E_0)_{ij}$ is divisible by $p^{a_i}$. Take the Pfaffian on the first $i-1$ matched pairs together with positions $i,j$ in the first block. It equals $\pm p^{s_{i-1}} (E_0)_{ij}$ and has valuation at least $s_i$. Hence one may clear $E_0$ entirely by changing the complementary basis by elements of $X$. The change of the skew matrix adds a difference of a matrix times the diagonal and its transpose, and each off-diagonal entry can be eliminated independently using the smaller diagonal divisor. We have obtained a basis $e_i,f_i$ of $W$ with skew map $\tau:W^\vee\to W$ given by the alternating pairs $p^{a_i}$ and $V$ generated by $p^{s_i}e_i$. This basis need not be symplectic for the original form. It puts the skew map in normal form with the dual change on its source.

## The positive torsion quotient

Let $q=p^m$. Over $\mathcal O/(t\nu_m)$ the cokernel of $H$ is $S/(t\nu_m)S$. Its torsion is $W/(q\tau W)$, since on $S$ the norm $\nu_m=qU_m$ with $U_m$ an automorphism commuting with $\tau$. The complementary free part is $\ker\tau$. The class of $x$ is in $W$, and $U_m V=V$ by the characteristic polynomial argument in the finite twist computation. The positive torsion of (4) is the orthogonal quotient by the image of $V$ in $W/(q\tau W)$ for the pairing
$$
           (\alpha,\beta)\longmapsto
                 q^{-1}\langle\alpha,\tau^{-1}\beta\rangle
                         \pmod{\mathbf Z_p}.                        \tag{7}
$$

To verify this when $H$ has a rational kernel at zero, project a torsion target $(u,c)$ in (4) to its first component modulo $H$. Rationally $x$ vanishes at zero and $H$ is invertible off zero in the finite algebra. Thus $u$ must map into $W/(q\tau W)$, and then $c$ is uniquely specified rationally as $-x^{\rm t}y$ for a solution of $Hy=u$ in the rational finite algebra. The choice has no effect because $x(0)=0$. The last column contributes the quotient by the image of $V$, using alternation. For integrality of $c$ test against all multiples of $x$ with the perfect product functional given by the Laurent residue after division by $t\nu_m$. It is perfect by reduction modulo $p$, just as for $\nu_m$. Explicitly write $u=(t\nu_m)u_0+Hy_0$ over $\mathcal O[1/p]$ using $[u]\in W$ in the constant lattice. Choose $[u_0]=q^{-1}\tau^{-1}U_m^{-1}[u]$ in $W[1/p]$. For every $v$ a multiple of $x$ the residue of $v^{\rm t}H^{-1}u/(t\nu_m)$ in the completed Laurent ring is integral. Splitting with this expression for $u$ shows the obstruction is the pairing of $[v]$ with $[u_0]$ modulo $\mathbf Z_p$. Move the self-adjoint $U_m^{-1}$ to $V$ without changing that submodule. This proves (7) and the asserted quotient.

In the simultaneous bases the group before taking the orthogonal quotient has pairs of length $m+a_i$, paired with denominator $p^{m+a_i}$ up to sign since (7) uses the inverse of the skew map. The subgroup in the first coordinate is generated by $p^{s_i}e_i$. Its orthogonal quotient has first coordinate modulo $p^{v_i(m)}$ and second coordinate generated by $p^{m+a_i-v_i(m)}f_i$. This proves the positive assertion of (2). Corestriction is reduction. Restriction is multiplication by $p^{j-m}$ modulo $p^j\tau W$: in the proof for the negative maps the squared parameter $([p^m]z)^2$ acts on $W$ into $p^{2m}\tau W$, so its $a$th power acts into $p^{2ma+a-1}\tau W$ for $a\ge1$. With the norm coefficient estimate the nonconstant terms of the subgroup sum therefore act into $p^j\tau W$. Reading the two generators gives (3).

## All precisions by specialization

We finish by proving the universal lower bounds, including for fields to which the pivot calculation cannot be applied directly. Work with the formal signed graph in its constant Smith basis. Keep the constant block fixed and vary the mixed linear and positive quadratic coefficients by independent indeterminates, respecting alternation. Here these are the coefficients of $z$ in the mixed column and of $t$ in the positive block. Keep all higher data fixed. Work over the completed discrete valuation ring obtained by localizing the polynomial ring over $\mathbf Z_p$ in these indeterminates at $(p)$ and completing. Its residue field is the corresponding rational function field.

The conditions used above hold at the generic point. They are nonvanishing of residual minors: mixed pivot on the free block, full and free-suffix initial ranks, and independence of the least-cost vectors in the expansion giving (5). For the last condition group the terms by the number $i$ of constant pairs, divide by $p^{s_i}z^{d-1-2i}$, take the constants and reduce modulo $p$. All these conditions hold on the explicit tridiagonal specialization, by the two complementary triangular minors and the unit minor in the simultaneous tridiagonal proof. They therefore hold generically regardless of higher coefficients. The arguments above apply over this complete discrete valuation ring with the same uniformizer, including the negative determinant argument by scalar extension and the residue pairings. The negative determinant can be computed by pairing off the two characters in each inverse pair after passing to a splitting field of the fraction field. Thus the torsion cokernels at the generic point have exactly the lists (2).

At a fixed finite level the two sign matrices on integral group ring bases have entries polynomial in the indeterminates. Their ranks over the fraction field are unchanged at the original specialization: away from the origin both have nullity one per inverse pair, and the trivial component is fixed. For every size through this common rank the least valuation of a minor cannot decrease at integral specialization. Indeed valuation at the generic point is the least valuation of its polynomial coefficients. Thus every partial sum of the elementary lengths in increasing order, including unit entries of length zero, is at least the corresponding generic partial sum. For lengths $b_1\le\cdots\le b_r$,
$$
                \sum_{i=1}^r\min(k,b_i)
                  =\min_{0\le l\le r}
                       \left(\sum_{i=1}^l b_i+(r-l)k\right).
$$
This proves both lower bounds at every precision. Arithmetic equality in all of them follows from the actual tridiagonal construction, completing (1). The last comparison with $T[p^k]$ follows from $s_i\ge a_i$ and $k\le m$.

The positive calculation distinguishes the two group types even at some precisions below the field exponent, in contrast with the specially prescribed cyclic lines. It does not prove that the original divisible rank vanishes for infinitely many distinct primes.

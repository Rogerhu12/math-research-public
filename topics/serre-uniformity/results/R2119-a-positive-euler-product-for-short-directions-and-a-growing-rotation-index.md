# A positive Euler product for the short directions and a growing index in the actual rotation

Use the three families, local conductor scale $C=\sqrt{N'}$, parameter $u=2\pi/(Cp)$, $m=\operatorname{rad}(N'p)$, and actual CM orientation conventions of [the primitive mean without a factor-count hypothesis](R2119-primitive-central-values-without-a-prime-factor-count-on-the-actual-rotation-order.md). Here $p>37$ is inert in $M=\mathbf Q(\sqrt{-3})$. We study an orbit represented by the congruences (4) of that theorem, where the kernel of the varying character on $\mathcal P=(\mathcal O_M/p)^\times/\mathbf F_p^\times$ has order $a$. The fixed Hecke character incorporates all genuine cancellations. On rational ideals $(h)$ prime to $m$ its algebraic values are $h\chi_{-3}(h)$. The progression has a common positive or negative root sign and local conductor exponent one at $p$. The earlier result treats $a\le18(\log p)^{1/4}$. A noncentral **fixed** short vector can have trivial image in this quotient when $a$ grows faster than $\log p$. We include these directions in a positive main term.

**Theorem.** For every fixed $A>0$ the analytic conclusion holds uniformly for $a\le18(\log p)^A$. More precisely there is an absolute effective $c>0$ such that for all sufficiently large $p$ it holds whenever
$$
       a\le18(\log p)^{A_p},\qquad
 A_p=c\,{\log\log\log p\over\log\log\log\log p}.                    \tag{1}
$$
At the finitely many small arguments one may simply use the fixed-$A$ formulation. For each $\eta>0$ the positivity conclusion holds if $p>c_\eta (1+C)^{1+\eta}$, with an effective constant (depending also on $A$ in the fixed-$A$ version). Thus a positive-sign constituent has rank zero, and a negative-sign constituent has multiplicity one per character on the chosen CM type. These assertions concern the stated coefficient orbit.

In the **actual** geometric cofactor test, choose at most $k$ full primary parts including those at $2,3$ when present, as in §5 of the cited result. Formula (12) there, namely $p\ll_{k,\eta}(1+C)^{1+\eta}$ on a passing sign, holds when the product of all unselected primary parts is at most $(\log p)^{A_p}$. It holds in particular for every fixed power of $\log p$ (with constant also depending on that power). Thus if both faithful orientations pass and $U'=U/p^{\mathbf1_{p\mid U}}$ has at most one prime factor, this condition forces an absolute bound for $p$ for each fixed $k$ irrespective of that factor. We do not assume the many unselected primary factors appear in a bounded-length geometric projector.

## 1. An exact sum over primitive ideal directions

Write $x=\log p$, $y=\log x$, and use a number $A\ge1$ with $a\le18 x^A$. First assume (1), replacing $A$ by $\max(1,A_p)$; the fixed case follows as $A_p\to\infty$. For all sufficiently large $p$ we have $A\le y$ and
$$
                       A\log(2+A)\le c_1\log y,                     \tag{2}
$$
where the absolute $c_1$ can be made as small as required by choosing $c$. All applications of this smallness below involve only absolute constants.

The ambient group of primitive directions of ideals prime to $m$ is the free abelian group on one generator for each split rational prime $\ell\nmid m$. For each such prime choose one of the CM primes $\mathfrak l,\bar{\mathfrak l}$. To an exponent vector $e$ of finite support associate the integral primitive ideal $\mathfrak c_e$ with factor $\mathfrak l^{e_\ell}$ for $e_\ell>0$ or $\bar{\mathfrak l}^{-e_\ell}$ for $e_\ell<0$. Let
$$
        \lambda_e=\sqrt{N\mathfrak c_e}
                   =\prod_\ell \ell^{|e_\ell|/2}.
$$
Every nonzero integral ideal prime to $m$ is uniquely $(h)\mathfrak c_e$ with $h$ a positive integer prime to $m$. Indeed remove all inert primes and paired split factors as rational ideals. The unique ramified prime over three has been deleted. The possible Eisenstein units are already accounted for by working with ideals. The quotient character $\Theta$ of the primitive mean ignores rational ideals and units; it induces a homomorphism from this group of directions to $\mathcal P/\ker\Theta$. Denote the order of the image of $e$ by $d_e$.

For each genuine label $j$ let $\vartheta_{\ell,j}$ be the value of its **unitary** Hecke character on $\mathfrak l$. Its value on $\bar{\mathfrak l}$ is $\vartheta_{\ell,j}^{-1}$, since their product is the unitary value $\chi_{-3}(\ell)=1$. Thus the phase on $\mathfrak c_e$ is $\vartheta_j(e)=\prod_\ell\vartheta_{\ell,j}^{e_\ell}$. Put $b(e)=\mathbb E_j\vartheta_j(e)$, the uniform mean over the actual labels of this orbit. The Ramanujan calculation gives $|b(e)|\le1/\varphi(d_e)$, including the zero weights; the order is taken in the variable quotient, regardless of the fixed anchor phase.

Normalize the central mean by its actual rational-ideal main term $M_+(u)=2L_m(1)$ and the derivative mean by $M_-(u)=2L_m(1)(-\gamma_{\!E}-\log u)+4L_m'(1)$ with $L_m$ as in the preceding result. For $p$ large and $C\le p^{1/(1+\eta)}$ they are positive, respectively $\gg1/(1+y)$ and $\gg x/(1+y)$. We claim that the two normalized means differ by $o(e^{-O(A)})$ from
$$
    \sum_{\lambda_e\le p^{1/10}}\frac{b(e)}{\lambda_e} k_\pm(\lambda_e),
 \quad
   k_+(R)=1,\qquad k_-(R)=1-\frac{4L_m(1)\log R}{M_-(u)} .         \tag{3}
$$
The error is smaller than $e^{-K A}$ for *every fixed* $K$, for sufficiently large $p$ depending effectively on $K,\eta$. We only need one fixed $K$. The kernel $k_-$ is absolutely bounded for $R\le p^{1/10}$ and is $1+O(\log R/x)$ there.

To verify (3), every primitive element of length $\le p^{1/10}$ is a shortest vector on its residue line for sufficiently large $p$. A competing vector of no greater length on the same projective line has determinant of absolute value $O(p^{1/5})<p$ in an integral basis and hence is rational-proportional; for ambient primitive vectors this is equality up to sign. Conversely each eligible shortest vector of this length gives exactly such a primitive ideal up to units. The non-shortest rows cost $O(a2^{\omega(t_0)}\sqrt{C/p})$ for either Mellin kernel from the preceding theorem's lattice estimate, before normalization. Here $a=p^{o(1)}$ and $2^{\omega(t_0)}=p^{o(1)}$, with effective bounds; thus this is $O_\eta(p^{-\delta_\eta})$. The omitted shortest lengths above $p^{1/10}$ similarly cost $O(a2^{\omega(t_0)}p^{-1/10}M_1L_0)$ with $M_1\ll1+y, L_0\ll x$. These remain power savings after normalization.

For each retained direction apply the rational-line smoothing estimate before taking absolute values, now with $u\lambda_e^2$ in place of $u$, and divide by $\lambda_e$. In the positive case the resulting main term is $2L_m(1)/\lambda_e$; in the negative case it is $(M_-(u)-4L_m(1)\log\lambda_e)/\lambda_e$. In both cases the error is $O(2^{\omega(m)}\sqrt u)\ll p^{-1/2}$ per direction; the variation proof of the preceding theorem is uniform for every positive smoothing parameter. There are $O(p^{1/5})$ retained directions, so all of these errors are still power-saving. This proves (3) and removes the varying products $M_1/L_m(1)$ from the short-direction estimates. This uniform normalization matters when the prime-to-$p$ conductor grows with $p$.

## 2. A counting bound for short vectors in a group of small order

For $R\ge1$, a primitive generator of $\mathfrak c_e$ with $\lambda_e\le2R$ has complex absolute value at most $2R$ in the lattice. Let a collection of such directions have image in a subgroup of $\mathcal P/\langle{\rm units}\rangle$ of order at most $H_0$. The reduction here is taken up to the Eisenstein units so that ideals define classes canonically. If the subgroup is presented inside $\mathcal P$ the same upper bound applies on quotienting by units. If $\rho$ of these directions are linearly independent in the free abelian group above, the products with exponents independently in $\{0,\ldots,L\}$ are distinct in the residue group whenever
$$
                     2(2R)^{2\rho L}<p/C_1                         \tag{4}
$$
for an absolute constant $C_1$. Indeed equality of residue directions allows multiplication by a sixth-root unit and comparison of the cross determinant of the two products, whose absolute value is $O((2R)^{2\rho L})$. It must vanish in $\mathbf Z$ and the products are proportional over $\mathbf Q$ up to that unit. Taking the difference of valuations at each split conjugate pair of prime ideals then contradicts their independence unless all the exponents agree. No primitivity of the products is needed for this rank comparison. Consequently $(L+1)^\rho\le H_0$ in (4).

Let $B_0=2A+4$. For $1\le R\le x^{B_0}$ and $d\le R^2$ all short directions with $\Theta(e)^d=1$ have image in a subgroup of size at most $ad$. Its log is at most $(A+2B_0)y+O(1)$. Choose an integer $\rho_*=\lceil 4(A+2B_0+3)\rceil$. If $\rho_*$ independent such directions exist, set $L=\lfloor x/(8\rho_*\log(2R))\rfloor$. Above an effective absolute $p$ threshold, $\log(L+1)\ge y/2$, since $\rho_*=O(1+A)$, $\log(2R)\le O(B_0 y)$ and $A\le y$. Equation (4) holds, contradicting $(L+1)^{\rho_*}\le ad$. Hence their actual rank is less than $\rho_*$. In any group of rank at most $\rho_*$ generated by a finite set of these exponent vectors, one can choose at most $\rho_*$ valuation coordinates inducing an injection into $\mathbf Z^{\rho_*}$: choose independent rows on a rational basis of the subgroup's span. Every entry of a vector of length at most $2R$ is $O(\log(2R))$. The number of these short directions is consequently at most $(C_2\log(2R))^{\rho_*}$ with absolute $C_2$.

Put $R_0=\exp(K(1+A)\log(2+A))$ for a sufficiently large *absolute* $K$. In light of (2) we can and do take $c_1$ small enough that $R_0^3\le y^{1/2}$ for all sufficiently large $p$ in (1). For $R_0\le R\le x^{B_0}$, the total absolute contribution in a dyadic interval of (3) is
$$
 \ll \frac{\log\log(3R)}R+
       \frac{(C_2\log(2R))^{\rho_*}\log(2R)}R .                    \tag{5}
$$
For the first term sum once over all $O(R^2)$ vectors of **exact** orders $d>R^2$, using $1/\varphi(d)\ll\log\log(3R)/R^2$ there. For the others sum the preceding rank bound against $1/\varphi(d)$ for $d\le R^2$. The elementary estimate $\sum_{d\le X}1/\varphi(d)\ll\log(2X)$ follows from $d/\varphi(d)=\sum_{h\mid d}\mu^2(h)/\varphi(h)$ and the convergent product $\sum_{h\ge1}\mu^2(h)/(h\varphi(h))$. By increasing the absolute $K$, the numerator in the second term of (5) is at most $R^{1/2}$ throughout this range, since $\rho_*=O(1+A)$ and $\log R_0=K(1+A)\log(2+A)$. Summing (5) gives $O(R_0^{-1/2})$ up to an absolute change of the constant.

For $x^{B_0}<R\le p^{1/10}$ the fourfold-product estimate in the preceding theorem gives
$$
       \ll (1+y)\big(R^{-1}+a^{1/4} R^{-7/16}\big).                 \tag{6}
$$
Indeed its bound for orders $d\le R^2$ is now $O(R^{1/16}(ad)^{1/4})$; the ambient-primitive and random-orientation argument changes only by the factor $a^{1/4}$. The same single-count bound works for $d>R^2$. The sum of (6) tends to zero faster than $e^{-K'A}$ for every fixed $K'$, by $a\le18x^A$ and $B_0=2A+4$. All dyadic estimates allow splitting an interval at the fixed endpoints. We have obtained an effective uniform tail bound beyond $R_0$ even in the presence of short directions of trivial quotient order. 

## 3. A finite group of directions and its positive Euler product

For this particular $p$ let $\Gamma$ be generated by all eligible directions $e$ with $\lambda_e\le R_0$ and $d_e\le R_0^3$. Its finite generating set uses only a finite set $S$ of split primes outside $m$. No bound for $|S|$ is needed. Its reduction in the residue torus modulo units has order at most $a\operatorname{lcm}(1,\ldots,\lfloor R_0^3\rfloor)$, since the images of the generators after $\Theta$ are annihilated by this lcm. By Chebyshev the logarithm is at most $Ay+O(1)+O(R_0^3)\le(A+2)y$ for sufficiently large $p$. Apply (4) with $R=R_0$ to independent members of the short generating set itself. As above this gives $r=\operatorname{rank}\Gamma<\rho_*$. The upper bound $\rho_*$ was fixed before choosing $K$ and is independent of $|S|$.

Compare (3) with $\mathcal P_\Gamma=\sum_{e\in\Gamma}b(e)/\lambda_e$. For $\lambda_e\le R_0$ outside $\Gamma$ we have $d_e>R_0^3$. The disk contains $O(R_0^2)$ primitive directions, with reciprocal lengths summing to $O(R_0)$ by the disk estimate. Their total contribution is $O(\log\log(3R_0)/R_0^2)$ by the exact-order bound. Replacing $k_-$ by one on all short directions costs $O(R_0\log R_0/x)$. In $\Gamma$ there are at most $(C_2\log(2R))^r$ directions up to length $2R$ for every $R\ge R_0$, because a fixed set of $r$ valuation coordinates injects on the entire group and each coordinate is bounded by the norm. Hence the tail of $\mathcal P_\Gamma$ beyond $R_0$ is $O(R_0^{-1/2})$ by the same dyadic calculation. Combining with §§1–2 yields an effective error $O(R_0^{-1/2})+o(e^{-K'A})$ for every fixed $K'$, with the first constant absolute. The comparison has used no sizes depending on $S$ to select $R_0$.

There is an absolute $c_2\in(0,1)$ with $\mathcal P_\Gamma\ge c_2^r$. For $\ell\in S$ put $\rho_\ell=\ell^{-1/2}$ and use the Poisson kernel on the unit circle,
$$
 P_\ell(w)=\sum_{h\in\mathbf Z}\rho_\ell^{|h|}w^h
     ={1-\rho_\ell^2\over|1-\rho_\ell w|^2}\ge c_2,\qquad
              c_2=(1-1/\sqrt2)/(1+1/\sqrt2).
$$
For each individual true label average $\prod_{\ell\in S}P_\ell(\vartheta_{\ell,j}w_\ell)$ over normalized Haar measure on the subgroup
$$
 \Gamma^\perp=\{w\in(\mathbf S^1)^S:w^e=1\ \text{for all }e\in\Gamma\}.
$$
Integration of the absolutely convergent product of Fourier series gives exactly $\sum_{e\in\Gamma}\vartheta_j(e)/\lambda_e$. The characters trivial on the whole annihilator are precisely $\Gamma$; in Smith normal form this statement uses all the finite components if $\Gamma$ is nonsaturated.

Choose $r$ valuation coordinates giving an injection on $\Gamma$. The projection of $\Gamma^\perp$ onto the product of the remaining circles is onto: a character vanishing on this compact image (identically one in multiplicative notation) would extend by the zero exponent in the selected coordinates to a member of $\Gamma$, necessarily zero by injectivity. Thus the projected Haar measure is full Haar. Bound the selected factors below by $c_2^r$ and integrate the remaining product of Poisson kernels, whose integral is one for every shift by the phases $\vartheta_{\ell,j}$. This proves the lower bound pointwise and hence after the empirical average over $j$. It includes $r=0$ and $S$ empty.

Finally $r<\rho_*\ll1+A$. Choose the initial absolute $K$ large enough that the absolute $O(R_0^{-1/2})$ is below $c_2^{\rho_*}/4$ for all $A\ge1$. Take $K'$ larger than the corresponding exponential constant in the other error. These choices use only the absolute linear bound on $\rho_*$ and the absolute dyadic estimates. Then choose $c$ in (1) small enough for (2) and $R_0^3\le y^{1/2}$. For sufficiently large $p$ the normalized mean has positive real part. The rank and actual geometric cofactor conclusions follow from §§3–5 of the preceding theorem with this enlarged kernel bound. All elementary asymptotic comparisons in this proof are effective. The separate short-sum threshold for the genuine nonzero primitive marked projection is still not asserted effective. This result does not establish nonvanishing for a power-sized index $a=p^\delta$ or give a prescribed primitive projection on arbitrary small-height original curves.
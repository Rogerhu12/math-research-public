# The quadratic unit Mellin moment under the algebraic change between the two original Robert germs

Work with the exact original functions, old points and differential in [R6](../results/R6-first-division-moment-formula.md), proof 5d6dee71ae6b10db023076615340280e5d6102c5, the single-curve normalization of R123, original proof 5424800e909e14e44e161ea79da82e8112b19010, and the algebraic relation of R129, original proof 78510360acb88af6f6edf17c23a8b932c87eccc7. Put $u=1/x$ on the even quotient of $E:y^2=x^3-x$, $h(u)=f_{137}$ and $k(u)=f_{219}$. At the marked point $u=0$, write $k=A(h)$ with $A(U)=\sum_{j\ge1}A_jU^j$. Here $h(0)=k(0)=0$, $h'(0)\ne0$ in the $u$-coordinate and $A_2\ne0$. All $A_j$ belong to one ring of $S$-integers in the fixed old field. In particular the composition concerns the original rows before applying the tame projector or dividing by a Mellin parameter.

## The ordinary coordinate and the exact finite range

Fix an ordinary prime $p$ outside a fixed finite set. Use the **same** integral Igusa isomorphism $\theta:\widehat{\mathbb G}_m\to\widehat E$ and the same differential for both rows. If $\theta^*\omega=\lambda\,dX/(1+X)$, then $z(\theta(X))=\lambda\log(1+X)$ for the strict old elliptic logarithm, with $\lambda$ a unit. Thus the integral Amice transforms $H=h\circ\theta$, $K=k\circ\theta$ satisfy

$$
 K(X)=A(H(X)),\qquad H(X)=cX^2+O(X^3),\qquad c=\lambda^2c_{137,1}\in\mathcal O^\times .

$$
Here the composition includes the quotient to the $u$-line. The equality uses the raw original scalings on both rows.

For a bounded measure $\mu$ on $\mathbb Z_p$, its Amice transform $\int(1+X)^x\,d\mu(x)$ has coefficient at $X^n$ equal to its value on $\binom xn$. Therefore $\mu_K=\sum_{j\ge1}A_j\mu_H^{*j}$ for **additive** convolution. Multiplication of transforms gives convolution by the binomial theorem. The terms define uniformly bounded measures and the $j$th transform begins in degree $2j$. The pairing of the tail with a continuous test tends to zero, since the test's Mahler coefficients tend to zero. This proves weak convergence and equality on every continuous test. Multiplication of unit Mellin series is a different operation.

Choose $b$ generating $\mathbb Z_p^\times$, and put

$$
 L_b(x)=\log(x^{p-1})/\log(b^{p-1}),\qquad
 \Phi(x)={\boldsymbol1}_{p\nmid x}\binom{L_b(x)}2 .

$$
Define the test to be zero on the nonunits without evaluating the logarithm there. The quadratic coefficient of the raw 219 unit Mellin series $\mathscr F_{219}$ is exactly $\langle\Phi,\mu_K\rangle$, by R123(3); under simultaneous usual-primary infinity both original raw series are divisible by $T^4$. In what follows the brackets on a transform denote pairing with its measure and formulas for this coefficient take values modulo $p$.

For a nonzero least digit $a$ and second digit $v$ in $\{0,\ldots,p-1\}$,

$$
 L_b(a+pv)=C_b(a)+\eta v/a\bmod p,\qquad
 C_b(a)=L_b(a)\bmod p,\qquad\eta=(p-1)p/\log(b^{p-1})\bmod p\ne0.

$$
This follows by expanding $\log(1+pv/a)$. Lucas identifies the Mahler basis indexed by $i+pj$, $0\le i,j<p$, with $\binom ai\binom vj$ on the two digits. These $p^2$ functions form a basis of all functions of the two digits, and the test belongs to this space. Its degree in $v$ is two. The coefficient of $\binom v2$ is $\eta^2 a^{-2}$ on units and zero at $a=0$, hence $\eta^2 a^{p-3}$ on all residues for $p\ge5$. Thus the exact highest nonzero Mahler index and coefficient are

$$
 d_p=3(p-1),\qquad [\,\tbinom{x}{d_p}\,]\Phi=\eta^2(p-3)! .

$$
Terms of lower $v$-degree have index at most $2p-1$. At $p=5$ this gives index $12$; application to the original rows at a specific prime still requires the stated good-unit hypotheses. At $p=3$ the upper digit coefficient instead equals $\eta^2a^2$ and the top index is $8$. This prime is inert and divides the old 219 level.

Write $J=3(p-1)/2$, $m=(p-3)/2$. The complete quadratic Mellin coefficient reduces to $\sum_{1\le j\le J}\overline A_j\langle\Phi,H^j\rangle$. The coefficient multiplying $\overline A_J$ is the unit $c^J\eta^2(p-3)!$. This determines the last index of the linear functional on compositional coefficients. It does not assert independence of the actual $\overline A_j$.

## The part with $p\le j\le J$

Put $B_p(U)=\sum_{s=0}^m\overline A_{p+s}U^s$. Through degree $d_p$ one has $H^p=c^pX^{2p}$, since $3p>d_p$. The factor $X^p=(1+X)^p-1$ modulo $p$ pairs with a test by the difference $\Delta_p\phi(x)=\phi(x+p)-\phi(x)$. On the entire domain $\Delta_p^2\Phi=\eta^2 x^{p-3}$ modulo $p$, including nonunits. Consequently

$$
 [T^2]\mathscr F_{219}\equiv
 \sum_{1\le j<p}\overline A_j\langle\Phi,H^j\rangle
 +c^p\eta^2(p-3)![w^{p-3}]B_p(H(e^w-1))\pmod p .                  \tag{1}

$$
Here $((1+X)d/dX)^{p-3}$ at zero pairs with $x^{p-3}$ and the exponential through this degree uses only invertible factorials. The complete lower range in (1) retains the $C_b(a)$ dependence. For the 137 row the same formula has just the term $\langle\Phi,H\rangle$.

## The polar decomposition of the upper coefficient block

Work on the residual $\mathbb P^1_u$ over a perfect field containing the old marks. Denote the pole sets of $h,k$ by $\mathcal H,\mathcal K$. By R129 these are simple, disjoint and of sizes 18496 and 41472, with $0,\infty$ in neither. On $\mathcal K$ the values of $h$ are nonzero and $h$ is unramified. For the latter assertion in characteristic zero the 41472 points form one Galois orbit over the field fixing the 137 and dyadic marks: fix one of the opposite dyadic components before the sign quotient. Its points have distinct images, since its dyadic component does not equal its negative. The ramification degree of $h$ on the quotient line is $2\cdot18496-2=36990$, so this orbit cannot lie in its ramification locus. Fixed good-reduction exclusions suffice.

Decompose $k=\sum_{s=0}^{p-1}h^s q_s^p$ in the residual function field. Since $h$ is separating, $1,h,\ldots,h^{p-1}$ are a basis over $k_{\rm res}(u)^p$. Expansion on the original branch gives $q_s=\sum_{t\ge0}\overline A_{pt+s}^{1/p}h^t$, with $A_0=0$. Cartier on differentials, denoted by $C$, retains exactly exponents $pj+p-1$ in a separating coordinate and takes coefficient $p$th roots. Therefore

$$
 q_s\,dh=C(h^{p-1-s}k\,dh),\qquad
 \overline A_{p+s}=\mathcal L(C(h^{p-1-s}k\,dh))^p,\qquad
 \mathcal L(\omega)=\left.\frac{d}{dh}\left(\frac{\omega}{dh}\right)\right|_{u=0}.

$$
In particular $\ell_T=\mathcal L(du/(u-T))=-1/(h'(0)^2T^2)+h''(0)/(h'(0)^3T)$. It is nonzero on $\mathcal K$: it has at most one finite zero away from zero and the whole orbit is defined over the field fixing its coefficients. Again only a fixed finite good-reduction exclusion is needed.

At $T\in\mathcal H$ put $w_T=1/h$, $k=\sum_{i\ge0}k_{T,i}w_T^i$, $a_T=\lim_{u\to T}(u-T)h$. At $T\in\mathcal K$ put $r_T=\operatorname{res}_T(k\,dh)\ne0$. Then for all $0\le s<p$,

$$
 \overline A_{p+s}
 =\sum_{T\in\mathcal K} r_T h(T)^{p-1-s}\ell_T^p
  -\sum_{T\in\mathcal H}k_{T,p-s}\ell_T^p
  -{\boldsymbol1}_{s=0}\sum_{T\in\mathcal H}
       k_{T,0}a_T^p\mathcal L(du/(u-T)^2)^p .                         \tag{2}

$$
Indeed at a $k$-pole the input to Cartier has residue $r_T h(T)^{p-1-s}$. At an $h$-pole that input is $-w_T^{s-p-1}k\,dw_T$. For $s>0$ the output has only a simple polar term, with residue $(-k_{T,p-s})^{1/p}$. For $s=0$ it has in addition $-k_{T,0}^{1/p}w_T^{-2}dw_T$, of double coefficient $-a_T k_{T,0}^{1/p}$ in $u$ and zero residue, since $w_T^{-2}dw_T=-dh$. There are no other poles. Subtract the resulting simple and double partial fractions in $u$. The difference is holomorphic on a projective line and is zero. Applying $\mathcal L$ and raising to $p$ yields (2).

## Separation of the complete 219 polar orbit

The 41472 values $h(T)$ on $\mathcal K$ are pairwise distinct in characteristic zero, hence after every sufficiently good reduction. The group $G=(\mathbb Z[i]/219)^\times\simeq C_8\times C_{72}^2$ acts regularly on this orbit over the field fixing $h$ and the dyadic points, by the primary CRT used in R129. A coincidence would give a nontrivial stabilizer, containing an element of order 2 or 3. A single good reduction tests every such candidate.

Take $l=120011=4\cdot137\cdot219-1$, $i^2=-1$ in $\mathbb F_{l^2}$. On $E$ put $R=4(7,54608)=(17070,9821)$, $U=219R=(3073,72108)$ and $V=137R=(109741,7151)$. The chord and doubling formulas give $30003R=0$ and $(30003/r)R\ne0$ for $r=3,73,137$. The rational Frobenius conjugates $i$ to $-i$, so $U,V$ generate their respective odd CM modules. At 73 and 137 Frobenius exchanges the two Gaussian eigenspaces, and at the inert factor 3 the module is a line over $\mathbb F_9$. The genuine 219 marks of one dyadic component specialize as $T=-P_{137,2}+[c+ei]V$. This component occurs because the dyadic shifts for the two rows are the multiples of $\beta/\bar\lambda$ by $137^{-1},219^{-1}$ modulo $\bar\lambda$, which differ by sign. Reindexing the 137 odd components using $U$ multiplies all following $h$-values by at most one common quadratic sign. The computed values are

$$
 2\sum_{a,b\bmod137}((a^2+b^2)/137)\,
       v([a]U+[c]V+[i]([b]U+[e]V)).

$$
For $t=c+ei$ ranging over $t^2=1$ or $t^3=1$ modulo $219$, the tuples $(c,e;\operatorname{Re},\operatorname{Im})$ are

$$
\begin{array}{rrrr}
(1,0;66483,0)&(64,0;106425,0)&(73,27;62102,113659)&(73,192;62102,6352)\\
(74,0;86898,0)&(109,99;34705,42728)&(109,120;34705,77283)&(142,84;68453,89341)\\
(142,135;68453,30670)&(145,0;33113,0)&(146,27;57909,113659)&(146,192;57909,6352)\\
(154,0;44218,0)&(187,15;63343,63352)&(187,204;63343,56659)&(218,0;53528,0).
\end{array}

$$
To reproduce the table enumerate $0\le c,e<219$, test the two powers in the Gaussian residue ring and sum over $0\le a,b<137$. For rational points $(x,y),(z,w)$ the addition with $[i](z,w)=(-z,iw)$ has slope $(-y+iw)/(-z-x)$. Use the usual chord formula and the identity point convention. For two nonidentity points the odd orders imply $y,w\ne0$, and $x=-z$ would imply $y^2=-w^2$ with $-1$ nonsquare. The resulting sum has nonzero primitive 219 component, so it is neither $O$ nor $(0,0)$ and $v$ has no pole. None of the 15 nonidentity possibilities gives the identity value. This proves separation.

It follows that $L(h,k)=L(u)$ over the old splitting field $L$. Indeed, in the map to the normalization of the image of $(h,k)$, every preimage of the image of a $k$-pole is a simple $k$-pole, and all its ramification indices divide one. Separation of the $h$-values makes this fiber a singleton, whence the degree is one. Also the first sum in (2) by itself is a power sum with 41472 distinct nonzero bases and nonzero amplitudes. In any sufficiently good characteristic the Vandermonde determinant prevents its vanishing for 41472 consecutive exponents. At primes splitting the fixed old field it is exactly the reduction of $\sum_T r_T\ell_T h(T)^{-s}$. Formula (2) retains the complementary jets at every 137 pole, and (1) retains its entire lower block. These conclusions leave open whether the full marked quadratic moment is nonzero for infinitely many study primes.


## Verification of the finite certificate and the original normalization

The root reader checked the ordinary coordinate and test against the complete R123(3), as well as the full Cartier calculation, the orbit argument and the field-degree conclusion. The global reviewer independently implemented the quadratic-field group arithmetic and reproduced all sixteen rows. The root also ran the complete reproducible certificate [r133-original-robert-polar-separation-check.mjs](../scripts/r133-original-robert-polar-separation-check.mjs), including primality, the exact order of the original point, every primitive summand and every possible order-two or order-three stabilizer. Its arithmetic stays within exact integer ranges; every product in the field calculations is reduced before the next multiplication. The finite test proves the stated separation of the fixed characteristic-zero orbit by reduction; it does not numerically test the infinite-prime claim.

In (1) and (2), every contribution is part of the same original function. Nonvanishing of the first polar power sum alone does not exclude its cancellation against the other polar terms or against the lower range of the Mellin coefficient. The complete formulas keep those terms explicitly.

# The absolute factor twelve for the complete four-colour index

Let $E_j:y^2=x^3-j^2x$, $K=\mathbf Q(i)$, and $k_j=\mathbf Q(\sqrt{-j})$. Keep the primary generator, Artin map, old Hamilton coordinates, forty-eight marked quadratics and the full product $\mathcal B_q$ of [c9 R3](../../Astra-ShaPair-c9c9d1e4-20261205/results/R3-the-four-colours-and-original-219-brandt-product.md). Take $q=\pi\bar\pi$, $q\equiv1\bmod4$, $(3/q)=1$, $(219/q)=-1$, outside the fixed bad primes. Write $m=p^a\mid q-1$ for an odd prime power at a sufficiently large good study prime of either splitting type. Use the common unramified coefficient integers $O$ of R57.54–55, extended to contain the old constants when necessary. Put $\Lambda=O[C_m]$, select a generator $T$, and write $[u]=T^{j_q(u)}$ for $u\in\mathbf F_q^\times$. The orientation is the one of R57.55. Set $z=\pi\bmod\mathfrak p$ for the selected study embedding and $N_1(q)=(1-\pi)(1-\bar\pi)$. Throughout $\Omega_j=\Omega/\sqrt j$ is the **single positive real lattice generator** for the Néron differential $dx/(2y)$ as in R57.11. Tian–Yuan–Zhang's total real period counts both real components and equals $2\Omega_j$.

Use the integral split-ratio CRT element $K_j=K_{j,q}$ of R57.55 with this period and the simultaneous Artin orientation fixed there. At a nontrivial character it reads $L_K(\psi_j\eta,1)/\Omega_j$, with $\eta$ the actual anticyclotomic ratio character. At augmentation it retains the two deleted Euler factors. Let $P_j$ be the **sum**, using every ordinary ideal class of $k_j$, of the actual split-oscillator periods in the common integral realization of R57.54–55. At $q$ the row is $[F_J(x)]$, extended by zero on its zeros. Right translation uses $I(g)v(x)=[\det g]^{-1}v(xg)$. At $2$ use the primitive torus invariant in the real eight-argument model, and at the other old finite places the spherical vector. We fix the sign of the new reference $w_{73}$ below. These definitions also apply at a character of any smaller order dividing $m$.

With $d=219$, an equality of elements in the full group ring is
$$
       K_d P_{73}^{\,2}=[3]^{-1}K_{73}P_d^{\,2}.                       \tag{1}
$$
For $z\ne\pm1$, $P_{73}$ and $K_{73}$ are units, so the normalized period $P_d/P_{73}$ is integral. For every $z\ne1$, including $z=-1$, the original product has the following *absolute* leading coefficient:
$$
 -N_1(q)\,[X^2]K_d(1+X)=
                   \big(j_q(\mathcal B_q)/12\big)^2\quad\bmod m.       \tag{2}
$$
The substitution is into $(O/m)[X]/X^3$ and uses $m\mid\binom m2$. Numerical normalization in (2) is tied to the single period specified above. At the opposite scalar, if $\pi\equiv1\bmod m$ in the selected coefficient integers, then
$$
                         j_q(\mathcal B_q)^2=0\bmod m.                 \tag{3}
$$
In particular a prime satisfying the latter hypotheses at depth $2h$ has zero index at the lower depth $h$. Equations (1) and (3) use no ratio with $P_{73}$ in their proofs.

## The old marks and the two nonsplit auxiliary tori

The source for the exact old constants is Tian–Yuan–Zhang, *Genus periods, genus points and congruent number problem*, Asian J. Math. **21** (2017), Theorems 2.1 and 2.6 and the proof on printed pp. 732–733. [Published text](https://web.math.princeton.edu/~shouwu/publications/cn.pdf)

Select $J_0=8i+3j$ of norm $73$, so $\mathbf Z[J_0]$ is the full quadratic order. At 2 take $v^2=73$ in $\mathbf Z_2^\times$. With $u=J_0/v$, the element $H=u+k$ satisfies $HkH^{-1}=u$ and $\operatorname{Nrd}H=2$. It preserves the positive fibre of $\chi_0=\chi_{-4}\circ\operatorname{Nrd}$, since the local character of $\mathbf Q_2(i)$ is one on $2$. In the TYZ standard $k$-axis the primitive invariant is $(f_{(i+j)/2}+f_{(i-j)/2})/2$. It equals a sign on the positive norm fibre and zero on the other one. Transport by $H$ gives the $J_0$-vector, with sign chosen to have value one at the identity.

The four reduced forms of discriminant $-292$ are $(1,0,73),(2,2,37),(7,4,11),(7,-4,11)$. On the two classes of norm seven the norm character is $-1$ and the primitive vector vanishes. The prime above two is represented by an idele supported only at 2; its local component is in the embedded torus fixing the vector. Hence the two remaining terms are both one and $P_{73,\rm old}=2$ in the standard primitive normalization. The corresponding old reference at $k_3$ has one class with value $P_{3,\rm old}=3$, by the same source and c9 R3. The common global scale for the oscillator may be fixed by its old value at the identity. A change of that common scale cancels from every identity displayed here.

For an independent central-value normalization, Tunnell's odd squarefree formula uses $a(j)=N_{32}(j)-N_8(j)/2$, where $N_e(j)$ counts all signed ordered solutions of $x^2+2y^2+ez^2=j$. The pairs $(N_8,N_{32})$ at $j=1,3,73$ are $(2,2),(4,4),(16,12)$, respectively. Thus $a(j)=1,2,4$. One may enumerate $|z|\le\sqrt{j/e}, |y|\le\sqrt{(j-ez^2)/2}$ and count the integral roots for $x$. Since $L(E_1,1)/\Omega=1/4$, the fixed values $L(E_3,1)/\Omega_3$ and $L(E_{73},1)/\Omega_{73}$ are respectively $1,4$. The base value also follows from TYZ's $\mathcal L(1)=1$ and its definition using the total real period. [Tunnell, Theorem 3](https://sites.math.rutgers.edu/~zeilberg/EM22/JT1983.pdf)

At $q$ both $k_d$ and $k_{73}$ are unramified quadratic fields. Their odd-order finite row sections have full support. The $q+1$ oscillator charts of R57.54 have residual determinant $\pm q$, so each section and the full four-class sum exist over $\Lambda$, regardless of $p$-depth. The action of each transport $g$ of a marking includes $[\det g]^{-1}$; it takes the marked row of $J$ exactly to that of $gJg^{-1}$. For the dual model the signs of both exponents reverse. The multiplication by $-1$ when reversing $J$ has trivial odd angular character. Since the quadratic orders are maximal, every local row and its class transport is invariant under the corresponding full integral torus. The oscillator is the same linear functional for $d,73,3$. There is no division by $\#C_m$.

Let $M$ be the intertwiner in R57.55, with kernel $[\det(x,y)]^{-2}$ over distinct projective rows. For a nonsplit mark $J$, write $M v_J=m_J\overline{v_J}$ at a nontrivial character. The bar is complex conjugation in the global algebraic model before taking a study embedding. Explicitly
$$
        m_J=[F_J(x)]\sum_{y\ne x}[\det(x,y)]^{-2}[F_J(y)] .
$$
Every denominator in this finite expression is a unit, and the answer at augmentation is $q$ regardless of $x$. Equivariance and the uniqueness of the invariant row give independence of $x$ at all characters. Indeed at the trivial character the nonsplit row is constant. Choose $s^2=3$ in $\mathbf F_q^\times$. The trace-zero matrices $J$ and $sJ_0$ have the same irreducible characteristic polynomial; hence $J=gsJ_0g^{-1}$ for some $g\in\mathrm{GL}_2(\mathbf F_q)$. The transported row is $[s]I(g)v_{73}$. In the opposite model the same transport acts on its conjugate but with factor $[s]^{-1}$. Thus
$$
                         m_d=[3]m_{73}\qquad\hbox{in }\Lambda.          \tag{4}
$$
The augmentation verification and all nontrivial characters, including the imprimitive ones, give (4) by character separation in a torsion-free group ring. Both $m_{73}$ and $m_d$ are units by the augmentation criterion for $O[C_{p^a}]$. The sign of $s$ has no effect.

## The exact absolute square

In the primitive old class-sum formula of TYZ p. 732 the field-dependent coefficient is
$$
           \frac{w_{k_j}^{\,2}\sqrt{|D_{k_j}|}}{2^5\,3^{b_j}\pi_{\rm an}^{\,3}}\,(w_j,w_j)_{\rm Pet},
$$
where $\pi_{\rm an}$ is the circle constant, $b_j=1$ if $2$ is inert and $b_j=0$ otherwise. In particular the inert dyadic divisor is **three**. In Theorem A.4 the corresponding factor is $(1-1/2)/(1+1/2)=1/3$, while the ramified factor for conductor exponent five is $2(1-1/2)=1$. The old vector norms for $k_d,k_{73},k_3$ are respectively $6,1,6$. The half-numbers of roots of unity are $1,1,3$; the absolute discriminants are $219,292,3$.

To transport the ratio of these coefficients to a nontrivial angle, apply the complete Waldspurger formula to the two actual tests. At every odd place away from $q$ the normalized spherical coefficient for the embedded maximal order equals one, including ramified torus places. For the ramified torus the two cosets give $1+\Phi_1$ in unit-coset volume, with $\Phi_1=(\alpha+\alpha^{-1})/(\sqrt l+1/\sqrt l)$ and $\alpha$ a normalized spherical parameter. Multiplication by the normalized base-change and adjoint factors cancels $1+\Phi_1$ as in R31 §2. The absolute field-dependent Haar factors are the ones already incorporated in the old formula. At $q$ the two nonsplit rows have norm one and their raw torus integrals are one in compact probability measure; the local base-change $L$-factors are both one and the two $\eta_{k_j,q}$ factors agree. At $2$ the angular character on the Gaussian ramified uniformizer is trivial since $(1+i)/(1-i)=i$, and the dyadic representations and actual primitive vectors are the old ones. At infinity the weight and toric characters are unchanged. The global adjoint and common quadratic-base factor $L_K(\psi_1\eta,1)$ are the same for both fields.

Consequently the ratio of the absolute old class coefficients for $d$ versus $73$ is
$$
          \frac{\sqrt{219}}{\sqrt{292}}\frac{6}{3}=\sqrt3 .
$$
The corresponding ratio $d$ versus $3$ is $\sqrt{73}/9$. For this latter moving comparison the split open orbit at $q$ has squared norm and raw toric mass $(q-1)/(q+1)$; its inverse is supplied by the ratio of the local quadratic Euler normalizations, as proved in R57.54–55. All comparisons with this split reference are in characteristic zero before restoring the integral identity. In the real eight-argument space, complex conjugation of a vector is equivariant with the real group action and fixes the actual primitive vectors for every torus; thus the dyadic conjugacy scalar in the ratio is one. The global intertwining scalar cancels for the two class sums. At a nontrivial character the ratio of the two period-conjugacy multipliers is $m_{73}/m_d$, precisely in the order of R57.55. These statements can be used without dividing any period: the global intertwiner takes each conjugate period to the original period times the same scalar and its specified finite local factor.

Using $\Omega_d/\Omega_{73}=1/\sqrt3$, the absolute comparison and (4) now give (1) at every nontrivial character at which the common $L_K(\psi_1\eta,1)$ is nonzero. This follows also if either individual central value vanishes by cross-multiplying the two Waldspurger identities. If the common factor itself vanishes, both actual periods vanish by those identities and (1) still holds. At the trivial character $K_d(1)=P_d(1)=0$. Character separation proves the full integral equality, without cancelling a zero-divisor in $\Lambda$.

## The quadratic coefficient and the two scalar residues

Put $x=\pi^{-1}$ in the chosen coefficient integers. R57.54 (2)–(4), with the primitive grid and ordinary class counts specified above, give
$$
 P_{73}(1)=2(1-x^2),\qquad P_3(1)=3(1-x)^2,\qquad
 P_d(1)=0,\qquad [X]P_d(1+X)=\frac{2x}{24}j_q(\mathcal B_q)\pmod m .
$$
Indeed the nonsplit $73$ row at the trivial angular character is the constant primitive-grid test; its oscillator evaluation is $1-x^2$ times the old evaluation, on each of the four classes. The original first coefficient uses the complete 96 oriented old transports and the $24$-average, unique left kernel for every norm-$q$ generator and the trace-zero cancellation of the constant part. The CRT augmentations are $K_{73}(1)=4(1+\pi^{-1})(1+\bar\pi^{-1})$ and $K_3(1)=(1-\pi^{-1})(1-\bar\pi^{-1})$. Their signs differ because $(73/q)=-1$ while $(3/q)=1$.

If $z\ne\pm1$, division by $P_{73}$ in (1) is permitted: its augmentation is a unit, which is equivalent to invertibility in this local group ring. It follows that $K_d$ has zero constant and linear coefficients. The coefficient of $X^2$ is
$$
 4(1+x)(1+x^{-1})
       \left(\frac{x}{24(1-x^2)}\right)^2\,j_q(\mathcal B_q)^2
   =\frac{x}{144(1-x)^2}\,j_q(\mathcal B_q)^2 .
$$
Here $\bar\pi^{-1}\equiv x^{-1}\bmod m$ and $N_1(q)\equiv -(1-x)^2/x\bmod m$, proving (2).

For $z=-1$ use the original $3$ reference, whose augmentation is a unit. The global prefactor in R57.55 (3), before its intertwiner ratio and $K_3$, is exactly $9$ by $\sqrt{73}/9$, $\Omega_3/\Omega_d=\sqrt{73}$, and the real dyadic model above. The two *open-row* scalar augmentations are $q-2$ and $q$; on a closed split row there is no claim that the augmentation intertwines as an eigenline. The original identity gives
$$
 [X^2]K_d=9\,\frac{q-2}{q}\,
       (1-\pi^{-1})(1-\bar\pi^{-1})
       \left(\frac{2x}{72(1-x)^2}\right)^2 j_q(\mathcal B_q)^2
       =\frac{x}{144(1-x)^2}j_q(\mathcal B_q)^2\bmod m .
$$
This proof via $3$ works for every $z\ne1$.

Finally if $\pi\equiv1\bmod m$, $K_{73}(1)$ is a unit and $P_{73}(1)=0\bmod m$. Work in $(O/m)[X]/X^3$. On the left of (1) one factor has zero constant term and the other is the square of such a factor, so their product is zero. On the right $P_d(1)=0$ and its linear coefficient is the indicated unit times $j_q(\mathcal B_q)$. This proves (3); in particular one cannot remove the square at the very same precision without further input.

The nonzero reference and the numerical factor $12$ fix the analytic normalization of the genuine marked quadratic coefficient. The original regulator comparison still contains the coefficient of the ground Robert class in the integral Mordell–Weil basis, and the equality $\mathcal B_q=\mathcal C_q^{12}$ in the residue field has not been deduced. The formulas give no nonvanishing of that ground coefficient at unboundedly many study primes.

## Registered inputs and independent checks

The integral cyclic conventions and the actual old transport are [R57.54](R57-fifty-fourth-supplement-the-exceptional-split-row-and-the-complete-four-colour-product-for-the-original-curve-219.md) and [R57.55](R57-fifty-fifth-supplement-the-full-cyclic-square-and-the-ordinary-bound-for-the-split-four-colour-product.md). The arithmetic comparison whose separate scalar remains is [R57.88](R57-eighty-eighth-supplement-one-scalar-for-the-original-four-colour-product-at-all-generic-split-primes.md). In its notation the calculation above proves $C_0=9$ in (6); it does not assign a value to $\mathfrak c_p$.

The root read the complete 13872-byte proof, raw Git blob acbbdb04933b286b79a1d58da2896f87de2e4e2c, and independently read the published TYZ page images 732–733, Theorem A.4 and Tunnell's Theorem 3. The exact integer counts at $1,3,73$ were recomputed. A separate normalization check at $q=2293$, $m=191$, $i_q=600$, generator $2$, compared every coefficient of the finite intertwiner for the actual marks $(5,13,5)$ and $(8,3,0)$: the two integral histograms, each with augmentation $2293$, differ by the group monomial $[3]=T^{107}$. This check is independent evidence for the direction of the phase; the proof for all permitted primes is (4).

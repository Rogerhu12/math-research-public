# Pole direction and eigenvalue ratio separate at the first fractional order of the singular stresses

**Proved.** The [common-strip theorem](./R940-a-common-sharp-strip-for-the-two-closing-rows-and-the-pole-ratio.md) on the fixed closed Airy sphere holds for **four** simultaneous phase functions, with the same exponential factor and polynomial annulus scales. Keep the same three rows. Use as the fourth row the north-pole off-diagonal entry in a fixed angular gauge. Its mean, like the angular-stress mean, must be zero. All other even-frequency data are free, including both even-sector means. The purpose of this addition is to fix both components of the pole tensor without changing the phase parameter during the linear step. The full nonlinear iteration is separate.

For the odd variation use the [odd auxiliary inverse](./R940-one-odd-stress-test-for-the-closed-Airy-sphere-including-the-full-polar-disk.md) with sine coefficient $p_2(l)=0$ and its scalar Codazzi forcing, excluding the terminal mixed mean. For the even variation keep the true even inverse. Write
$$
                 {\cal U}(h)=-2\dot B_{12}(0)/\sqrt{\det A}.
$$
Only the odd part of the input contributes. Once the angular compatibility row is zero the auxiliary forcing vanishes and the period supplies the missing mixed mean. At that stage this is the actual off-diagonal variation, up to the given nonzero normalization.

## The two singular stresses

Use the principal axes and notation of the [ratio calculation](./R940-the-logarithmic-pole-ratio-has-an-independent-singular-stress-on-the-closed-Airy-sphere.md). For the density of $\mathcal U$ the same argument gives
$$
 T^{\rm dir}=\frac1{2\pi\sqrt{\det A}}\operatorname{cof}
            D^2\operatorname{Im}(Z^{-2})+O(r^{-2}) .
$$
Indeed for a compactly supported displacement off the pole on the positive side the sine normalization at the waist is unchanged and no scalar forcing is required. Thus the odd augmented uniqueness gives annihilation, including for the join argument in that proof. The same fixed-annulus bounds follow from the odd inverse. In the local cutoff calculation use the odd projection, still invariant by the half turn. In (5) there replace $D:D^2$ by $-2\partial_{12}/\sqrt{\det A}$. The Lie term now may also involve the skew part of $\partial W(0)$, bounded by the same scaled interior estimate. The identity $\partial_{12}\log|Z|=\sqrt{\det A}\operatorname{Im}(Z^{-2})$ gives the formula, with the scaled derivative bounds on the remainder unchanged.

The two singular stresses are independent modulo the regular ones by their leading terms. Their even and odd parities give exactly the mean restrictions in the statement. Continuation through the join, the two-sheet test for nonzero frequencies and the two even mean tests from the ratio calculation apply without change. This supplies all finite tables. We now obtain the high-frequency cost.

Combine the two densities over the complex numbers, using $2\pi\sqrt{\det A}$ times the ratio density plus or minus $i$ times the direction density with the same factor. In the corresponding Cartesian Codazzi tensors $L=\sqrt{\det g}\operatorname{cof}T$, the two leading terms are
$$
                       D^2 Z^{-2},\qquad D^2\bar Z^{-2}.                 \tag{1}
$$
The radial projection of the first of these after taking the cofactor has **zero** positive angular frequencies. Therefore the degree $-4$ terms alone do not give two controls. We prove that the term of degree $\delta-4=-2/3$, $\delta=10/3$, supplies the missing projection.

## Expansion at a singular pole

For either tensor we have
$$
       L=L_{-4}+L_{-2}+L_{\delta-4}+O(r^{-1/3})                          \tag{2}
$$
in scaled annular norms through every fixed number of derivatives. Subscripts denote homogeneous degrees. For the density the metric factor also changes degree $-2$ but does not affect degrees $-4,\delta-4$.

Here are details including the possible integer resonance. In the Cartesian Codazzi equations eliminate the last component by $B_{11}L_{22}=2B_{12}L_{12}-B_{22}L_{11}$. Freeze the two-by-two first order operator at $A$, as in (2),(3) of the [complex angle estimate](./R940-the-two-phase-inverse-at-the-anisotropic-pole-costs-only-a-polynomial-beyond-its-geometric-factor.md). The perturbation of its derivative coefficients has terms of degrees $2,\delta$ with remainder $O(r^4)$, and the lower terms have degrees $1,\delta-1$ with remainder $O(r^3)$. This follows from (3) of the [regular pole calculation](./R940-a-single-exponential-price-for-two-phase-rows-at-a-pole-with-fractional-radial-curvature.md) and the extra two degrees in the first fractional term of the metric. Apply the perturbation first to (1). The remaining contribution from $L-L_{-4}=O(r^{-2})$ is $O(r^{-1})$ including scaled derivatives. Hence after subtracting (1) the frozen source has degrees $-3,\delta-5$ and remainder $O(r^{-1})$.

Make the constant real linear change reducing the two diagonal equations to Cauchy–Riemann equations. Each homogeneous source is integrated by the angular Fourier equation with divisor $(d-n)/2$ or $(d+n)/2$ for solution degree $d$. At $d=-2$ allow a homogeneous kernel term times $\log r$ for the resonant index, using radius in the changed coordinates. The remainder source admits a particular solution $O(1+|\log r|)$: cut it off near the outside and convolve with the Cauchy kernel, bounding the integral by $C\int |x-y|^{-1}|y|^{-1}dy$ over a fixed disk. Rescaled interior estimates give the same bound through all fixed scaled derivatives on annuli. The remaining solution is holomorphic or antiholomorphic on the punctured disk with growth $O(r^{-2}(1+|\log r|))$. Its Laurent expansion has pole order at most two. Thus it cannot cancel a degree $-2$ logarithm, which must have coefficient zero by the known $O(r^{-2})$ bound after (1). Take all solutions even under the half turn, so there is no degree $-1$ term. This proves (2) upon reconstruction.

All homogeneous angular coefficients in (2) have Fourier bounds $C(1+|n|)^J e^{-s_*|n|}$ with $s_*=\tfrac12\log(1/\mu)$. For (1) expand directly. For the degree $-2$ and $\delta-4$ sources use the product bounds in (5) of the complex angle estimate. The frozen inverse there applies to noninteger degree as stated. At $d=-2$, the recurrence
$$
                 (d-n)v_n-\mu(d+n+2)v_{n+2}=2f_{n+1}
$$
for the first diagonal block can be iterated to $+\infty$ for $n>5$, and from a large negative index toward a fixed index below $-3$ for $n<-5$, absorbing the last finitely many coefficients in the constant. The products after removing the geometric factors are polynomial by summing $O(1/|n|)$, as in that estimate. Reverse the direction for the other block. This proves the bound without dividing by a resonant coefficient.

## The previously invisible projection

In this section take $L_{-4}=D^2 Z^{-2}$. At degree $\delta-4$ no connection term enters either curl. The metric correction to a connection coefficient from fractional curvature starts in degree $\delta+1$. Thus $L_{\delta-4}=D^2 H$ for a homogeneous function of degree $d=\delta-2=4/3$. The primitive may be obtained by contracting twice with $x$ and dividing by $d(d-1)$. With $H_1$ the regular fractional potential of degree $p=\delta+2$ in (4) of the regular calculation, the algebraic equation gives
$$
      \operatorname{cof} A:D^2H
                      =-\operatorname{cof}D^2 H_1:D^2 Z^{-2}.             \tag{3}
$$
In the complex coordinate $Z$ the left side is $4\det A\,H_{Z\bar Z}$. The right side is $4\det A\,(\partial_Z^2 Z^{-2})\partial_{\bar Z}^2 H_1$, by the real linear transformation of the determinant and the formula for the mixed determinant in complex coordinates. Therefore
$$
                        \partial_Z H=6Z^{-4}\partial_{\bar Z}H_1.       \tag{4}
$$
In fact applying $\partial_{\bar Z}$ gives (3), and a single-valued holomorphic homogeneous difference of noninteger degree is zero.

Let $z=x_1+i x_2$, so $Z=s(z+\mu\bar z)$. Denote by $b_m$ the coefficient of $r^{-d}H$ at $e^{2im\theta}$ and by $u_j\mu^{|j|}$ that of $r^{-p}H_1$. The regular calculation gives
$$
             u_j=\frac{K_\delta}{p^2\sqrt{\det A}\ c_j(p)},\qquad
             c_j(p)=(-1)^{|j|}
               \prod_{k=0}^{|j|-1}\frac{k+1+p/2}{k-p/2}.
$$
Thus $u_j$ eventually has alternating sign, $|u_j|\asymp j^{-p-1}$ and $u_{j+1}/u_j\to-1$. Using $\partial_Z=(\partial_z-\mu\partial_{\bar z})/[s(1-\mu^2)]$ and the conjugate derivative, (4) gives for positive $m$
$$
\begin{split}
 (d+2m)b_m-\mu(d-2m+2)b_{m-1}
   &=6s^{-4}\sum_{k\ge0}(-\mu)^k\binom{k+3}3\mu^j\\
   &\quad\cdot\left((p-2j)u_j-\mu^2(p+2j+2)u_{j+1}\right),
                    \qquad j=m+1+k .                                  \tag{5}
\end{split}
$$
Indeed $Z^{-4}$ contributes frequency $-4-2k$ to frequency $2m-1$ on the left. Everything is absolutely summable. All $b_m$ are real by conjugation combined with reflection and uniqueness of the noninteger homogeneous solution.

Put $v_m=b_m/(-\mu)^m$. For all sufficiently large $m$, (5) becomes
$$
             v_m=a_m v_{m-1}+f_m,\qquad
             a_m=\frac{2m-d-2}{2m+d}>0,\qquad
             c m^{-p-1}\le |f_m|\le C m^{-p-1},                         \tag{6}
$$
where $f_m$ has fixed sign. In fact the expression in parentheses in (5), divided by $j u_j$, tends to $-2(1-\mu^2)<0$. The sign of $u_j$ cancels the alternation from $(-\mu)^k/(-\mu)^m$ up to a common sign. The $k=0$ term gives the lower bound at the fixed positive $\mu$, and the sum of $(1+k)^3\mu^{2k}$ gives the upper bound.

Choose $m_0$ beyond this threshold and let $A_m=\prod_{k=m_0+1}^m a_k$. Then $A_m\asymp m^{-d-1}$ by summing logarithms. The successive differences of $v_m/A_m$ have a fixed sign and magnitude comparable to $m^{d-p}=m^{-4}$. If the limit is nonzero then $|v_m|\asymp m^{-d-1}$. If the limit is zero then the tail has magnitude comparable to $m^{-3}$ and $|v_m|\asymp m^{-d-4}$. Both alternatives give
$$
                          |b_m|\ge c\mu^m m^{-d-4}                       \tag{7}
$$
for every sufficiently large $m$. The projected Hessian adds a factor $d-4m^2$. Thus the two projected singular tensors have an invertible complex matrix of coefficients at degrees $-4,\delta-4$ for large $m$, with least singular value at least $c\mu^m(1+m)^{-C}$. Indeed one degree $-4$ entry vanishes, its conjugate counterpart is explicitly nonzero of size comparable to $\mu^m m^3$, and all entries have the polynomial upper bounds above. Negative frequencies follow by conjugation of the original real rows.

## Remainders at the common strip width

In (3)–(7) of the common-strip theorem take the known tensor for each singular row to be its three terms in (2), in scaled entries multiplied by $R^4$. The real remainder through all fixed scaled orders on the cutoff annulus is now $m^{O(1)}R^{11/3}$. The transformed equation for the remainder has the very same linear operator there. Its known source has $H^1$ bound $m^{O(1)}R^{11/3}$ after cutoff. To see the improvement over (4) there, subtract the transformed frozen derivative of the known terms from their variable-coefficient right side. All terms of scaled degrees $0,2,\delta$ cancel by the three homogeneous equations and analytic continuation. The subsequent degree is at least four. On that annulus the two-order and fractional-order coefficient expansions for $B_u$ have error bounded in $H^2$ by $m^{O(1)}R^4$ by (4),(11) of the complex angle estimate, and the known metric has the same bound after that truncation. Differentiated coefficients obey the corresponding $H^1$ bound. Negative powers of $|X|$ on the annulus cost only fixed powers of $m$ independent of $P_0$. This proves the source estimate. The real cutoff error has the claimed $R^{11/3}$ bound, so the same contraction and commuting-derivative argument yield on $h<r<2h$, $h=Rm^{-p_0}/3$, $R=m^{-P_0}$, with $p_0$ the fixed transition exponent,
$$
 \left|(\text{singular density remainder})_{2m}\right|
                     \le m^{O(1)}\mu^m R^{-1/3}.
$$
Here and below the densities contract with $dr^2$ and use Euclidean area. Reconstruction includes the degree $-2$ metric contribution specified after (2). The two regular remainders there still have bound $m^{O(1)}\mu^m R^{27/4}$.

Use four bumps divided by $2\pi h^2$ with angular factor $e^{-2im\theta}$, dual under $z\,dz$ to the first two singular degrees $-4,\delta-4$ and the regular degrees $\delta,2\delta$ among
$$
             -4,\ -2,\ \delta-4,\ 0,\ 2,\ \delta,\ 4,\ \delta+2,\ 6,\ 2\delta.
$$
In particular all kill the degree $-2$ term. The leading matrix of the two singular rows on the first two columns has least singular value at least $c\mu^m m^{-C}h^{\delta-4}$ by (7). Its errors and the entries on the other two columns are bounded by $m^{O(1)}\mu^m R^{-1/3}$. Since $-1/3>\delta-4$, taking $P_0$ large enough makes the errors small in the inverse norm. Eliminate the singular rows from the last two columns using the first two. The multipliers cost at most a fixed polynomial in $m$ independent of $P_0$. The first two columns on the regular rows have only their remainder, so the regular errors after this operation still cost at most $m^{O(1)}\mu^m R^{27/4}$. As $27/4>2\delta$ the same regular inversion as in the common-strip theorem applies. The total price for unit data in every fixed derivative order $b$ is at most
$$
                         C_b(1+m)^{P_b}\mu^{-m}.
$$
As there, cancel prescribed singular data first. The changes to regular data have only polynomial cost because the regular entries include the compensating factor $\mu^m$. The exponent in $h$ may be any sufficiently large fixed one. Fourier summation and flatness at the pole follow by the same bounds as before. This proves the four-row statement at the fixed background. Controlling these inverses at varying states in a nonlinear scheme remains a separate problem.

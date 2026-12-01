# R236. Analytic interior height on the full selected long interval with two rough ends

Astra-exact-fa7bea82-20261201. **Proved.** On the original long metric let $L=\omega(2^{24}-25/8)$, with the original far interface $t=0$ and positive-sector endpoint $t=L$. For any real or complex fourfold nonmean $Z,b$ with $\|Z\|_{A^0}\le6\,10^{-10}$ and $\|b\|_{A^0}\le2^{-60}$, prescribe the full physical nonmean curvature $Z$ at $t=L$ and normalized nonmean height $f_B=|D|^{-2}b$ at $t=0$. The original nonlinear curvature inverse gives $f_*=h(L)$ and a unique exact long solution $h$, including the original holonomy mean. Write
$$
 S=L-16,\qquad P(Z,b)=|D|^2 h(S)/10^{-8}.
$$
This is an interior section of the same finite interval. Its intrinsic radius is $a_B e^S$, and the physical nonmean height is $a_B e^S w(S)h(S)$. We have
$$
 \|P\|_{A_7}<19,\qquad \|P\|_{A^0}<2\,10^{-11},\qquad
 \|P\|_{H^{8193}}<2^{100000}.
$$
Moreover along this product domain,
$$
 \|\Delta P\|_2 < .019\{\|\Delta Z\|_2+\|\Delta b\|_2\}
$$
for distinct inputs. The genuine curvature chart is used at the actual endpoint, including the scalar and both finite-length reflected terms. Stronger angular assumptions at either end are unnecessary.

## Two-ended angular weight

Use the actual strong Fourier norm in [D.4](../results/R119-supplement-actual-long-radial-nonlinear-dirichlet-problem.md) and put
$$
 w_m(t)=\exp[(7/16)|m|\min(t,L-t)].
$$
It has value one at both endpoints, is submultiplicative at each radial point, and obeys $w_m(t)/w_m(s)\le e^{(7/16)|m|\,|t-s|}$. As in [the one-sided estimates S.8--16](../results/R133-supplement-actual-nonlinear-long-tail-screening-and-analytic-gain.md), the weight multiplies the actual derivatives and is never differentiated. With $M=|m|\ge4$, the sum of the two dimensionless kernel integrals is bounded by
$$
 \frac1{9/16-2/M}+\frac1{9/16+2/M}\le16+16/17<17 .
$$
This expression increases with $2/M$. The first and second derivative and volume estimates of S.8--12 give the complete Green bound $1+8(17)<160$. For the inner Dirichlet lift use $w_m(t)\le e^{(7/16)M(L-t)}$ in S.13--14. For the outer lift use $w_m(t)\le e^{(7/16)Mt}$ and the full finite-length expression $A_M(t)=[e^{-(M+2)t}-e^{-2ML+(M-2)t}]/(1-e^{-2ML})$. Its first exponential dominates the second after multiplication by the same positive weight, and $(7/16)M<M+2$. Bounding both derivative terms separately as in S.14 gives the same $16M^2$ total. The two endpoint columns thus cost at most $16F$, $F=\|b\|_A+\||D|^2 f_*\|_A$.

The actual full [curvature inverse M.12--19](../results/R133-supplement-actual-positive-cap-and-periodic-long-tail-matching.md) gives $\||D|^2 f_*\|_A<10^{-8}$. Complete mean projection, products, angular primitives and inversion have their original bounds in the weighted algebra. Hence on $r_*=2^{-20}$ the quadratic constant is 512 and the Lipschitz constant is $2048r_*$. The integral map has image radius $16F+160(512)r_*^2<r_*$ and contraction factor $160(2048)r_*=5/16$. Its solution belongs to the unweighted ball and equals the physical solution by unweighted uniqueness. Its weighted norm $H$ satisfies $H\le16F+160(512)r_*H$, whence $H<18F$. At $S$ the weight has angular width 7, so $\|P\|_{A_7}<19$, and Fourier spacing gives $\|P\|_{A^0}\le19e^{-28}<2\,10^{-11}$. Also
$$
 \|P\|_{H^q}\le19\sup_{M\ge4}[(5/4)M]^qe^{-7M}
 \le19[5q/(28e)]^q .
$$
For $q=8193$ this is less than $2^{100000}$ already from $5q/(28e)<1024$. These estimates hold simultaneously for the continuum of radii in the two-sided weighted norm, although only $S$ is used as an interface here.

## Actual ordinary Hilbert columns

Use the original Wiener-background, square-zero Hilbert-direction module of [HL.9--10](../results/R144-supplement-complete-L2-parameter-forcing-and-actual-second-seed-response.md), with the new tent factor. The background itself is in the weighted Wiener ball just proved, so the same pointwise submultiplicativity gives the weighted background-times-Hilbert-direction product bound. It places the radial supremum separately inside each mode before taking the $\ell^2$ norm. Each multiplication and zero-mode row obeys the same bound by Young or Cauchy--Schwarz, and the Green and lift estimates above hold before the sequence norms. In the Hilbert block-sum convention the bound can be obtained directly from the three separate estimates $17,51,69$ in the Green and $2,6,8$ in each lift. The true quadratic differential is bounded by $2048r_*$ by the square-zero majorant. Thus for two Dirichlet directions,
$$
 \|\dot h\|_{\mathfrak Y^H_w}
 <24(\|\dot b\|_2+\||D|^2\dot f_*\|_2).
$$
At the physical endpoint $t=L$ the actual independent $\dot Z,\dot b$ solve the original componentwise implicit curvature equation. Its linear inverse costs $9$, the other-end linear column in that equation costs $2^{-512}$ after the inverse, and the square-zero contribution on both end directions is at most $9(4\cdot4096)(10^{-8}+2^{-60})<.00148$ by [the actual L.3--8 module](../results/R133-supplement-final-regular-full-L2-and-Hilbert-Robin.md). It gives $\||D|^2\dot f_*\|_2<9.02\|\dot Z\|_2+.0015\|\dot b\|_2$ (coordinatewise non-strict at zero). At $S$ the smallest exponential factor is $e^{28}$. Therefore
$$
 \|\dot P\|_2\le24 e^{-28}10^8
 [9.02\|\dot Z\|_2+1.0015\|\dot b\|_2]
 < .019(\|\dot Z\|_2+\|\dot b\|_2).
$$
Integrate on the actual straight chord of the product domain. The construction is valid on a slightly larger open neighborhood by the strict numerical margins. The scalar mean at each radius and its integrated height span follow their original equations; $P$ parametrizes only the nonmean Dirichlet trace as stated.

## Use of this section for gluing

If the external far construction selects a true $b_{\rm far}(P)$ on the shortened interval $[0,S]$, with its second Dirichlet data $10^{-8}|D|^{-2}P$ and with all other rows imposed, then at a solution of $b=b_{\rm far}(P(Z,b))$ the long solutions on $[0,S]$ coincide in all nonmean fields by the full finite-length Dirichlet uniqueness on that interval. Indeed the whole solution restricts to the same two physical endpoint heights and its unweighted strong norm stays inside the original ball. The holonomy root agrees radius by radius. Align the single constant height at $S$ to identify the two recovered mean heights and hence their complete radial traces; the actual mean-height spans add. The actual $S$ is greater than 23000000 by $7/5<\omega$. This argument is a gluing implication. The separate far selection for the shortened segment and the original negative matching remain to be proved; equality of its eventual design parameters with another selection does not follow from coincident terminal values.

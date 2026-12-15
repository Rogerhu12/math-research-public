# Localizing top stretch at a reach constraint while keeping area strictly above one

**Proved alternative.** Fix the polynomial initial sphere $H$, $D$, $g$, two marked axis labels and three half-turns of the [fixed initial problem](./R940-one-fixed-initial-sphere-and-a-reach-only-alternative-for-whole-motion-approximation.md). Fix any $.298647\le R\le .29873$. Work with the same equivariant polynomial motions starting at $H$, area Jacobian $J\ge1$, reach at least $R$ throughout, and
$$
 L(H)-L(X_1)\ge\alpha D,\qquad .3<\alpha<.3001 .
$$
Use speeds $\lambda\ge\mu$ over $g$ and impose $\lambda\le1.0002$. Let $F(\alpha)$ be the infimum of $\max\lambda-1$ on these motions. This is a speed excess, without squaring. By the initial construction $0\le F<.000155$ everywhere. If $F=0$ at any of these thresholds, the original fixed initial problem has arbitrarily accurate motions with the same $R,g$ and that threshold, including uniform positive image displacement for sufficiently small error. Indeed $\mu\ge1/\lambda$ gives both spectral bounds tending to one. This still gives no rate, effective approximants or limiting smooth motion.

Otherwise there are a nonempty open interval of thresholds and a fixed $\theta>1$ such that throughout this interval we can **also** require
$$
                            \mu\ge1/\theta                           \tag{1}
$$
at every label and time. This class has an upper speed infimum $\Lambda$ with $\theta<\Lambda<1.0002$. For almost every threshold in the interval there are minimizing motions $X^j$, times $t_j$ and labels $a_j,b_j,c_j$ with $b_j\ne c_j$ such that, writing $Y_j=X^j_{t_j}$,
$$
 \begin{gathered}
 \lambda_{Y_j}(a_j)\to\Lambda,\qquad
 \liminf_j J_{Y_j}(a_j)\ge\Lambda/\theta>1,\\
 \frac{2|N_{Y_j}(b_j)\cdot(Y_j(c_j)-Y_j(b_j))|}
           {|Y_j(c_j)-Y_j(b_j)|^2}\to 1/R,\qquad
               |Y_j(a_j)-Y_j(b_j)|\to0
                    \ \text{or}\ |Y_j(a_j)-Y_j(c_j)|\to0.           \tag{2}
 \end{gathered}
$$
Thus one can demand strict area separation at the high speed label in the [normal chord localization](./R940-highest-stretch-and-an-almost-active-normal-chord-must-meet-on-a-large-displacement-sphere.md). The infimum in (2) uses the additional constraint (1). We make no claim it equals the infimum without that constraint. The chord may shrink. The lower speed can still attain its own bound at the upper contact.

## A fixed lower speed constraint with room below the top

Choose $a<b$ in the original interval, $d=b-a<.000005$, with
$$
                        F(b)-F(a)<2d .
$$
Such pairs exist by subdividing an interior subinterval of length $.00009$ into short equal pieces and using monotonicity and the bound $.000155$. At threshold $b$ choose a motion of excess $<F(b)+.1d$. Dilate each image about zero by the factor
$$
                    \max\{1,(1+\tfrac12 d)/[(1+F(a))\min\mu_t]\},
$$
where $\min\mu_t$ denotes the minimum on the pose before dilation. Choose $d<F(a)$, possible by using the fixed positive lower bound on the chosen subinterval. The factor is continuous, one initially, and at most
$$
            (1+\tfrac12 d)(1+F(a)+2.1d)/(1+F(a))<1+3d .
$$
The new speed maximum is $<(1+.000155+.1d)(1+3d)<1.0002$. Since $L(H)\le D/2$, the original terminal half-chord is at most $.2D$. Its increase is below $.6dD$. Reach and area can only increase. Choose
$$
                    1<\theta<1+F(a),\qquad
                    1/\theta<(1+\tfrac12d)/(1+F(a)).
$$
Then (1) holds strictly and so does the chord condition for $\alpha\in(a,a+d/4)$. Use the [polynomial approximation fixing the initial sphere](./R940-one-fixed-initial-sphere-and-a-reach-only-alternative-for-whole-motion-approximation.md#the-initial-sphere), retaining both strict speed bounds. This proves nonemptiness and the stated separation $\Lambda\ge1+F(a)>\theta$.

## The flow and local propagation

Fix a threshold in the smaller interval. Apply the [three-bound flow](./R940-uniform-parabolic-control-of-both-speeds-and-area-with-rigid-directions-in-the-plane.md) using the actual upper speed bound $\Lambda_j\to\Lambda$ of each competitor and this fixed $\theta$. The ratio $.8$ used to state that result is dispensable here. The proof uses the positive gaps $1<\theta<\Lambda_j$, the cutoff levels at thirds between $\theta$ and $\Lambda_j$, and the numerical estimates $\Lambda_j\le1.0002$, $1/\theta>1-.000155$. These give exactly the same coefficient bound for small uniform time. In particular
$$
        \lambda_s\le\Lambda_j+Cs,\quad
        \mu_s\ge1/\theta-Cs,\quad J_s\ge1-Cs .
$$

Near the top speed there is local propagation as in the normal chord proof. For clarity, take a fixed $\ell<\Lambda$ above all the upper cutoff levels $\theta_{2,j}$ for large $j$. At simple speeds $\lambda\ge\ell$ we have
$$
       (c^{-1}\partial_s-A^{ij}\nabla_{ij})\lambda
                         \le C(1+|\nabla\lambda|^2).
$$
Indeed where $\mu$ approaches $\lambda$ the tensor is exactly $I$, so the convexity of the largest singular value gives the inequality directly with just the bounded commutator term. Elsewhere the gap is bounded below. The remainder on dropping stationarity in (4) of the flow proof is a quadratic with bounded coefficients containing $p$ or $q$. Here $h$ from that formula cannot occur in the remainder. The coefficient derivative is $(\nabla_1 A):\nabla dU^1$ which uses only $(p,q,d,e)$ and $(p,q,r)$. The singular-value second differential uses only off-diagonal entries of each increment. Thus the negative definite form in $(d,r,e)$ absorbs the mixed terms and leaves $C(p^2+q^2)$. At coincident speeds in this upper range, $A=I$ locally and a fixed directional test gives the same inequality at upper contact. Comparing on a fixed small intrinsic ball with
$$
            l_0+\epsilon+C_1\,\operatorname{dist}_g(x,x_0)^2+C_2 s,
$$
where the initial speed on that ball is at most $l_0\ge\ell$, gives $\lambda_s(x_0)\le l_0+C_2 s$ by taking $C_1$ large for the lateral boundary then $C_2$ large for the derivatives. This uses no higher geometry of $S$.

## Adding the lower speed to the spatial tests

We give the changes to the [weighted spatial argument](./R940-highest-stretch-and-an-almost-active-normal-chord-must-meet-on-a-large-displacement-sphere.md#weighted-changes-supported-in-open-spatial-regions). Suppose (2) fails. Use the protected cutoffs $\varphi,\xi$ there on the original images, with high region $\{\lambda\ge\Lambda-\rho\}$ for a sufficiently small fixed $\rho>0$, $\Lambda-\rho>\ell$. Thus $\varphi=1$ on a fixed neighborhood of the high region and $\xi=1$ on $\operatorname{supp}\varphi$. Their supports stay a fixed distance from both ends of all chords with quotient above $1/(R+\rho/2)$, including diagonal tests. These cutoffs vanish on poses whose original speed excess is at most $(\theta-1)/2$. This follows by the same compact space-time separation and time partition, since both sets used for the cutoffs are closed on the compactified pairs.

Write $h\downarrow0$ for spatial scale. Apply the flow for time $\gamma h^2$ multiplied by a continuous taper from zero at pose excess $(\theta-1)/2$ to one at $3(\theta-1)/4$. Use all material unit directions on the resulting images. An upper test is a direction with speed $\ge\Lambda-h$, a lower test one with speed $\le1/\theta+h$. All these tests have full heat time for large indices, by the three bounds and the fact that $J\ge1$ originally. All upper tests have $\varphi=1$ by local propagation and the displacement bound. Write $w$ for the unit spatial image of the tested direction.

In the weighted spatial construction use the following enlarged closed sets of tests.
* Include as area tests all $J\le1+h$ and all feet of lower tests.
* Include as protected directions all upper test lines $w$ and, at every lower test, the line perpendicular to $w$ in the tangent plane.

The angular hypothesis holds on all balls of any fixed multiple of $h$ centered near an area test. To see this, any failure gives within bounded scaled distance an area test and protected lines failing to align. These material distances are also $O(h)$ by nearest projection of a short straight chord and the lower speed bound. Take the planar limit at that scale about one such foot. All tests under comparison are on one pose. A protected line requires full flow time, and $\gamma>0$ is fixed. If a lower test occurs in the limit then the lower singular direction is fixed throughout the plane and the larger speed is at least $\theta$. Every protected line is its orthogonal complement, including any upper line present. Otherwise there is an upper contact and an area contact $J=1$, impossible by the planar equality case. Passing to subsequences in the finite witness tests proves the angular assertion.

Consequently with the same Hessian allowance and any sufficiently small $\eta>0$, one obtains $q>0$ and the same ambient change $I+D_t$, fixing the axes. On the tangent put
$$
             M=h^{-2}\big((I+D_t')^\top(I+D_t')-I\big).
$$
Then $\|M\|$ is uniformly bounded and
$$
 \begin{array}{ll}
 \operatorname{tr} M\ge q(\xi^2-\eta)&\text{on area tests},\\
 M(w,w)\le\eta q&\text{on upper tests},\\
 M(w,w)\ge q(\xi^2-2\eta)&\text{on lower tests}.
 \end{array}                                                       \tag{3}
$$
The last line subtracts the protected orthogonal direction from the trace. These are conditions on all relevant tested vectors before the ambient change, so a shift of the extremizing direction costs nothing.

## Completing the contradiction

As a function of the threshold, $\Lambda$ is bounded and nondecreasing. At almost every threshold there are arbitrarily small $d'>0$ with $\Lambda(\alpha+d')\le\Lambda+B d'$ for a finite $B$, as in the normal chord proof. Use competitors at $\alpha+d'$ with $\Lambda_j\le\Lambda+B d'+o(d')$. Let $K\ge1$ bound the terminal half-chord divided by $D$. Put $C_0\ge2$ above the gradient norm of $z\varphi$, $a_0=1/(64C_0)$. Choose $\eta$ with
$$
                  (20+32 B K)\eta<a_0/4.
$$
Choose the Hessian allowance to preserve every chord originally at most $1/(R+\rho/2)$ under the spatial change, then $q$ as in (3), and set
$$
                    h^2=d'/(8K\eta q).
$$
Take $\gamma$ so small that each of the three heat losses is at most $\eta qh^2$. This order of choices is valid since the angular tolerance in the spatial construction is imposed after $q$, and holds eventually for every fixed $\gamma>0$.

Apply to the heated images the spatial map
$$
 (1+4\eta q h^2\beta(t))
              [z+D_t(z)-a_0 qh^2\varphi(t,z)z],
$$
where $\beta=0$ at pose excess up to $(\theta-1)/4$, rising to one by $(\theta-1)/2$. When $\beta<1$ only a dilation acts and both speeds have strict slack from the original area and upper bounds. Where $\beta=1$ the relative squared-speed change on each unit image direction $w$, divided by $h^2$, is
$$
             M(w,w)-2a_0 q\langle w,d(\varphi z)w\rangle+8\eta q+o(1).
$$
At upper tests this is at most $(9\eta-2a_0)q+o(1)$. At lower tests it is at least $6\eta q+o(1)$, using $\xi=1$ on $\operatorname{supp}\varphi$ and $2a_0 C_0=1/32$. On the area tests the trace is at least $15\eta q+o(1)$ by (3). The resulting speed increase at lower tests and area increase at area tests pay their heat losses strictly. At upper tests the speed decrease pays both heat and $Bd'=8BK\eta qh^2$ with strict room below $\Lambda$. All other vectors and area values have order $h$ slack against order $h^2$ changes. The new lower speed is strictly above $1/\theta$ everywhere.

As in the protected construction, both endpoints and neighborhoods of every originally dangerous chord are unchanged before the final expansion. The other chords are covered by the Hessian allowance, and dilation only helps. The initial sphere stays fixed. The terminal axis labels are unchanged by the heat and $D_t$ and only reduced by the local contraction. The final dilation costs at most $4KD\eta qh^2=Dd'/2$, keeping the chord constraint strict at $\alpha$. Fixed-initial polynomial approximation retains area, reach, (1), the chord constraint and the strict new upper bound below $\Lambda$. This contradicts the infimum and proves (2).

This argument separates the upper speed from an area minimum in a class with a lower speed constraint. It does not exclude a normal chord contact, establish a limiting curvature sign at a point of positive excess, or preclude the lower speed constraint at that point.

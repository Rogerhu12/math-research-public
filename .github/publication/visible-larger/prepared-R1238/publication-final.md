# R1238. A nonaxisymmetric static isometric sphere with rotational metric needs infinitely many angular frequencies in its second fundamental form

Let a closed material two-sphere have a rotational metric $g=ds^2+r(s)^2dq^2$, with $q$ of period $2\pi$, $0<s<d$ and two genuine poles at $s=0,d$. Thus $r$ is positive on the open interval and tends to zero at both ends. Assume $r$ is $C^2$ in the open interval; piecewise $C^2$ with matching first derivative and locally bounded second derivative also suffices. Let $F$ be a $C^2$ isometric immersion on the **whole** sphere, in regular charts at its two poles. Fix a continuous orientation of its normal. In the meridian and parallel orthonormal frame write its second form as
$$
 S=\begin{pmatrix}a&b\\b&c\end{pmatrix}.
$$
If all three entries are trigonometric polynomials in $q$ of degree at most one common finite $N$ on the entire open interval, then all three are independent of $q$. Every material angular shift acts on this immersion by a Euclidean rigid motion. For a closed embedding these motions form a circle of rotations. In particular there is no nonaxisymmetric static realization with this finite angular second-form representation. The coefficients here are those of the actual unit-normal second form, not the Cartesian positions, the unnormalized normal or a numerical metric error.

## The highest harmonic on the entire meridional interval

Use complex Fourier coefficients with basis $e^{inq}$. The actual equations on the open annulus, with $t=r_s/r$, are
$$
 ac-b^2=-r_{ss}/r,\qquad c_s=b_q/r+t(a-c),\qquad
 b_s=a_q/r-2tb.                                                   \tag{1}
$$
For example the only connection terms in the orthonormal frame are $\nabla_{e_q} e_q=-t e_s$ and $\nabla_{e_q} e_s=t e_q$. The Codazzi equations in (1) hold distributionally for a $C^2$ immersion. In coordinates one obtains the difference of the distributional third derivatives of $F$ by commuting derivatives of its continuous second derivatives. Testing against the $C^1$ normal times a smooth compact test and integrating by parts once is legitimate. The terms differentiating the normal give the usual Christoffel terms by the Weingarten and Gauss formulas, whose coefficients are continuous. Equivalently one can approximate $F$ in $C^2$ by smooth immersions on smaller coordinate charts and pass to the limit in distributional Codazzi. Gauss can likewise be obtained as the weak Gauss equation by the moving-frame equations with continuous connection, since the quadratic terms converge locally uniformly. Its right side is angularly constant, including in the piecewise case. The frame need not extend continuously to either pole: each of its vectors has unit length, and the norm of the true second form is bounded by continuity on the compact sphere. In particular every individual Fourier coefficient is bounded at both ends.

Suppose some positive frequency occurs. Take the largest such integer $n$ among all three fields over the full meridian and denote its three coefficients by $A,B,C$. The fields are real, so considering positive $n$ suffices. The $2n$ coefficient of Gauss and the $n$ coefficients of Codazzi give
$$
 AC=B^2,\qquad C'=inB/r+t(A-C),\qquad B'=inA/r-2tB.                \tag{2}
$$
Only the two top frequencies can sum to $2n$. The entries $A,B,C$ are continuous, and the two right sides are continuous on each compact interior interval. Thus $B,C$ are actually $C^1$ there by (2); no derivative of $A$ is assumed.

On a connected component of $\{B\ne0\}$ the algebraic equation shows both $A,C$ are nonzero. Set $p=B/C$, so $A=p^2 C$. Direct differentiation in (2) cancels both terms containing $in$ and gives $p'=-tp(1+p^2)$. With $w=1/p$, integration of $(1+w^2)'=2t(1+w^2)$ gives
$$
 w^2=\gamma r^2-1,\qquad
 \big(\log|r^2B|\big)'=\operatorname{Re}\frac{in}{r w}
                  =\frac{n\,\operatorname{Im}w}{r|w|^2} .          \tag{3}
$$
The constant $\gamma$ is complex and may differ on different components. This integration includes $1+w^2=0$. If $\operatorname{Im}\gamma\ne0$, $w^2$ is nowhere real on that component, so the continuous $\operatorname{Im}w$ cannot change sign. If $\gamma$ is real, $w^2$ is real, nonzero and of fixed sign throughout the component. Then $w$ is either everywhere real, or purely imaginary with fixed sign of its imaginary part. In all cases $r^2|B|$ is monotone (possibly constant) on the whole component, regardless of turns in $r$ or changes in Gauss curvature.

At each interior endpoint of the component $B$ vanishes by continuity. At an endpoint that is a material pole, boundedness of the true second form and $r\to0$ again give $r^2|B|\to0$. A positive monotone function on an interval cannot have both endpoint limits zero. Thus there is no such component. Now $B\equiv0$; the second Codazzi row in (2) forces $A=0$ since $n>0$, and the first gives $(rC)'=0$. Boundedness at a pole forces $C=0$. This contradicts the choice of $n$ and proves the assertion for all three entries.

## Angular shifts and the scope for closed designs

For any shift $q\mapsto q+\alpha$ the first and second forms now agree pointwise with their old values in the same labels and oriented frame. Match the position, the two unit tangents and the oriented normal at a regular point by a proper rigid motion. Along any piecewise smooth path the frame and position then solve identical linear Gauss–Weingarten equations with continuous coefficients, hence coincide. Connectedness propagates the agreement over the annulus and continuity extends it to the two poles. Matching a single oriented frame makes the rigid motion unique. The resulting continuous family is a homomorphism from the angular circle into the Euclidean group. It fixes a common point by averaging the orbit of any point over the compact group, so after translation it is a connected compact subgroup of $SO(3)$ parametrized by a circle. It is nontrivial since $|F_q|=r>0$. Consequently it consists of rotations about a fixed axis; for an embedding the material action is faithful.

Applied to the unmarked rotational static bodies in R1234–R1236, any member with an actual noncircular geodesic rim must have nonzero angular second-form coefficients of arbitrarily high order somewhere on the sphere. The theorem requires a uniform global cutoff and allows the locations of those coefficients to vary. It neither asserts that every parallel has infinite angular spectrum nor supplies a lower bound on the size of any omitted coefficient. After the four marks are installed the metric on the marked disk is no longer rotational, so this argument is about the underlying unmarked static design. There is a further exact consequence for Cartesian positions. If $F$ itself has one globally bounded Fourier degree in the same material $q$ and satisfies the stated rotational metric exactly, then $|F_s\times F_q|=r(s)$ is independent of $q$. Its normalized normal and its second-form coefficients therefore also have finite angular degree. Such a Cartesian field cannot give the nonaxisymmetric exact static body. A finite Fourier approximation with a nonzero metric error generally has an angle-dependent normalization, and its second form can have infinite Fourier spectrum. A finite numerical parameter list also need not have finite Fourier degree in the given material coordinates. Refining approximations to a full infinite-spectrum solution remains possible.

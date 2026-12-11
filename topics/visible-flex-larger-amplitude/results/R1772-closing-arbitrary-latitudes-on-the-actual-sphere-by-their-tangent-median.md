# Closing arbitrary latitudes on the actual sphere by their tangent median

**Status: proved within the stated scope.** The true angular metric of the R1768 sphere can be realized with unrestricted spatial latitude curves and independent three-dimensional centers. A weighted Euclidean geometric median enforces exact closure while preserving the prescribed tangential speed. An explicit macroscopic endpoint path has a nonplanar equator at half time. The common meridional and mixed Gram components and the quantitative reach of the intervening surfaces remain open.

## Exact closure

Let $v(q)=\sqrt{g_{qq}}>0$ be the prescribed speed on an open material latitude, and let $U(q)\in S^2$ be a nonconstant real-analytic raw direction. Write $\langle\cdot\rangle$ for the angular mean. The function $\Phi(c)=\langle v|U-c|\rangle$ is coercive and strictly convex: equality in convexity between distinct centers would force the support of the weighted directions onto their common line. A connected nonconstant curve on the unit sphere is not contained in a line. The minimizer lies in the closed unit ball by projection. At a boundary point $c$ the raw measure has no atom there, and the derivative toward the origin is
$\langle v (c-U)\cdot(-c)/|c-U|\rangle<0$, by dominated convergence and the unit lengths. The unique minimizer is therefore interior.

Put $d=(U-c)/|U-c|$ and $A=(I-dd^T)/|U-c|$. Stationarity says $\langle vd\rangle=0$, and $M=\langle vA\rangle$ is positive definite by the same noncollinearity. The median varies smoothly (analytically for analytic data) by the implicit function theorem. Let $\mathcal I$ be the zero-mean periodic primitive, acting after deletion of the mean when appropriate. For any center curve $C$ the physical position

$$
 F=C+\mathcal I(vd)
$$

has $|F_q|^2=g_{qq}$ and closes along the entire material period, without a projection-axis, half-turn or equatorial-plane condition. Every regular closed spatial curve of speed $v$ is obtained by taking its own unit tangent as $U$, for which $c=0$. For that converse the stationarity and strict convexity are valid even if a smooth tangent has constant subarcs.

A useful quantitative estimate uses $w=v/\langle v\rangle$, $\mu=\langle wU\rangle$ and
$m=\inf_{|z|=1}\langle w|z\times(U-\mu)|^2\rangle>0$. For any interior $b$, the normalized median Hessian in direction $z$ is bounded below by $m/(1+|b|)^3$, since the centered variance minimizes the mean squared cross product over translations. Thus an approximate center in $|b|\le R<1$, with the exact center also in that ball, has center error at most $(1+R)^3|\langle w(U-b)/|U-b|\rangle|/m$. Its corresponding direction error is at most this quantity divided by $1-R$.

Differentiating in the meridional variable gives

$$
 c_x=M^{-1}\langle v_x d+vA U_x\rangle,\qquad
 d_x=A(U_x-c_x).
$$

The analogous parameter derivative with fixed $v$ uses $c_p=M^{-1}\langle v A U_p\rangle$. The original program differentiates these equations once more for the mixed sensitivity and differentiates the actual position primitive.

## A physical nonplanar equator

Use the explicit R1764 macro path, and let $U_0=F_q/v$ on it. At any open latitude the component of $U_0$ along the circle direction $e_q$ is positive: the raw horizontal angle relative to $e_q$ has magnitude at most $\arctan(.498)$ and the horizontal speed is positive. Add $\beta\,\sin(\pi t)e^{-x^2}\cos(3q)e_z$ to $U_0$, with any fixed nonzero finite $\beta$, then normalize and take the median closure above. These raw directions are nonvanishing and nonconstant since their components along $e_q$ remain strictly positive for all $q$. At the two endpoints the new field is the original normalized true tangent with median zero, so the complete original endpoint maps and all their material marks are preserved, with the original center functions.

At half time on the equator the raw direction is proportional to $e_q+\beta\cos(3q)e_z$. It is antiperiodic and $v$ is $\pi$-periodic, hence the median is zero there. A normal to a plane containing the spatial equator would have to annihilate every one of these directions. Independence of $\sin q,\cos q,\cos(3q)$ then forces that normal to vanish. The horizontal projection has positive speed and tangent angle $q+\pi/2$, so this particular spatial waist is embedded. No mutual separation of all different latitudes follows from that fact.

At either pole use the R1768 radius $\rho=e^{-B|x|}$. The added raw field vanishes faster than every power of $\rho$, with its differentiated orders. More generally the variations used here may be $O(\rho^2)$ with the corresponding differentiated bounds through order two. Divide the median weights by their mean before taking the polar limit. The reference tangent and the normalized weights tend to a rotating great circle and the constant one, with limiting median Hessian having eigenvalues $1/2,1/2,1$. The center and tangent changes are $O(\rho^2)$ with the differentiated orders, by smooth dependence and the actual zero reference center. The change in the position primitive is $O(\rho^3)$ including its angular derivatives, and its first two Cartesian polar derivatives tend to zero at the pole. A separately added material center depending smoothly on $\tanh(Bx)$ has a constant plus smooth radial quadratic expansion. It can change the pole position and radial second jet. Together with the base expansions this gives one strongly spatially $C^2$ path of closed maps. The median does not supply the other two Gram entries.

## The selected physical inputs

Four numerical experiments freeze all seven R1768 physical parameters separately in their original words. The new directions use both signed hemispheres, odd and even material modes, space-dependent horizontal and vertical tilt, and all three latitude-center coordinates. The actual center and tangent derivatives enter a joint fit at eleven times, followed by sixteen independent spatial position checks per word. The known endpoint positions reproduce within $1.8\cdot10^{-15}$ on the calibration mesh. The relative physical Gram sensitivity errors are below $2.0\cdot10^{-10}$ on the four tested nonrigid control directions. The protection sensitivity at the calibration point was zero in these words and is not a nonzero calibration.

All four fits missed one ppm. On the fine reflected-parent word 2, half-time physical errors were approximately $0.00324138,0.00280179,4.36\cdot10^{-14}$. The least-squares distance of the actual fitted waist to a plane, measured as an RMS, was only $0.0000335$. The other three half-time plane errors were between $0.0000378$ and $0.0000710$. Thus allowing a nonplanar direction in the numerical source did not hold its intended amplitude against the free corrections. This motivates prescribing the actual spatial equator and its transverse binormal when solving the next annulus. The full inputs and original returns are identified in the accompanying note.

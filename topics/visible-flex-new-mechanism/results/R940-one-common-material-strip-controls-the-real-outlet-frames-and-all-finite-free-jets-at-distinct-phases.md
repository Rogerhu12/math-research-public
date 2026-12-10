# One additional material strip controls the outlet frames and all finite free jets at independently chosen phases

**Proved locally, for arbitrary finite orders and finite selections.** Use a changing hard sector of the [complete moving exterior collars on one U sphere](R940-a-closed-thick-initial-U-sphere-carries-exact-moving-exterior-collars-on-all-four-sides-of-both-unchanged-disks.md). Near a suitable endpoint of a curved analytic piece there is a marked interval on the flat outlet with the following property. Select finitely many distinct transverse labels in it and finitely many distinct phases. At their Cartesian product one can prescribe, independently in a neighborhood of the attained data,

* the world position and oriented unit frame;
* the signed mixed and transverse coefficients $M,N$ of the second form and their transverse derivatives through any fixed finite order.

Here $N\ne0$ and the outlet is Euclidean in the same material coordinates, so $L=M^2/N$ is not another datum. All these prescriptions are made by changing **one** metric on a further short strip, independent of phase, with the incoming motion unchanged. The changed motion exists on that strip at **all** phases, not just the selected ones. The metric design and its entire initial sphere may depend on the prescriptions. This is not a uniform right inverse as the number of conditions increases.

## Why different phases can be distinguished

Write $j=M/N$ on the outgoing flat portion; its negative is the slope of the actual ruling. In the [cubic transfer formula](R940-an-exact-weighted-transfer-carries-the-whole-clipped-rim-to-a-flat-material-exit-with-nonparallel-rulings.md), at a simple transverse mask zero with $a=h_w\ne0$ use $v=w-w_*$. With the positive pulse multiplier fixed, the coefficient of $\delta^3$ in $j$ is
$$
 c\,v^5 (m^{-2}-h(w_*)^2)^2+O(v^6),\qquad c>0
$$
because $c_*^2/n_*^2$ there is a positive constant times $\nu_0(w_*)^{-4}$. The remainder estimates also hold after one phase derivative: the analytic majorants hold on a neighborhood of the compact phase interval. For the right side $m^{-2}=(\lambda^{-2}-P_*^2)^{-1}$ has strictly positive derivative, and for the interchanged side $m^{-2}=(\lambda^2-Q_*^2)^{-1}$ has strictly negative derivative. The other factor $m^{-2}-h(w_*)^2$ is uniformly positive. Choose a sufficiently close interior label first, then a sufficiently small fixed $\delta$. Thus $j$ and its phase derivative are nonzero on a closed subinterval of positive length for all phases. This persists on a short additional portion of the [regular straight-ruling continuation](R940-the-exact-nonparallel-outlet-fits-the-whole-helical-return-with-both-ordered-ball-tests-and-both-displacements.md). In particular any distinct phases give **different nonzero** values of $j$ at the same material label.

## A real common-metric perturbation, with no free end poses

Use longitudinal coordinate $s\in[0,b]$ on a sufficiently short part of that flat continuation and transverse label $w$ on the entire analytic piece. The new metric is $ds^2+r^2dw^2$ with
$$
 r=1+p(w)s^3(b-s)^3 P(s,w),\qquad p=a^4d^4,
$$
where $P$ is a real polynomial, small in the finite collection of directions used below. We take a piece chosen with $a\ne0$ near the marked interval and $p>0$ there. At $s=0,b$ the value and first two derivatives of $r$ are those of the flat continuation. In the earlier weighted equations use the same incoming $\mu,\nu$, with $-r_{ss}/p$ interpreted by the polynomial factorization instead of the old pulse forcing. The regular analytic system with $L=a^3d^4(-r_{ss}/(pr)+\mu^2)/\nu$ has no division by a vanishing curvature. It supplies the changed position field by integrating the frame from the unchanged input. The one-sided solutions still agree in two jets at each transverse mask endpoint since the added coefficients there vanish. On a shorter strip if necessary, $\nu$ stays positive for the entire compact phase range. Width can be chosen before selecting the finite polynomial directions: the unperturbed analytic data have a common complex neighborhood, the polynomial perturbations and their required derivatives can all be made small there by reducing coefficients. Equivalently use the uniform normal-form majorant in the transfer proof. Past $s=b$ use the actual changed flat continuation, not the unperturbed field. Its inverse-label, interface and initial-sphere loss estimates are open under sufficiently small changes by the same formulas. The new strip can be placed strictly before the outer initial-only cutoff.

## The two-component response at a flat base

Differentiate at $P=0$, with $R=\dot r$. In the unperturbed orthonormal frame write
$$
 \dot Y=\alpha e_1+\beta e_2+\gamma\mathcal N,\qquad U=(\alpha,\beta)^T .
$$
On the marked neighborhood $N$ is bounded away from zero. The three metric equations are
$$
 \alpha_s=L\gamma,\qquad \beta_s=-\alpha_w+2M\gamma,
 \qquad \gamma=(\beta_w-R)/N .
$$
Since $LN=M^2$ on the base, the result is the inhomogeneous linear evolution
$$
 U_s=A U_w+vR,\quad U(0,w)=0,\qquad
 A=\begin{pmatrix}0&j^2\\-1&2j\end{pmatrix},\qquad
 v=\binom{-j^2}{-2j}.
$$
In particular
$$
 (A-jI)^2=0,\qquad \det(v,Av)=-j^4 .
$$
Thus one scalar metric input has two independent response directions even though there is just one characteristic speed per phase. The determinant would vanish on the original cylindrical outlet.

## Independent transverse Taylor data

We show that the outputs $\partial_w^d U_i(b,w_l)$, for $0\le d\le D$, for every selected phase $i$ and label $w_l$, have full joint linear rank. Let rows $c_{lid}$ annihilate the outputs of all polynomial inputs. Use $P(s,w)=q(s)g(w)$, with $q,g$ arbitrary polynomials.

Write $E_i(b,s)$ for evolution under the homogeneous equation on analytic data near the marked labels, and $\mathcal L_i(s)=A_i(s,w)\partial_w$. Only short times are needed. The same analytic normalization as above gives $E_i$ on smaller transverse neighborhoods, also analytic near coincident times. For the linear equation the width can be taken independent of polynomial degree: normalize the initial analytic function by its sup on a fixed larger neighborhood and use linearity. Variation of constants follows by differentiating its integral and uniqueness. Hence for each $g$ the function
$$
 \sum_{l,i,d} c_{lid}\,\partial_w^d
 \left(E_i(b,s)[v_i(s,\cdot)p(\cdot)g(\cdot)]\right)(w_l)
$$
has zero integral against every $s^3(b-s)^3q(s)$. By polynomial density and continuity it vanishes identically, including up to $s=b$.

Take the $k$-th derivative there. From $\partial_s E_i(b,s)=-E_i(b,s)\mathcal L_i(s)$, the principal term acting on $g$ at derivative order $k+d$ is
$$
 (-1)^k A_i(b,w_l)^k v_i(b,w_l)p(w_l)g^{(k+d)}(w_l).
$$
Every derivative of a coefficient or of $v_i,p$ in that computation lowers the order on $g$. The identity for $E_i$ follows by differentiating the homogeneous evolution composition at the intermediate time; alternatively this highest coefficient follows directly by formal time differentiation of the homogeneous equation at coincident times.

Select one $l$ and prescribe the finite Taylor data of $g$ through order $k+D$ at all selected labels by polynomial Hermite interpolation. Set every entry zero except order $k+D$ at the chosen label, where the value is one. Since $p(w_l)>0$, this yields
$$
 \sum_i c_{liD} A_i^k v_i=0
 \quad\text{for every }k\ge0 .
$$
Here the matrices are evaluated at this one label on the actual outlet. For any polynomial $H$,
$$
 H(A_i)v_i=H(j_i)v_i+H'(j_i)(A_i-j_i I)v_i.
$$
The distinct speeds permit independent choices of these value-and-derivative pairs by another real Hermite interpolation. The two vectors in each pair are independent by the determinant above. Thus every $c_{liD}$ is zero. Descending in $D$ proves the assertion. This is an ordinary finite-dimensional range argument: a finite selection of polynomial inputs already spans all the requested outputs.

## Genuine position, orientation and curvature data

At the exit $R=R_s=0$. Position variations are determined by $(\alpha,\beta,\beta_w/N)$. After these three numbers are fixed, the component $\dot e_2\cdot e_1=\alpha_w-M\gamma$ fixes one frame angle. The other two angles are
$$
 \dot e_2\cdot\mathcal N=\gamma_w+M\alpha+N\beta,\qquad
 \dot e_1\cdot\mathcal N=\gamma_s+L\alpha+M\beta .
$$
In the first the free highest term is $\beta_{ww}/N$; in the second it is $(-\alpha_{ww}+2j\beta_{ww})/N$. They are independent. This uses the actual unit frame: the outlet metric stays exactly Euclidean for finite controls.

Differentiating the last two normal frame components once in $w$ gives the top derivatives of $\dot N,\dot M$ respectively. Terms from varying the normal or differentiating the unperturbed frame involve only lower orders. For each further order $d\ge0$, the leading pair in $(\partial_w^d\dot N,\partial_w^d\dot M)$ is
$$
 \frac1N\big(\partial_w^{d+3}\beta,\,
          -\partial_w^{d+3}\alpha+2j\partial_w^{d+3}\beta\big).
$$
This triangular system is invertible at every selected label and phase. The preceding linear result with sufficiently large $D$ now proves surjectivity onto the actual data in the statement. Use a nonsingular finite minor and ordinary local coordinates on the oriented frame group. Analytic dependence of the weighted solution and the finite-dimensional inverse function theorem give the asserted **exact** local prescriptions, not merely infinitesimal ones.

In particular one may keep any finite list of marked outlet poses and curvature jets at the initial phase fixed while independently changing a finite list at other phases. The whole initial surface and metric away from those marked jets may change. This distinction is essential: no control on the size of the neighborhoods as marks or phase meshes are refined, and no joining of the full complementary surface, has been established.

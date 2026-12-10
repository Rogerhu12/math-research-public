# Whole-window density for the actual negative strip: the two analytic propagation fronts are jointly elliptic

**Proved for the linear response.** In the [negative-curvature strip](R940-two-actual-negative-curvature-characteristic-families-control-entire-phase-functions-at-finitely-many-stations.md), choose a sufficiently small compact interval $J$ of regular material labels and the **whole** closed phase interval $I=[.02,1]$. At the same receiving time $b$ as there, the tangential pairs $U(b,w,\lambda)$ from one scalar metric input are dense in $C^k(J\times I;\mathbb R^2)$ for each finite integer $k\ge0$. This includes directions coming from actual common-metric collar families. Here $C^k$ denotes the ordinary joint norm on the closed rectangle. There is no claim of a bounded inverse on this rectangle. In particular this is not a passage to a limit in the finitely many station estimates.

We give the propagation kernel argument because a scalar analytic ray injectivity statement for a single weight does not by itself prove the vector assertion. We use the local analytic Fourier integral calculus, in particular analytic composition, reduction on the diagonal, elliptic inversion and analytic wave front transport as in [A. Deleporte, *The Szegő kernel in analytic regularity and analytic Fourier Integral Operators*, 2023, §§3–4, Theorem 4.10 and Propositions 4.14, 4.16, 4.24–4.25](https://arxiv.org/abs/2306.15382). For the analytic conormal continuation theorem and its use with a Bolker projection see [M. Mazzucchelli, M. Salo and L. Tzou, *A general support theorem for analytic double fibration transforms*, 2023, §6, Theorem 6.1](https://arxiv.org/abs/2306.05906), citing Hörmander, Theorem 8.5.6′. All microlocal arguments below are in the **real analytic** category, not just modulo smooth errors.

## Reduction to zero observations on both sides of the receiving slice

On a neighborhood of $J\times I$ and $s=b$ the system
$$
 U_s=A U_w+C U+vR
$$
has analytic coefficients. Its two speeds $c_i$ have disjoint ranges at each $w$, and their phase derivatives are bounded away from zero. Write $S A S^{-1}=\operatorname{diag}(c_i)$ with analytic $S$ and $v^*=Sv$. Both entries of $v^*$ are nonzero. All these properties hold with a small open extension of the compact phase interval. Choose a transverse neighborhood larger than $J$ and restrict to short times so all domains of dependence stay inside it. We can use arbitrary smooth scalar $R$ with compact support in this neighborhood just before $b$. For these directions local hyperbolic evolution suffices. Approximation by the polynomial weighted inputs of the earlier result in a sufficiently high finite norm gives the same closure for the derivatives of actual metric families: integrate the diagonal equations along their characteristics and differentiate in both $w,\lambda$ on the enlarged compact chart. For the cutoff polynomial approximation take the fixed short longitudinal endpoints outside the support, as in that result. The polynomial approximants need not have compact transverse support outside this chart.

A continuous annihilator on $C^k$ gives a vector distribution $\mu$ of finite order on the open extended $(w,\lambda)$ chart supported in $J\times I$. This follows by extending the functional on the finite list of partial derivatives to continuous functions and using finite measures, then differentiating the measures. The distribution determines the original functional since polynomials are dense in the joint norm.

Write $E_\lambda(b,s)$ for homogeneous evolution from slice $s$ to $b$. Duality with the metric inputs implies
$$
 \langle T_s\mu,\phi\rangle
 =\left\langle\mu(w,\lambda),
             \big(E_\lambda(b,s)[v(s,\cdot,\lambda)\phi]\big)(w)\right\rangle=0
$$
for all smooth transverse $\phi$ and $s<b$ close to $b$. The distribution is supported in a fixed compact transverse set strictly inside the observation chart by finite propagation. The same zero holds in an open time interval **across** $b$. Indeed test first on each polynomial $\phi(z)$. The pairing is analytic through $b$ by analytic local evolution, including dependence on the starting time and the phase. The width is common to the polynomials: on a fixed complex neighborhood normalize each by its sup and use linearity and the analytic normal-form majorant. Hence all polynomial tests vanish across $b$. A compactly supported distribution vanishing on all polynomials is zero, by its entire Fourier transform or finite-norm polynomial density. This step prevents introducing an artificial end-of-time conormal.

## The two fronts, including their analytic lower-order tails

Let $X_i(s;w,\lambda)$ be the solution of $X_i'=-c_i(s,X_i,\lambda)$ with $X_i(b)=w$. Near the coincident slice the kernel mapping the two-component distribution to the scalar observation at $(s,z)$ has two direct terms
$$
 a_i(s,w,\lambda)\,\delta\big(z-X_i(s;w,\lambda)\big).
$$
The analytic row $a_i$ at $s=b$ is $v_i^*(b,w,\lambda)$ times row $i$ of $S^{-T}$ if the distribution is paired as a column with $U$. Indeed the direct motion in $Z=SU$ is diagonal, and the final conversion to $U$ multiplies by $S^{-1}$. The diagonal zero-order terms only give scalar nonzero analytic transport factors. At the coincident slice the two rows are independent.

The remainder is a signed difference of the two Heaviside fronts multiplied by an analytic row near $s=b,z=w$. In particular it is one conormal order lower on each branch, even at the intersection of the fronts. Here are details. After including the diagonal zero-order terms in the scalar transports, iterate the off-diagonal terms by Duhamel. A path with $n\ge1$ switches has $n+1$ alternating legs, $r_+$ and $r_-$ legs of the two types, both counts positive. Distribute the total signed times $u,v$ of the two types among their legs by independent unit simplices. Then $u+v=b-s$; the ordered-time measure at fixed sum is
$$
 u^{r_+-1}v^{r_--1}\,du\,d\sigma_+\,d\sigma_- ,
$$
using the ordinary coordinate simplex measures and oriented integration from $0$ to $b-s$. This identity follows by scaling each simplex in the original signed durations; negative total time has the sign of the $n$ oriented time integrals. The reached coordinate is analytic with
$$
 z=w+c_+^0u+c_-^0v+O((|u|+|v|)^2),
$$
where superscript zero denotes the receiving point. The coordinate change $(u,v)\mapsto(b-s,z-w)$ has nonzero Jacobian at the origin, uniformly in the simplex parameters. Its two boundary values at fixed sum are the unswitched characteristics, independent of the leg subdivision. The oriented $u$ integral changes to an oriented integral between those two fronts, with an analytic density even at zero total time.

For uniform analyticity of the sum, work on a fixed smaller complex coefficient chart. The sum of absolute durations of the legs is at most $|u|+|v|$ for real simplex parameters even when $u,v$ are complex. The composed flows stay in the chart for small enough totals, with uniform bounds and uniform quadratic Taylor remainders by Cauchy estimates. Consequently the inverse coordinate charts above have a common neighborhood by the uniform linear inverse bound and the quadratic remainder bound with its first derivatives. Transport factors and the product of switch coefficients are bounded by $C^{n+1}$. The simplex volumes give the denominator $(r_+-1)!(r_--1)!$ after the change of variable. The analytic densities thus sum normally there. This proves the claimed analytic form without dividing by $b-s$ at the coincident slice.

## Recovering both components at the supporting conormal

For each branch use the real analytic phase $\theta(z-X_i(s;w,\lambda))$ with $\theta\ne0$. The delta has constant nonzero scalar symbol; the Heaviside term has one lower degree from the factor $1/(i\theta)$, with low-frequency terms analytic locally. There is a sum of two individual conormals, not their product. At $s=b$ the input covector $(\theta,0)$ on $(w,\lambda)$ maps to the output covector
$$
 (\theta c_i^0,\theta)\quad\hbox{on }(s,z),\qquad z=w.
$$
Indeed $X_i(b)=w$, $\partial_\lambda X_i(b)=0$, $\partial_s\partial_\lambda X_i(b)=-\partial_\lambda c_i^0\ne0$. These identities give a local canonical graph: at fixed input point the derivatives in $(s,\theta)$ of the input covector $\theta(\partial_w X_i,\partial_\lambda X_i)$ are independent. On the output side the observed $z$ fixes $w$, and the quotient of observed covectors fixes **both** the branch and $\lambda$ because the speed ranges do not overlap and each speed is strictly monotone. There are no other preimages in the support, also locally after shrinking conic neighborhoods by compactness.

Use the analytic graph calculus separately at the two different output covectors. More explicitly, pull each scalar observation back by the inverse analytic graph operator there and normalize its nonzero scalar principal factor. This gives two rows of analytic pseudodifferential operators on the input chart, with principal rows $a_+,a_-$ up to nonzero scalar factors. One can equivalently compose with the transpose conjugate of an elliptic scalar graph kernel on that branch and elliptically normalize its order. The graph composition is transverse, its diagonal symbol the product of the two symbols with a nonzero density factor. Terms one order lower remain lower; the other front cannot contribute at this observed covector. These are statements on localized analytic microfunctions, so no nonanalytic physical cutoff is applied at the point under test. The local matrix is elliptic by independence of the two rows. Scalar analytic elliptic inversion suffices here: pivot at a nonzero entry, eliminate the other first-column entry, then invert the scalar Schur complement whose symbol is the determinant divided by the pivot. Thus $T\mu=0$ through $b$ implies
$$
 (w,\lambda;\theta,0)\notin {\rm WF}_a(\mu),\qquad \theta\ne0
$$
at every point of the support.

If $\mu\ne0$, at any point of its support with maximal $w$ at least one component has that point in its support. The real analytic hypersurface $w=\max_{\operatorname{supp}\mu} w$ has the distribution on just one side. Microlocal analytic continuation across this hypersurface, since its nonzero conormals have just been excluded, gives vanishing near the point, a contradiction. This includes points on the phase endpoints because the chart was extended and the distributions taken on an open set. Therefore the annihilator vanishes, proving density.

The conclusion controls two functions on an actual two-dimensional window of labels and phases. Higher output data *on a continuum of labels* must obey the spatial differential identities; they cannot be prescribed independently of these functions. This proof supplies neither a uniform norm on the controls nor exact nonlinear continuation, nor a solution on the remaining polar or connecting material.

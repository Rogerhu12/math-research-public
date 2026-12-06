# Passing from retained sites to a continuum of hard patches

The [implicit skin](R940-prescribed-interior-and-exterior-ball-centers-give-an-explicit-skin-with-exact-hard-contact-and-a-variance-price-for-every-free-normal.md) assigns a continuous three-dimensional body to a compact nonempty collection of weighted sites. A finite set of hard-contact samples leaves gaps in a curved analytical patch. The following criterion quantifies the cost of filling those gaps and describes what still must be checked on an actual input.

Let \(A_f\subset A_c\) be compact weighted-site sets. The original subset is finite and every new site in \(A_c\setminus A_f\) carries the same hard weight \(R\). For \(a\) in that difference choose a distribution on retained sites **also of weight \(R\)**, with
\[
 |\mathbb E(a_j-a)|\le e,\qquad \mathbb E|a_j-a|^2\le d^2.
\]
Retained sites of any weight use their original atom. Write \(D_A=\operatorname{diam}\{a:(a,w)\in A_c\}\), \(w_*=\max_{A_c}w\), and
\[
  \epsilon=\min\{D_A+2w_*,\sqrt{2R^2+2w_*^2}\}\,e+(d^2+e^2)/2.
\]
Use the unnormalized objective
\[
 F_A(x)=\min\{|x-c|^2+\tfrac12(\mathbb E|a|^2-|c|^2)-\mathbb E w^2:\ c=\mathbb E a\}.
\]
The minimizing mean \(c_A\) is unique, \(\nabla F_A=2(x-c_A)\), and \(\operatorname{Lip}\nabla F_A\le2\).

At an arbitrary \(x\) with \(F_c(x)\le0\) take an optimal continuous distribution. At most finitely many sites are needed by finite-dimensional convexity of the weighted lift. Replace each new atom with its retained distribution. If \(\delta=a_j-a\), the exact objective increment is
\[
 \mathbb E[(a+c_c-2x)\cdot \delta]+\tfrac12\mathbb E|\delta|^2
     +\tfrac12|\mathbb E\delta|^2.
\]
If retained squared weights differ from the hard squared weight by at most \\(\\zeta\\), add \\(\\zeta\\) to this upper bound. If the available bound is instead for the conditional *variance* \\(v^2\\) of the two interpolation endpoints, then \\(d^2\\le v^2+e^2\\), so the quadratic increment is bounded by \\(v^2/2+e^2\\).

The linear term uses the conditional mean at each \(a\). At an active new site the power identity below gives \(|a+c_c-2x|^2=2R^2+2|x-c_c|^2+2F_c(x)\le2R^2+2w_*^2\). Since \(|x-c_c|\le w_*\), this gives
\[
 0\le F_f(x)-F_c(x)\le\epsilon.
\]
Globally the difference is nonnegative and has gradient Lipschitz constant at most four. Evaluating its quadratic upper model at the negative one-quarter gradient step yields \(|\nabla(F_f-F_c)|^2\le8(F_f-F_c)\). Hence
\[
 |c_f(x)-c_c(x)|\le\sqrt{2\epsilon}\qquad(F_c(x)\le0).
\]

Suppose the finite calculation certifies \(|x-c_f(x)|\ge m\) **everywhere in the closed slab** \(0\le F_f(x)\le\epsilon\), and \(r=m-\sqrt{2\epsilon}>0\). Then the zero set of every \(F_t=(1-t)F_f+tF_c\) is regular and has reach at least \(r\). At its zeros, \(F_c\le0\le F_f\le\epsilon\), so \(|\nabla F_t|/2\ge r\). Taylor's inequality with \(\operatorname{Lip}\nabla F_t\le2\) gives the two ordered \(r\)-ball inequalities. All levels stay in one compact neighborhood. A uniformly regular \(C^{1,1}\) family yields an isotopy between the zero sets. For example the time-dependent locally Lipschitz vector field
\[
 -\partial_t F_t\,\nabla F_t/|\nabla F_t|^2
\]
cut off beyond a common regular neighborhood transports each zero exactly. The finite compact skin's topology can thus be transferred.

For an exact slab implementation on each mixed cell, let \(o,k\) be the weighted circumcenter and its power, \(v=2x-c_f\), \(C^2=|c_f-o|^2\in[a,b]\), and \(V^2=|v-o|^2\in[L,U]\). The two closed intervals are independent. Then \(4F_f=2k-C^2+V^2\) and \(4|x-c_f|^2=C^2+V^2\). The cell meets the slab if \(a-U\le2k\) and \(b-L\ge2k-4\epsilon\). On a nonempty cell the exact minimum of \(4|x-c_f|^2\) is
\[
 \max(a,L+2k-4\epsilon)+\max(L,a-2k).
\]
This also applies to unbounded power duals. A certificate only at \(F_f=0\) cannot supply the slab bound by itself.

Finally one must verify for every intended true contact \((p,N)\) with \(a=p-RN\in A_c\) that \(|a_j-(p+RN)|^2\ge 2w_j^2+2R^2\) for every weighted site, including the other continuous new centers. This identifies the whole analytical open patch with the zero level and fixes its true normal there; the local implicit graph theorem makes the patch an open subset of the zero surface. A protected compact subset then admits the [relative \(C^2\) smoothing](R940-a-complete-positive-reach-initial-skin-can-be-smoothed-relatively-to-its-actual-hard-open-patches-with-arbitrarily-small-geometric-loss.md). The slab bound, interpolation constants, diameter and full cross-center conditions still need actual enclosures for each design. None of them gives a common metric at different material times.

## A directed test confined to new active hard sites

There is a second option when the low normal factor in the old skin occurs far from the prescribed hard patches. Let \(F_c(x)=0\), \(c=c_c(x)\), \(v=2x-c\), and \(\rho=|x-c|\). The minimizing barycentric measure is supported on the sites minimizing power \(\pi_v(a,w)=|v-a|^2-2w^2\). This follows from a first-order variation of the barycentric weights. Averaging the common power over the measure gives
\[
 \min\pi_v=|v-c|^2+\operatorname{Var}(a)-2\mathbb E w^2=2\rho^2.
\]
If the distribution can use old sites alone, \(F_f(x)=0\) and \(c_f(x)=c\); its bound is inherited exactly.

Suppose a new active site is \(a=p-RN(p)\) in the interior of a \(C^2\) hard surface, and \(I-R\,dN\) is invertible on its tangent plane. Along the hard material sheet the weight is the constant \(R\). First-order stationarity gives
\[
 v=a\pm sN,\qquad s=\sqrt{2(R^2+\rho^2)}.
\]
At a hypothetical point with \(\rho<R\) one has \(s>2\rho\) and \(s<2R\). The outward choice \(v=a+sN\) is impossible under the true hard exterior-center inequalities. In fact, for every active \((q,w)\), subtract \(|v-q|^2=2w^2+2\rho^2\) from \(|p+RN-q|^2\ge2w^2+2R^2\), use \(p+RN-v=(2R-s)N\), and divide by \(2R-s>0\). The result is \((v-q)\cdot N\ge s\). Averaging in \(q\) contradicts \(|v-c|=2\rho\).

For the inward choice \(v=a-sN\), any available site \((q,w)\) with
\[
 |q-a|^2+2s\,N\cdot(q-a)-2(w^2-R^2)<0
\]
has strictly lower power than the supposedly active hard site. To exclude every \(\rho\le r<R\) at this \(p\), one fixed \(q\) can be checked at just \(s=\sqrt2R\) and \(s=\sqrt{2(R^2+r^2)}\). The expression is affine in \(s\). In an implementation the selected \(q\) may vary between parameter boxes. A negative interval upper bound guarantees that its single choice works throughout that box. Alternatively a negative second variation on the hard site sheet already rules out that stationarity.

The argument does not supply a full normal line at the boundary of a material patch. One may first add each complete boundary curve to the old set using the slab comparison or include the boundary tangent cones explicitly. Then add the open patch interiors. All newly active interior sites above \(\rho\le r\) are covered by the outward contradiction and the inward comparison. For a topology transfer using this second option, one may first deform through nested hard subpatches with the same tests on every intermediate boundary, or compute the final compact body's topology separately. A positive radius estimate by itself does not count boundary components. Independently, true contact and \(\operatorname{Lip}\nabla F_c\le2\) give \(|x-c_c(x)|\ge R-\operatorname{dist}(x,\text{hard})\) at every zero, so a collar of the actual hard patches needs no slab estimate.


## Keeping the topology while adding an open hard sheet

Suppose the base already contains each entire boundary curve with hard weight \(R\), has a compact regular zero surface, and the full opposing-ball inequalities hold. Keep the boundary weight fixed. Add the entire closed hard patch with weights \(\sqrt t\,R\), \(0\le t\le1\). Limiting boundary points with the smaller weight may be included as duplicate sites. For a direct regular-level homotopy, first allow the additive squared-weight parameter \(tR^2\) to range from \(-TR^2\) to zero. This is a temporary penalty in the same strongly convex minimization problem. All possible zeros for \(-T\le t\le1\) and their \(v=2x-c\) lie in a common compact set independent of \(T\), because \(|x-c|\le\max w_*\) and all means are in the same fixed compact convex hull. For \(T\) large, at every such \(v\) the new sites have higher power than a single fixed old site. The starting zero level consequently agrees with the old one and is regular. At a critical zero the minimum power must be zero. A new site at \(t<0\) has strictly positive power, so is impossible; at \(t=0\) an active new center would have \(v=a\) and is excluded by the strict backing test below.

It is enough to exclude a critical zero of the skin for every \(t\). A putative critical zero has \(v=c=x\) and minimum power zero. If an active distribution uses only base sites, the base function itself has a critical zero there. Otherwise an active new interior center \(a=p-RN\) gives \(v=a\pm sN\) with \(s=\sqrt{2t}\,R\). For the inward ray check one backing site \(q,w\) with \(|a-sN-q|^2<2w^2\) at \(s=0,\sqrt2R\). Convexity in \(s\) gives the same strict inequality throughout. For the outward ray at \(s>(2-\sqrt2)R\), subtract the common active power at \(v\) from the opposing-ball bound at \(b=p+RN\). Every active site then satisfies
\[
 (v-q)\cdot N\ge\frac{2R^2-(2R-s)^2}{2(2R-s)}>0,
\]
contradicting \(v=c\). The opposing-ball bound remains valid throughout this homotopy because the new weights only decrease from their full allowed values. For the remaining short outward range it suffices to have some base site within \(\delta\) of \(a\), with \(\delta+(2-\sqrt2)R<\sqrt2\,w\).

The functions are continuous in \(t,x\) and their gradients in space are continuous in \(t,x\) by uniqueness of the optimal barycentric mean and compactness of the lifted sets. All zero levels stay compact and have a uniform positive gradient lower bound once critical zeros have been excluded. For nearby parameters they are normal graphs over one another by continuity of the space gradients and the implicit-function theorem along normal fibers, with compactness excluding additional remote components. Hence the final boundary has the topology of the initial regular boundary. The inward critical-zero and final-radius tests can share one witness per parameter box: at \(s=0,\sqrt2R\), check \(|a-sN-q|^2<2w^2\); at \(s=\sqrt{2(R^2+r^2)}\), check \(|a-sN-q|^2<2w^2+2r^2\).

# Passing from retained sites to a continuum of hard patches

The [implicit skin](R940-prescribed-interior-and-exterior-ball-centers-give-an-explicit-skin-with-exact-hard-contact-and-a-variance-price-for-every-free-normal.md) assigns a continuous three-dimensional body to a compact nonempty collection of weighted sites. A finite set of hard-contact samples leaves gaps in a curved analytical patch. The following criterion quantifies the cost of filling those gaps and describes what still must be checked on an actual input.

Let \(A_f\subset A_c\) be compact weighted-site sets. The original subset is finite and every new site in \(A_c\setminus A_f\) carries the same hard weight \(R\). For \(a\) in that difference choose a distribution on retained sites **also of weight \(R\)**, with
\[
 |\mathbb E(a_j-a)|\le e,\qquad \mathbb E|a_j-a|^2\le d^2.
\]
Retained sites of any weight use their original atom. Write \(D_A=\operatorname{diam}\{a:(a,w)\in A_c\}\), \(w_*=\max_{A_c}w\), and
\[
  \epsilon=(D_A+2w_*)e+(d^2+e^2)/2.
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
The linear term uses the conditional mean at each \(a\). Since \(|x-c_c|\le w_*\), this gives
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
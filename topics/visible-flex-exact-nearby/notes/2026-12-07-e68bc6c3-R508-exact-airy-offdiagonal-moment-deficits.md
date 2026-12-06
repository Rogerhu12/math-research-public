# Exact off-diagonal Airy moment deficits with explicit quadratic constants

This supplements the common turning-point correction in R508. It concerns the exact linear-curvature reference on the half-line. The true non-linear radial curvature, the actual angular Sturm eigenfunctions and the middle matching still need their own already stated comparison fees. In particular this lemma does not replace a true polar cap by a tangent Airy cap.

Fix \(\kappa_1>0\). For \(\nu>0\) let \(Y_\nu\) be the positive decaying solution
\[
 Y_\nu''=\lambda_\nu tY_\nu,\qquad Y_\nu(0)=1,\qquad
 \lambda_\nu=\kappa_1\nu^2.
\]
The variational solution on finite Dirichlet intervals converges to this solution; positivity, uniqueness and decay follow from the positive one-dimensional energy. Comparison with \(\exp(-b t^{3/2})\), with \(b\) below the characteristic exponential coefficient and after a fixed positive starting time, justifies all moment integrations below. Equivalently this is the usual normalized decaying Airy solution. Its scaling is exactly
\(Y_\nu(t)=Y_{\lambda=1}(\lambda_\nu^{1/3}t)\).

Define the two symmetric mixed moments
\[
 K_A(\nu,\mu)=\int_0^\infty tY_\nu'Y_\mu'\,dt,\qquad
 K_D(\nu,\mu)=\sqrt{\lambda_\nu\lambda_\mu}
                  \int_0^\infty t^2Y_\nu Y_\mu\,dt .
\]
Then, for **every** positive pair \(\nu,\mu\),
\[
 0\le\frac3{10}-K_A(\nu,\mu)
       \le\frac3{55}\log^2(\nu/\mu),                         \tag{1}
\]
\[
 0\le\frac15-K_D(\nu,\mu)
       \le\frac1{22}\log^2(\nu/\mu).                         \tag{2}
\]
One may take the minimum with \(3/10\) or \(1/5\) on the respective right side. Thus the combined deficit has the sharper bound
\[
 0\le\frac12-K_A-K_D\le\frac1{10}\log^2(\nu/\mu).             \tag{3}
\]
There is no first-order relative-frequency deficit. The explicit constants here are smaller than the general positive-curvature Poisson comparison, because this reference has exact scaling.

## The four moments used in the proof

For one fixed \(\lambda\) put
\[
 I_p=\int_0^\infty t^pY^2\,dt,\qquad
 J_p=\int_0^\infty t^p(Y')^2\,dt.
\]
Integrating the derivative of \(tYY'\) gives
\[
 J_1+\lambda I_2=\tfrac12.
\]
The boundary value \(Y(0)=1\) is responsible for this \(1/2\); it must not be discarded. For every \(p\ge0\), integrating the derivative of
\(t^{p+1}((Y')^2-\lambda tY^2)\) gives
\[
 (p+1)J_p=(p+2)\lambda I_{p+1}.
\]
For \(p\ge2\), the derivative of \(t^pYY'\) instead gives
\[
 J_p+\lambda I_{p+1}=\frac{p(p-1)}2 I_{p-2}.
\]
The cases \(p=1\) and \(p=4\) yield the exact identities
\[
 J_1=\frac3{10},\qquad \lambda I_2=\frac15,\qquad
 \lambda^2I_5=\frac6{11},\qquad \lambda J_4=\frac{36}{55}.
                                                               \tag{4}
\]
No sampled Airy moment enters these values.

## Hilbert-space dilation curves

Set \(s=\log\nu\), and use the fixed unweighted \(L^2(0,\infty;dt)\) space:
\[
 F_s(t)=\sqrt t\,Y_\nu'(t),\qquad
 G_s(t)=\sqrt{\lambda_\nu}\,tY_\nu(t).
\]
Their squared norms, by (4), are \(3/10\) and \(1/5\) for every \(s\). Exact scaling gives
\[
 \partial_sY_\nu=\tfrac23tY_\nu',\quad
 \partial_sF_s=\tfrac23\sqrt t\,(Y_\nu'+tY_\nu''),\quad
 \partial_sG_s=\sqrt{\lambda_\nu}\,t
                      (Y_\nu+\tfrac23tY_\nu').
\]
Use \(Y_\nu''=\lambda_\nu tY_\nu\) and
\(\int t^3YY'\,dt=-\tfrac32 I_2\). The four moments (4) give
\[
 \|\partial_sF_s\|_2^2
 =\frac49\left(J_1-3\lambda I_2+\lambda^2I_5\right)
 =\frac6{55},
\]
\[
 \|\partial_sG_s\|_2^2
 =-\lambda I_2+\frac49\lambda J_4
 =\frac1{11}.                                                \tag{5}
\]
Both are independent of the frequency. The Hilbert fundamental theorem of calculus therefore bounds the differences by \(|s-r|\) times the square roots in (5). Since the norms at both ends are the same,
\[
 \tfrac3{10}-K_A(\nu,\mu)=\tfrac12\|F_s-F_r\|_2^2,\qquad
 \tfrac15-K_D(\nu,\mu)=\tfrac12\|G_s-G_r\|_2^2.
\]
These identities prove (1)–(3), including nonnegativity. In particular the improvement is an exact symmetry and norm argument, not a formal Taylor expansion near \(\mu=\nu\).

## A precise Fourier-block consequence

For the flat angular reference, restrict first to one sign of the nonzero integer frequencies. Let \(A(\phi),D(\phi)\) have finite absolute second Fourier moments
\[
 M_2(A)=\sum_{\ell\in\mathbb Z}\ell^2|\widehat A_\ell|,
 \qquad M_2(D)=\sum_{\ell\in\mathbb Z}\ell^2|\widehat D_\ell|.
\]
On \(m,n\ge N\ge1\), form the radial moment matrices
\[
 C_{A,mn}=\widehat A_{m-n}K_A(m,n),\qquad
 C_{D,mn}=\widehat D_{m-n}K_D(m,n).
\]
Since \(|\log(m/n)|\le|m-n|/\min(m,n)\), the absolute row and column sums of the differences from the principal multiplication matrices give the full operator-norm estimates
\[
 \left\|\Pi_{\ge N}(C_A-\tfrac3{10}M_A)\Pi_{\ge N}\right\|
 \le \frac{3M_2(A)}{55N^2},
\]
\[
 \left\|\Pi_{\ge N}(C_D-\tfrac15M_D)\Pi_{\ge N}\right\|
 \le \frac{M_2(D)}{22N^2}.                                   \tag{6}
\]
Thus the first radial correction retains the physical multiplication operator
\(3A/10+D/5\), while its same-sign off-diagonal discrepancy has two inverse angular powers before critical normalization. The opposite sign interactions require the corresponding large-difference Fourier tails; a scalar diagonal calculation cannot remove them. In a cosine sector these are the terms with Fourier index \(m+n\).

For the actual curvature-angle Sturm basis, its measure and angular derivative matrices must also be transferred, and the true \(k(t)\) must retain its independently proved radial comparison. Equation (6) has only the flat angular reference scope just stated. It supports extracting a common Langer endpoint multiplier; it does not certify a complete high-frequency return or a closed inverse.

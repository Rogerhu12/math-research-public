# R849. A whole-image displacement bound allowing finite longitude spread on both lips

The short closed constructions now need genuinely three-dimensional moving connecting strips. The old pointwise bound by the original meridian rays is too restrictive for that change. The following estimate allows a uniform longitude deviation of .15 radians on every point of either lip, with no small bound on its tangent words. Its conclusion is a distance from one actual initial point to the **entire** final image. It is not a displacement of a material label.

All quantities below use the genuine R834 normalization S=1 and its actual skew primitive. This is a sufficient geometric envelope for a single complete field. A sampled angular deviation or a different comparison surface does not establish its hypotheses.

## 1. The actual source geometry and the hypotheses

Write the genuine core directions as
\[
 u_\alpha(\sigma)=\cos\beta_\alpha(\tau_\alpha(\sigma))\,e_r(\tau_\alpha(\sigma))
                  +\sin\beta_\alpha(\tau_\alpha(\sigma))\,e_z .
\]
The broad peak moves from longitude 1.10 to longitude 2.30 over the given physical path, with the other copy shifted by \(\pi\). The background latitude is .10 and the maximum is .60. Keep the two unequal fixed small markers, the two original cores, the actual functions \(P_\alpha\), and their common upper height \(b\). They obey
\[
 |P_\alpha'(\sigma)|=m_P=\sqrt{h^2+d^2}<1.01\,10^{-6},\qquad
 P_\alpha(0)=P_\alpha(2\pi)=0 .
\]
The prime here is the original material angle, whose total length is \(2\pi\). Integrating along the shorter of the two material arcs therefore gives
\[
 |P_\alpha(\sigma)|\le \pi m_P.                                      \tag{1}
\]
No zero-skew replacement is being made.

Assume that every point \(q\) in the **whole final image**, including both real cores and both complete lips, has a source material angle \(\sigma\) and a representation
\[
 q=b e_z+P_1(\sigma)+r\big(\cos\gamma\,e_r(\tau_q)+\sin\gamma\,e_z\big),
 \quad r\ge0,\quad -\pi/2\le\gamma\le\beta_1(\tau_1(\sigma)),             \tag{2}
\]
with
\[
 |\operatorname{wrap}(\tau_q-\tau_1(\sigma))|\le .15.                  \tag{3}
\]
There is no requirement that \(r,\gamma,\tau_q\) be coordinates on an entire lip, or that they have uniform derivatives. They only describe the actual spatial points relative to the indicated true primitive. Each candidate must still pay (2)–(3) continuously. The upper core satisfies them with zero longitude error, and the vertical translate of its lower core has smaller latitude and the same positive horizontal radius.

The actual initial image must still contain its unchanged old outer-crest point
\[
 q_* = b e_z+P_0(\sigma_*)+
       2\big(\cos(.60)e_r(1.10)+\sin(.60)e_z\big).                    \tag{4}
\]
This is a point on the original upper core, not an artificial marker inserted in a comparison cloud.

## 2. The normalized broad packet, including the convolution denominator

The source used here is the normalized packet in
[ruled_closed_core.py](../scripts/resume_20261129/ruled_closed_core.py),
Git blob 07687a7522ff449486a0665befb60348bacbd7d2. Its half cosine has half width
\(w=.78\), convolved with the even probability kernel proportional to
\((1-(v/.02)^2)^4\) on \([-.02,.02]\). The resulting nonnegative bump \(C\) is divided by \(N=C(0)\), and the latitude increment is \(.50 C/N\). Thus the final broad support is exactly \([1.50,3.10]\), apart from the copy shifted by \(\pi\).

The denominator matters. Since the full averaging interval at the center lies within the half cosine,
\[
 N={1+\mathbb E\cos(\pi v/.78)\over2}
   \ge 1-\frac14\left({\pi(.02)\over.78}\right)^2>.9983 .              \tag{5}
\]
For a source longitude at distance \(d=.40+x\) to the right of 1.10, with \(0\le x\le .38\), each convolution argument is at most \(x\) inside the left edge of the unconvolved support. Monotonicity of that rising half cosine gives
\[
 \beta_1\le .10+
 \frac{.25}{.9983}\left[1-\cos\left({\pi x\over.78}\right)\right].
                                                                        \tag{6}
\]
For source distance \(d\le .40\) the latitude is exactly .10. In the entire relevant source interval \([.32,1.88]\), the only nonconstant possibility is this rising edge. The fixed small marker supports \((.030,.080)\) and \((.12,.24)\), and the opposite broad copy, lie outside that interval. In particular the same upper bounds apply to sources on the left of 1.10.

Let
\[
 \delta=|\operatorname{wrap}(\tau_q-1.10)|\in[0,\pi].
\]
The circle distance triangle inequality and (3) give source distance at most
\(\delta+.15\). Consequently the following continuous bounds hold:

| Actual longitude distance \(\delta\) | Upper bound on the source latitude |
|---|---:|
| \(0\le\delta\le .25\) | \(.10\) |
| \(.25\le\delta\le .40\) | \(<.145\) |
| \(.40\le\delta\le .50\) | \(<.217\) |
| \(.50\le\delta\le .60\) | \(<.311\) |
| \(.60\le\delta\le .63\) | \(<.341\) |

The successive maximal \(x\) in (6) are .15, .25, .35, .38. These numerical inequalities are elementary rational bounds, not a fit or a scientific grid evaluation. For clarity they can be verified without floating-point sampling using \(\pi<22/7\) and
\[
 1-\cos y\le y^2/2-y^4/24+y^6/720\quad(0\le y\le1.54).
\]
The last argument is less than 1.532; retaining the normalizing factor .9983 still gives the strict displayed bounds. Values at interval endpoints may be included in either adjacent row.

## 3. Every allowed final ray avoids the old crest by the same positive angle

Put
\[
 p_*=\cos(.60)e_r(1.10)+\sin(.60)e_z,\qquad
 v=\cos\gamma e_r(\tau_q)+\sin\gamma e_z .
\]
Then
\[
 p_*\cdot v=\cos(.60)\cos\gamma\cos\delta+\sin(.60)\sin\gamma.          \tag{7}
\]
We show that this is at most \(\cos(.50)\) for every direction allowed by (2)–(3).

For \(0\le\delta\le .25\), \(\gamma\le .10\). If \(\gamma\le0\), (7) is at most \(\cos(.60)<\cos(.50)\). If \(0\le\gamma\le .10\), it is at most \(\cos(.60-\gamma)\le\cos(.50)\). For the next four rows of the table, a negative \(\gamma\) again gives a value below \(\cos(.50)\). For nonnegative \(\gamma\), (7) is increasing in \(\gamma\) up to each of the indicated upper bounds: its first maximum occurs at
\(\arctan(\tan(.60)/\cos\delta)\ge .60\), while all four bounds are below .60. It decreases in \(\delta\) at fixed such \(\gamma\). Thus it is enough to insert the left longitude endpoint and the upper latitude bound.

For a fully explicit comparison, use the rational upper estimates
\[
 \cos(.60)<.826,\quad \sin(.60)<.565,\quad
 \cos(.25)<.969,\quad \cos(.40)<.92107,\quad \cos(.50)<.87761,
\]
\[
 \cos(.145)<.98951,\quad\cos(.217)<.97655,\quad
 \cos(.311)<.95204,\quad\cos(.341)<.94243,
 \qquad \sin B\le B .
\]
The four products in (7) are respectively less than
\[
 \begin{array}{c|c}
  [ .25,.40 ]& .826(.98951)(.969)+.565(.145)<.875\\
  [ .40,.50 ]& .826(.97655)(.92107)+.565(.217)<.867\\
  [ .50,.60 ]& .826(.95204)(.87761)+.565(.311)<.868\\
  [ .60,.63 ]& .826(.94243)(.826)+.565(.341)<.837 .
 \end{array}                                                        \tag{8}
\]
Every bound is smaller than \(\cos(.50)>.8775\). The cosine estimates follow, for example, from the alternating Taylor bounds through degree four or six on \([0,1]\).

For \(.63\le\delta\le\pi/2\), no latitude estimate is needed. The distance from \(2p_*\) to the whole vertical meridian plane at longitude \(\tau_q\) is
\[
 2\cos(.60)\sin\delta\ge2\cos(.60)\sin(.63)
 > 2(.82)\left(.63-\frac{.63^3}{6}\right)>.9648
 >2\sin(.50).                                                       \tag{9}
\]
The allowed ray lies in this plane, so its distance is at least this plane distance.

For \(\pi/2\le\delta\le\pi\), the first term of (7) is nonpositive since
\(\cos\gamma\ge0\). As all source latitudes are at most .60, the second term is at most \(\sin^2(.60)<.32<\cos(.50)\). This also covers negative latitudes and either pole permitted by the envelope.

If \(p_*\cdot v\le\cos(.50)\), the distance from \(2p_*\) to the positive ray \(\{rv:r\ge0\}\) is at least \(2\sin(.50)\). Indeed for a nonnegative dot product it is \(2\sqrt{1-(p_*\cdot v)^2}\); for a negative dot product the nearest ray point is its origin, at distance 2. Combined with (9), this proves the uniform ideal-ray separation
\[
 \inf_{\substack{\text{all source angles}\\\text{all allowed final rays}\\r\ge0}}
 |2p_*-rv|\ \ge\ 2\sin(.50).                                        \tag{10}
\]

## 4. The actual primitive, the entire final image, and the initial diameter

By (1), the actual primitive difference between (4) and any point (2) has norm at most \(2\pi m_P\). Therefore (10) gives
\[
 \operatorname{dist}(q_*,F_1(M))
 \ge 2\sin(.50)-2\pi m_P>.9587.                                    \tag{11}
\]
For example the lower Taylor bound
\(\sin(.50)\ge .50-.50^3/6+.50^5/120-.50^7/5040\),
together with \(\pi<22/7\) and \(m_P<1.01\,10^{-6}\), proves the strict final decimal bound. The estimate quantifies over the **entire** image, including arbitrary points of both connecting strips satisfying the envelope. Thus the unaligned Hausdorff displacement is also greater than .9587. It cannot be reduced by pointing to another final point on a core or a lip.

If this same initial complete image lies in a ball of radius 2.35, then its actual
\(D=\operatorname{diam}F_0(M)\) is at most 4.70. Together with an unchanged open upper-core grip of diameter at least one,
\[
 {\delta_{\rm hold}\over D}>.2039,\qquad
 {\operatorname{diam}H\over D}>.2127.                                \tag{12}
\]
The stronger radius 2.34 from a true length-.72 endpoint ellipsoid instead gives
\(D<4.68\), \(\delta_{\rm hold}/D>.2048\), and
\(\operatorname{diam}H/D>.2136\). In each case the diameter bound has to hold for the same actual initial field. These are lower bounds with a strict whole-image margin over .20; the larger marked-point displacement is not substituted for them.

This envelope alone asserts neither embedding nor reach nor either unpaid Gram row. When the actual fields are embeddings and preserve exactly the four true non-\(C^3\) rim curves with the original unequal rim lengths and R834 shape distinction, the previous unmarked all-\(E(3)\) noncongruence argument applies, including reflections. A finite point cloud does not verify any of those hypotheses. In particular Run82's finite word need not satisfy the envelope. R851 supplies a new cone-and-positive-density model that does satisfy it for every continuous word in its stated class; that is a separate input, with its own actual fixed initial metric.

# An actual embedded exact-isometry collar of width \(1/65536\) at the registered fine wide-waist cone

Take the true material cone with \(p(t_B+s)=p_0+vs\) and the **fine, frozen normalized Darboux curve** of run 47053493381. The complete generator definition is the 13,215-byte file \(\mathtt{registered\text{-}tangent\text{-}of\text{-}exact\text{-}cone\text{-}1.npz}\), SHA-256 \(\mathtt{a7c6bd78cfed08f56b828d6d48b394836177a8690d7e653076f409ae06e07b8d}\). The entrance time is \(t_B=0.30912791102249393\) to the stated precision. Use the exact meridian law and its controls in that file.

**Result.** The ruled map of this definition is an embedded real analytic annulus on the whole closed material domain \(0\le s\le 1/65536,\ u\in\mathbb R/(2\pi\mathbb Z)\). Its first form is exactly \(ds^2+(p_0+vs)^2du^2\). The same entrance has a regular exact local continuation to the negative side, of unquantified width, using the analytic piece of the prescribed metric immediately to its left. The two continuations meet with equal position two-jets. The connection from this new entrance to the original physical waist and the completion at its polar end are open.

For the first assertion use the 176-bit, 8192-quarter-cell fine record of run [47054985434, job 144075997587](https://github.com/Rogerhu12/math-research-public/actions/runs/47054985434/job/144075997587). The artifact is 15693463656, 10,113 bytes, ZIP SHA-256 \(\mathtt{cfe546b2b9a0b3b6392ef8d9d3e25b1f7838a39c17e3d670ffeac15defb9f2da}\). Its 54,846-byte summary has SHA-256 \(\mathtt{097384e661f16e48ba9532a8b9e0a32254e75aa7535f50a756c6e9309850e8ab}\). Only the following conservative rational consequences of its outward bounds are needed:
\[
 p_0<1.03,\quad 0<v<.17,\quad
 j(0,x)>.159,\quad j(b,x)>-1.964,\qquad b=1/4096 .
\]
For *all* \(0\le s\le b\) its three horizontal chart margins exceed \(.5880,.3717,.5729\), respectively. The first is the horizontal determinant of the position and \(p e_{\rm new}\), the second is the signed inward radial normal projection, and the third is the horizontal position dotted with the radial angle vector of the generator label. These expressions do not divide by \(j\). Their interval bounds on the larger strip can be retained before the material map is shown regular on the shorter strip. The original negative lower bound for \(j\) on the larger strip is also a valid lower bound at its far endpoint.

In the notation of the marked Darboux construction, put \(\rho_0=p_0\cos\theta=j(0,x)\). At fixed generator \(x\),
\[
 \rho(s)=\sqrt{\rho_0^2+vs(2p_0+vs)},\qquad
 \lambda(s)=\frac{s(2p_0+vs)}{\rho(s)+\rho_0},\qquad
 j(s,x)=\rho_0+\lambda(s)(v+\theta'(x)).
\]
In particular \(\rho(s)\ge\rho_0>0\) and \(\lambda\) is increasing. For \(s\le b\),
\[
 0\le\frac{\lambda(s)}{\lambda(b)}
 \le\frac{s}{b}
 \frac{1+\sqrt{1+vb(2p_0+vb)/\rho_0^2}}{2}
 <1.01\frac{s}{b}.
\]
The last inequality follows directly by replacing \(v,p_0,\rho_0\) with the above rational bounds. Since \(j\) is affine in \(\lambda\), for \(s\le b/16\) one obtains
\[
 j(s,x)>.159-\frac{1.01}{16}(.159+1.964)>.0249 .
\]
This argument uses the same generator at both ends; it does not require its derivative \(v+\theta'\) to have a fixed sign among the different generators.

The angular material derivative \(j/\rho\) is positive and has degree one. It gives the genuine periodic material chart. The explicit ruled formula supplies the exact first form throughout. At fixed material radius the positive horizontal determinant and degree margin make the azimuth a one-to-one coordinate; at fixed azimuth the radial-normal margin gives strictly increasing height. Thus the resulting exact immersion is one-to-one on the full compact annulus. The positive lower bound on \(|e'|^2-v^2\) at the entrance and analytic periodic data meet the noncharacteristic hypotheses of the marked Darboux entrance theorem for the left continuation. Its Cauchy fields are the new exact entrance fields.

The previous 4-fold numerical six-jet evaluation at \(s=1/1024\) belongs to this same registered curve. That larger interval is outside the quantitative embedding conclusion just proved. Nor does a local curvature radius bound, even if available, certify the normal tube of an arbitrary closed extension.

# The physical forcing column on the complete material meridian trials

For the actual R497 reference field take the signed density \(-w_b^2F_b W_b^{-3/2}\), with its original physical angular argument. The input tapes store the weak cosine moments themselves, including the factor \(1/2\) for nonconstant cosine coefficients. The meridional interval and the angular clock are those of the 4119-cell R581 comparison. Run 48003258050, job 147263239328, integrated all 11906 physical source intervals. The resulting source entries cover orders \(47,\ldots,354\) on both endpoint shapes and all five interior shapes of every element. The two low bands have a separate point of use when comparing a completely known off-shell approximation.

For each crossing of an original source interval with a trial element, evaluate its degree-eight signed time polynomial and the degree-six trial by eight-point Gauss integration. Bracket all eight Legendre roots and their positive weights. Degree exactness applies through degree fifteen. The original remainder of each cosine moment is charged against the square root of the exact Gauss mean of the squared individual trial shape. This bounds integration against the unknown time-dependent remainder as well.

Let \(m_j=1/2\) for \(j>0\) and \(m_0=1\), and let \(h\) be the parent element width. For each angular index, charge both endpoint coordinates with weights \(m_j h(1+9j^2)/56\). Charge the interior shape of degree \(k\) with \(4m_j/[h(2k-1)]\). The endpoint estimate follows from the two-point Legendre evaluation Gram and the interior estimate from exact derivative orthogonality. The two statements use the value-plus-angular and meridional-derivative parts of the norm, respectively. Thus summing each squared load-radius divided by its own weight bounds the square of the total dual error of the retained signed center.

For the continuous zero-trace complement subtract any constant angular vector on each parent element. This subtraction pairs to zero since the complementary derivative is orthogonal to polynomials of degree at most five. The \(h/11\) Poincaré bound, followed by angular Parseval, controls the inhomogeneous complementary load in its derivative dual. A second direct estimate charges each complete, absolute physical moment in the angular-dual weight \(1/[m_j(1+9j^2)]\).

The signed retained center has SHA-256 `27af9a34c596052ca0e76d604b28c367f8c0c03444c7a47aabac447d218eb45a`. It starts with the eight-byte identifier `HBOD0355`, followed by little-endian binary64 values in the order element, basis shape, physical angular index. The companion file has SHA-256 `fd7839868bb0a12a6f4d72447265f693268a7b332ca00d63bfd5ccf365de9149`. Each row stores the time endpoints and the three squared error prices. The whole retained-center error in the material \(H^1\) dual is below \(1.076412\,10^{-14}\). The total zero-trace derivative-dual norm is below \(6.829961\,10^{-16}\), and the full meridional \(H^1\)-dual norm of this reference body component is below \(1.505905\,10^{-14}\). The unchanged high-mode input hashes are combined as `afb279a0b2df6c5e64794689c6be7850808d21e4f45f2d49ff33a478b5b1b3f1`.

At the R596 field, projecting the true augmented source to the first 47 material orders gives zero. The remaining source also includes changes of the scalar field and metric, the exterior column and the true polar maps. For using a known approximate center with a proven error \(y\), it is useful to keep the lower rows during its backward Taylor comparison. If the whole trial derivative at the true field is \(L_*\), Taylor expansion gives
\[
 L_*^{-1} F(u_*)=y+L_*^{-1}\{F(u_{\rm app})+R_{\rm back}\},
 \quad u_*=u_{\rm app}+y ,
\]
in any domain where the inverse exists, with the quadratic remainder signed accordingly. This identity includes the inhomogeneous complement, the actual polar outputs and the physical parameter rows. An upper bound for a particular inverse response additionally requires the ordered terminal forms on its source.

[Signed body consumer](r508_physical_material_integral/material_terminal_reference_body_load.py) · [Full material endpoint comparison](2026-12-08-e68bc6c3-R596-matched-radial-and-polar-schur-prices.md) · [Continuous resolvent comparison](2026-12-08-e68bc6c3-R581-directed-continuous-arithmetic.md)

## All three source bands and the angular complement

Run 48005076416 formed the same three loads on the two lower bands from their own signed time partitions. Each row below gives the error of the signed degree-six load, the derivative-dual norm of the complementary load and the full physical dual upper bound. These are three different bounds on the same body source.

| Physical orders | Source cells | Retained error | Complement | Full dual |
|---|---:|---:|---:|---:|
| 0–24 | 38408 | \(5.388823\,10^{-17}\) | \(1.849630\,10^{-15}\) | \(4.736470\,10^{-11}\) |
| 25–46 | 39795 | \(3.416177\,10^{-19}\) | \(2.390841\,10^{-18}\) | \(3.588207\,10^{-15}\) |
| 47–354 | 11906 | \(1.076412\,10^{-14}\) | \(6.829961\,10^{-16}\) | \(1.505905\,10^{-14}\) |

The first two retained signed arrays have SHA-256 values <code>43ea3d17e48d3889f087131459bc7b76bbf0d0de6d6963b0217bf7910f6ba09a</code> and <code>7303daad35e1c51d20ec7a5b174f82034f8cb5c43938936b17aca201c9a0eeb9</code>. Keep these lower rows whenever the reference body acts at a known approximate state whose low equations have a residual.

On each line \(\Im(3\theta)=\pm .07158\), the 195 true coefficient bounds and \(\Re W_b>.37684\) give \(|F_bW_b^{-3/2}|<.088138895\). Sum the two translated Parseval bounds to obtain \(\|P_{\ge355}F_bW_b^{-3/2}\|_{L^2_\theta}<1.147808\,10^{-12}\). Integration of the squared weight on the original 96 middle intervals and both positive wings gives \(\int w_b^4\,d\tau<10.438858742\). All of these orders cost at most \(1/\sqrt{1+1065^2}\) in the angular dual. Their complete body load is below \(3.482136\,10^{-15}\) in the material \(H^1\) dual. Orthogonality with orders 47–354 now gives the bound \(1.545640\,10^{-14}\) for the original R497 body on all orders \(j\ge47\).

[Directed contour evaluation](2026-12-08-e68bc6c3-R596-directed-reference-source-contour.mjs)

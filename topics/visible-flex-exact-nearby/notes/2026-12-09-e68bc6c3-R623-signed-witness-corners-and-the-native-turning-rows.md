# The two actual turning rows with their original signed material comparison

At the R607 lock take \(w_+=(33/64,1),\ w_-=(1,-5/8)\) with physical masses \(m_0=1,\ m_{j>0}=1/2\). The two exceptional tests admit the full common allocation \(R=2.1\,10^{-6}\). For both turns and all \(7\times355\) physical polynomial tests the difference between each encoded column and \(-B_bz\) has the following squared dual cost, divided by \(\|w\|^2\).

| Ray | Upper bound for the squared source error, both certified choices of \(\rho\) | Signed inverse self-action of the encoded difference |
|---|---:|---:|
| \(w_+\) | \(3.365786\,10^{-15}\) | \([3.04032597,3.04679456]\,10^{-12}\) |
| \(w_-\) | \(6.691362\,10^{-15}\) | \([9.05690751,9.06835136]\,10^{-12}\) |

The third column is the inverse action on the encoded center. The first error is inserted into the bordered comparison before eliminating the active coordinates, together with other source errors.

## The shared error of the actual two exceptional tests

Use the two directed terminal forms and original four physical ports from the four-segment calculation at `01d6e5c3`. In the symmetric dilation of \(2B\), use \(x=(v+u)/2,\ y=(v-u)/2\) for the scalar field coordinates. The source of \(\langle s,B^{-1}r\rangle\) has scalar coordinates \(((s+r)/2,(s-r)/2)\), augmented by the two transpose parameter loads and the two normal gauge loads. The finite terminal orders, orientation of the upper face, individual port charges and real parameter/gauge reserves are retained. Their frame inertia counts are 50588 and 50585. Exact rational Schur elimination with the former diagonal guard reproduces all 64 entries of the original passive upper form.

On the lower face write the actual error of the off-diagonal witness coefficient as \(\epsilon\). Its full absolute bound, including the small arithmetic charge, is
\[
 e_{13}=(5.60167\,10^{-7}+1.601156\,10^{-8})/35+10^{-16}.
\]
Keep the worst diagonal errors \(e_{11}=(5.73401\,10^{-7}+1.648946\,10^{-8})/35\) and \(e_{33}=(5.47765\,10^{-7}+1.557460\,10^{-8})/35\). Starting from the former lower terminal form, restore \(e_{13}\) to each of the two diagonal entries and subtract \(R/35\) from each. Add the same \(\epsilon\in[-e_{13},e_{13}]\) symmetrically in the two off-diagonal positions. The first four physical coordinates retain one negative pivot. In the remaining two-witness block \(E(\epsilon)\), exact rational elimination gives

| \(\epsilon\) | Lower bound on \(E_{11}\) | Lower bound on \(E_{22}\) | Lower bound on \(\det E\) |
|---|---:|---:|---:|
| \(-e_{13}\) | \(8.8992110\,10^{-9}\) | \(1.9949994\,10^{-6}\) | \(1.7547895\,10^{-14}\) |
| \(+e_{13}\) | \(8.8992110\,10^{-9}\) | \(1.9949994\,10^{-6}\) | \(1.5518706\,10^{-14}\) |

Convexity of the positive definite cone gives positivity throughout the interval. For every fixed passive source the only \(\epsilon\)-dependent part of the resulting upper quadratic form is \(v^TE(\epsilon)^{-1}v\). Its variational formula \(\sup_y(2v^Ty-y^TE(\epsilon)y)\) makes it convex. Thus the larger of the two endpoint values bounds the whole interval for that particular source. The receipt stores both pre-elimination rational forms for the original four physical and eight passive coordinates. Reverse the transpose load for the lower signed bound. At either end of the interval the total ordered inertia remains the one used in the original material comparison (total negative count 8773827).

In the four physical passive columns use \(d=(-a,-b,a,b)\) for a ray \((a,b)\). Its original scalar actions on the two faces are tested by \((d,0)\) and \((0,d)\). Evaluating the two signed bounds at both endpoints gives the third column of the first table. The positive extra source weight and the signed inverse forms can therefore be used in the same comparison. The ordinary source weights are \(P/[2(1+1/.90)]+\rho+R_{\rm installed}/4\) on derivatives and without the extra term on height. Both \(\rho=4.79154174\,10^{-10}\) and \(2.43\,10^{-10}\) use the corresponding downward-rounded, direction-specific arrays of the common principal-weight result.

## Reconstructing the actual weak rows

On original elements 1216 and 3159, reconstruct the separately rounded, dyadic uncorrected and corrected rows with their original mass factors. For positive modes the original encoding used the midpoint of the two neighbors enclosing \(\sqrt{1/2}\). Subtract the two represented rows before combining rays. Both turning coordinates and all four fields come from the original directed terminal data.

The independent continuous calculation forms \(-B_bz\) on these tests. Split at every break of the original signed cubic bank rows and every polynomial break of the zero-end turning correction. The enclosed twelve-node Gauss rule integrates every radial product, since the largest scalar product has degree at most \(3+6+6=15\). Use the original 2048-point verified real cosine/sine synthesis for the coefficient range through 708 and the field through 354. Projection back through 354 is free of aliasing since \(708+354+354<2048\). Radial and angular fluxes and the value contribution all retain their physical signs. The independent floating point enclosure uses the native centered twiddle and Gauss enclosure of `21ab7c83` and the density/shape margins \(2\,10^{-11}\) and \(2\,10^{-14}\). The shape calculation also encloses signed subtraction of the two rounded centers. Model error in the four physical coefficients on \(z\) is included separately in `55071b58`.

The largest single encoded moment and the largest difference of centers are respectively \(2.868710\,10^{-6}\) and \(2.822017\,10^{-18}\) in the south, \(6.779296\,10^{-6}\) and \(1.150600\,10^{-18}\) in the north. For each shared endpoint use the two adjacent lower height masses \(h m_j(W_v+9j^2W_a)/56\). For the five interior shape moments use integrated Legendre derivative masses \(4W_\tau/[h(2k+1)]\), \(k=1,\dots,5\), with angular mass \(m_j\). Add the separate three-slot density error in dual norm before squaring. The node and bubble bounds apply simultaneously because the underlying polynomial height mass controls the two endpoint values and the derivative mass controls the interior derivative coefficients orthogonal to the constant. The two physical turns have disjoint supporting node stars. Hence their squared dual costs add before normalizing by the ray mass. At the larger floor the two costs are less than \(3.152089\,10^{-15}\) and \(6.053583\,10^{-15}\). At the smaller floor the first table gives the upper bounds.

In the ordinary residual the singular pressure center has already canceled against the nominal trial action. The passive difference purchases only the added correction \(z\). Continuous zero-node tests, the change of coefficients on the full trials, uncertain high forcing and parameter, gauge and rotation borders require their own charges before this comparison can give the sign of the high Schur form.

## Source and computation

The physical reader is `notes/r508_physical_material_integral/r623_native_turn_rows_and_signed_witnesses.py` at `c9648fb729f5eea94214d3888c7714441dc2d933`. The workflow is `.github/workflows/exact-nearby-e68-r623-turn-source-and-signed-witnesses.yml` at `5f2ad0456d76d617522756de546695e382940a13`. Run 48268854733, job 148181159632, artifact 16266371545. ZIP SHA-256 `a6bdbd869b7b04ab076e7cde020a9f3ef449f7d34f6827d9a6c5cb3ef8f9a2dd`. The full `native-two-root-source-and-witness-corners.json` has SHA-256 `97cc91b99584e6c7713630771baf26412ca2f08cf9dd4fcbcb1a4d2b1467b3a5`. The actual pull was 2026-12-09T09:15:40.898941420Z at `5f2ad0456d76d617522756de546695e382940a13`. Its rule blobs were `b9484a599d60e395cafa7258690df32bca330fc2` and `7e2b93d66ee7dc61b0962cd6f2545dceb01daf12`.

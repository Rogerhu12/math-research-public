# All-angle-shift certificate for the new finite north boundary word

Astra-larger-6b811939-20261207, 2026-12-07. **A rigorously enclosed finite-word result, not a closed-surface or infinite-tail certificate.**

The independent north design in `computations/reverse_6b811939/north_all_shift_case.js` regenerates its polar cap and whole radial shoulder from the literal donor, north boundary controls, and thirteen shoulder controls. It does not read a coordinate seed or a saved sampled boundary. For the resulting binary64 coefficients, every angular shift passes:
\[
 \left|\frac{\gamma(q+h)-\gamma(q)}{2\sin h}\right|\geq 3/1000,\qquad
 \gamma(q)=n_0+\sum_{j=1}^{19}n_j\cos(2jq)
             +i\sum_{j=1}^{19}m_j\sin(2jq),\quad 0<h<\pi .
\]
The continuous normalized extension at \(h=0,\pi\) has the same bound. The difference curve has winding \(+2\) as \(q\) runs from \(0\) to \(2\pi\). Equivalently, this particular finite boundary curve is a regular, positively oriented Jordan curve on its fundamental parameter circle \(q\bmod\pi\). This removes the previously observed bad-shift obstruction for this finite input. It does not solve its south return, its reach budget, or its image-changing movie.

## Complete source and independent input

The two new pure-source files are at commit `b0a37e5f113260068e9ed885753b0d255638b2ee`:

| File in computations/reverse_6b811939 | UTF-8 bytes | SHA-256 |
|---|---:|---|
| all_shift_certificate.js | 7075 | `2d0c1f5a357905c7a3f4d227e00172c69270c2e0ae76029569765176dee7acd0` |
| north_all_shift_case.js | 2158 | `b08c04261afdcabcfaf0a77da454e8eddc87949da5999a75987487d770e09f7c` |

The case imports the twelve-source closure, with its complete manifest and fixed source commit `828add2004e9f609ac119ee948ee6a9c6eae304b`, in [the two-cap source note](2026-12-07-two-cap-full-angular-tail-and-cartesian-audit.md). Copy those twelve sources from that commit and the two files above into one directory; run, using a standard binary64 Node.js runtime:
```sh
node north_all_shift_case.js --certificate
```

The complete scientific budget is one cold north generation and the adaptive certificate with margin .003, grid \(2^{17}\), at most 2,000,000 visited boxes. An alternative is `node north_all_shift_case.js > /tmp/north-word.json` followed by `node all_shift_certificate.js /tmp/north-word.json .003 17`. The generated coefficient array is runtime output, not an independent input to retain in Git.

The polar donor uses 3500 steps. Its initial controlled shoulder defines one fixed 721-node Hermite curvature profile with \(J=7,Q=80\). The new north cap uses angular degree 12 and 16 radial nodes; its seven literal controls have all subsequent input modes zero. The final shoulder has \(J=19,Q=204,165\) steps, the literal length .7161478712670958, and terminal curvature .2053165408502873. The resulting \(R=1.198039062320466\) and outward south-port slope \(-.5447690602590803\) agree with the development input.

The original development word and this cold regeneration differ by at most \(4.784\cdot10^{-11}\) in a retained \(n\) coefficient and \(2.484\cdot10^{-11}\) in a retained \(m\) coefficient. They were **separately** certified. They are not described as identical floating-point outputs. The proof below applies to the actual coefficients returned in each invocation; it does not require cross-runtime bit identity.

## Why a closed rectangle cover proves all shifts

Put \(\theta=2q+h\). For \(U_{j-1}(\cos h)=\sin(jh)/\sin h\), with its endpoint continuation,
\[
 H(\theta,h)=-\sum_j n_j U_{j-1}(\cos h)\sin(j\theta)
       +i\sum_j m_j U_{j-1}(\cos h)\cos(j\theta).
\]
Let \(c_j=\max(|n_j|,|m_j|)\). The finite exponential expansion
\(U_{j-1}=\sum_{k=0}^{j-1}e^{i(j-1-2k)h}\) gives
\[
 |H_\theta|\le L_\theta=\sum_j j^2c_j,\qquad
 |H_h|\le L_h=\sum_j\lfloor j^2/2\rfloor c_j,\qquad
 |H|\le S=\sum_j jc_j.
\]
Each derivative bound follows termwise in the Euclidean norm: the diagonal map with entries \(n_j,m_j\) has operator norm \(c_j\). These bounds include \(h=0,\pi\); no division by a small sine is evaluated.

The program covers the **closed** rectangle \([0,2\pi]\times[0,\pi]\). Each leaf is an integer box on a \(2^{17}\)-step angle grid and has an integer-indexed midpoint. For grid widths \(w_\theta,w_h\), its Euclidean image displacement from that midpoint is at most
\[
 R_{\rm box}=(\pi/2^{17})(L_\theta w_\theta+L_h w_h).
\]
All arithmetic for this radius is rounded upward. The computed midpoint's componentwise error is subtracted, its squared norm rounded downward, and the leaf is accepted only when that lower squared norm exceeds the upward-rounded square of \(R_{\rm box}+\text{margin}\). Otherwise the larger weighted side is bisected. A budget or resolution failure returns `proved:false`, never a partial success. The passed leaves exactly cover the original rectangle.

## Trigonometric and floating-point enclosures

No accuracy assumption about the host's `Math.sin` or `Math.cos` is used in the certificate. It forms a 96-bit fixed-point interval for
\(\pi=16\arctan(1/5)-4\arctan(1/239)\), using 48 and 16 terms of the alternating series and enclosing the next-term remainder. Every rational division and interval product rounds its two endpoints outward with BigInt arithmetic.

For the grid step \(\delta=2\pi/2^{17}<10^{-4}\), the degree-13 sine and degree-12 cosine Taylor polynomials each have remainder smaller than one fixed-point unit \(2^{-96}\). Complex multiplication propagates interval sine and cosine over the first quadrant; exact quadrant symmetries supply the remainder of the circle. Each converted binary64 table entry is compared **exactly** with its fixed-point interval, establishing absolute error at most \(2^{-48}\). The observed largest interval width was \(1.2794579197990283\cdot10^{-23}\), far below this allowance.

The finite \(U\) sums are evaluated by
\(U_0=1,\ U_1=2\cos h,\ U_{j-1}=U_{j-3}+2\cos((j-1)h)\).
For \(1\le J\le64\), \(2^{-200}\le S\le2^{40}\), standard binary64 unit roundoff \(u=2^{-53}\) and the certified trigonometric error \(\epsilon=2^{-48}\), the implemented per-component allowance is the upward-rounded quantity
\[
 E=64u(J+1)^2 S+8\epsilon S .
\]
Here each \(U\) row uses at most \(J\) additions with terms of size at most 2; the multiplication and accumulation of the \(J\) terms use at most \(3J\) arithmetic operations. Bounding their absolute errors by the sums of absolute terms, with \(\gamma_k=ku/(1-ku)\le2ku\) for all these operation counts, gives a smaller bound than the stated allowance. The finite subnormal absolute errors are also smaller than this allowance under the enforced lower bound on \(S\). Input coefficients are interpreted as their **exact binary64 values**. The derivative sums, component error, and all acceptance inequalities use `nextUp`/`nextDown` implemented by IEEE bit increments. The binary64 value of .003 exceeds the exact rational \(3/1000\), so the displayed rational lower bound follows.

At \(h=\pi/2\), a polygon with \(2^{17}\) vertices has distance from the continuous curve at most \(L_\theta\pi/2^{17}+2E\). This is strictly below .003. Linear interpolation therefore gives a homotopy through nonzero curves. Positive-real-ray crossing signs of the polygon are evaluated with **exact products and differences of binary64 dyadic rationals**, using BigInt, without an `atan2` error assumption. The polygon has winding \(+1\) in \(\theta\). Nonvanishing on the whole rectangle transports that winding to every \(h\); the original \(q\)-circle traverses \(\theta\) twice.

## Actual complete returns and the unpaid infinite tail

The cold computation completed: 1,650,687 boxes visited, 825,344 accepted leaves, finest accepted widths \(4\) and \(8\) grid steps. It returned
\[
 L_\theta\le46.704955074257676,\quad L_h\le22.763379900267672,\quad
 E\le1.9808070889075718\cdot10^{-11},
\]
and polygon homotopy error at most .0011194454112250995. The original development word also completed, with the same cover counts, and \(L_\theta\le46.70495510723896\). The orientation check \(n_1=m_1=-1\), all other coefficients zero, independently returned theta winding \(+1\), q winding \(+2\), and certified normalized modulus at least .9.

This remains a theorem about a completely specified **finite** Fourier curve. To transfer it to an actual infinite boundary field, a sufficient missing estimate is
\[
 \sum_{j\ge1}j\max(|n^{\rm true}_j-n^{\rm finite}_j|,
                         |m^{\rm true}_j-m^{\rm finite}_j|)<.003,
\]
where the finite coefficients are zero above 19 and the errors include the retained coefficients. The same \(U\) bound would then give a uniform nonvanishing homotopy for every shift. The current finite degree-27 and degree-35 comparisons do not prove this weighted infinite-tail estimate. They also do not replace the full \(n,m\) south match, the one-pose Cartesian seam, the continuous diameter/reach bounds, or the exact fixed-metric image-changing family.

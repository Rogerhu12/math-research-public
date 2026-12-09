# The weighted angular return on two compact negative intervals

For the actual fixed R607 raw scalar operator, both compact intervals now have a bound on the complete angular return in the [whole weak-test identity](2026-12-09-e68bc6c3-R633-the-whole-weak-test-and-its-local-radial-dual.md). The field \(q\) in this calculation is one of the two original, unnormalized material tests. On element 3035 the two bounds on \(\|(I-C_a)R_A(q)/a\|_\infty\), with the quotient inside the projection, are **100.688617** and **113.933607**. On element 3080 they are **126.828637** and **96.563474**. Each covers the whole closed cell, all physical angles and all 355 angular orders. The table gives the prices on the adjoining sixteen elements as well.

## The signed raw multipliers

Use the reference conformal coordinate \(\tau,\theta\), physical angular variable \(X_0=3\theta\), and the actual material coefficients \(X,M,C,W,K\), \(J=W^{-3/2}\), \(F=XC-M^2-KW\). Let \(p=v_\tau,\ v_\theta=\partial_\theta v,\ u=\partial_\tau\log w\). On these two intervals take the positive radial entry of the fixed principal matrix by writing \(A=-J(C,-M;-M,X)\), with native weak sign \(\varepsilon=-1\) and \(a=-CJ\). The two patches lie inside \(\chi=1\) and outside the compact pulse. The source for this choice is the **raw** source in the [local adjoint measurement](2026-12-09-e68bc6c3-R633-local-actions-of-the-two-original-material-adjoints.md).

Set \(s=-M/C,\ g=X/C,\ \lambda=(2K+3F/W)/C\). Then
\[
 r_q={R_A(q)\over a}
   =2s\,q_{\tau\theta}+g\,q_{\theta\theta}
     +(\lambda p+(g-1)u)\,q_\tau
     +(\lambda v_\theta-2su)\,q_\theta .
\]
Indeed the native covariant divergence is \((2KJ+3FJ/W)\nabla v\). Conversion to flat material divergence adds \((\operatorname{tr}A\,I-2A)\nabla\log w\) with the same principal sign. This gives the two \(u\)-terms above. There is no derivative of an interval coefficient error in this formula. The denominator \(a\) is the actual angular multiplier throughout.

For each common subinterval of the original P6 mesh, signed scalar knots, metric clock and 12877-leaf Gauss clock, compute interval enclosures of all four multipliers at 8192 real angles. The previous signed material evaluator supplies the base field, the actual R607 comparison on each physical jet and the metric comparison. On each leaf use \(|F|\le |F-F_b|_{\rm leaf}+1.885\,10^{-9}\). This price retains the true clipped Gauss error in the divergence. All seven radial coefficients of each original \(q\) are present. Their material Legendre derivatives give the four jets above and keep all contributions from orders \(226,\ldots,354\). Products have even angular parity. The 4097 distinct values in the closed half-circle represent the 8192 real samples with the endpoint weights \(1/8192\).

## Continuous weighted residual of a finite trial

Write \(P\) for the continuous projection onto the original physical cosine orders through 354. Use \(T=P a|_E\) on its range and \(C_a=T^{-1}P a\). At fixed time, any finite angular trial \(v\) gives the exact decomposition
\[
       (I-C_a)r_q=(r_q-v)-(T/a_0)^{-1}P[a(r_q-v)/a_0].
\]
Here \(a_0=(a_-+a_+)/2\), using the complete bounds for the cell. For each of the seven Legendre coefficients of the test, the consumer starts at the sampled low projection, then updates the 355 Fourier coefficients five times using the sampled multiplier. Those binary coefficients define an actual finite polynomial \(v\) on the circle. Certification uses its true residual in the displayed identity. Bounds for the seven coefficients are summed using \(|P_k|\le1\), with the physical multipliers enclosed for the entire subinterval. This permits their actual time dependence within every interval.

Let \(y=r_q-v,\ b=P(a y/a_0)\). The code measures \(y\) on the real grid including the arithmetic of the signed products and the finite trial. For \(b\), the weighted quadrature gives both a finite center and a grid error. The sampled low projection contracts normalized discrete \(L^2\). Its sampled supremum norm is bounded by the explicit average of the absolute Dirichlet kernel on this same grid. The interval trigonometric evaluations in the consumer verify this average is below 4.86. The grid-to-circle supremum factor for the degree-354 polynomial \(b\) is less than 1.010. The source includes the low Fourier alias as a separate charge. Thus there are certified bounds \(b_2,b_\infty\) in both continuous norms.

Write \(a=a_0(1+e)\). The guaranteed suprema \(\delta=\|e\|_\infty\) can be taken below .404 on both intervals. For the infinite series determining \((T/a_0)^{-1}b\), the first two terms have combined price
\[
 \min(b_\infty,\sqrt{709}\,b_2)+
 \delta\min(4.86\,b_\infty,\sqrt{709}\,b_2).
\]
The sum starting at the second power has price \(\sqrt{709}\,\delta^2 b_2/(1-\delta)\), since \(P e\) on the full retained space has \(L^2\)-operator norm at most \(\delta\). This pays the unknown true inverse correction after the chosen trial. As examples, the two complete correction prices on element 3035 are below 15.448736 and 14.307408. On 3080 they are below 6.013232 and 5.753427.

For the samples of \(y\) and of the unweighted return, the open angular tail follows from the actual strip \(|\Im X_0|\le .015\). On that strip \(-\Re C>.242,\ |M|<1.476,\ |X|<8.217,\ \Re W>.612,\ |W|<7.278,\ |w^2FJ|<.79\). The actual local metric has \(w<1.60,\ 1/w<1,\ |u|<.5,\ |K|<.1\), while \(|p|/w<1.54,\ |v_\theta|/w<.72\). In particular \(|F/W|\le .79\sqrt{7.278}/w^2\), so each of the four displayed multipliers is bounded by 200. Summing the four original jet coefficient envelopes with \(e^{.015j}\) and this factor bounds \(|r_q|\) on the strip for each time component. The finite trial contributes at most \(205\sum|v_j|\) to its own strip bound. Also \(|a|<26\). [Original complex coefficient bounds](2026-12-08-e68bc6c3-R608-analytic-physical-parameter-columns.md)

For any such strip bound \(M_0\), the true Fourier tail beyond 2300 is bounded by \(1.41\,10^{-13}M_0\). The alias into all 709 retained complex coefficients at 8192 samples is at most \(4\,10^{-48}M_0\). These constants dominate \(2e^{-.015(2301)}/(1-e^{-.015})\) and \(2(709)e^{-.015(8192-354)}/(1-e^{-.015(8192)})\). The finite trial has degree 354, so subtracting it leaves the first high-tail bound unchanged. For any degree-\(K\) real angular polynomial \(p\), at a maximum of \(|p|\) the first derivative vanishes and Bernstein gives \(\|p''\|_\infty\le K^2\|p\|_\infty\). Its continuous supremum is at most the sampled one divided by \(1-(\pi K/8192)^2/2\). This costs less than 1.64 at \(K=2300\). These bounds enclose the true continuous return between all sampled angles. Input radii and signed Fourier summation are paid before the separate maxima are taken.

## Certified bounds

All numbers in this table are strictly rounded up. The two entries in each column correspond to \(q_1,q_3\).

| Cell | Common radial pieces | \(\|(I-P)r_q\|_\infty\) | \(\|(I-C_a)r_q\|_\infty\) |
|---:|---:|---:|---:|
| 3031 | 6 | 94.411351, 56.113967 | 82.411404, 42.736030 |
| 3032 | 5 | 81.989554, 81.530977 | 69.987258, 66.705772 |
| 3033 | 5 | 100.671942, 103.576820 | 89.263991, 88.493609 |
| 3034 | 28 | 115.905154, 118.058786 | 100.193537, 104.318478 |
| 3035 | 20 | 115.528021, 128.355474 | 100.688617, 113.933607 |
| 3036 | 17 | 85.083744, 116.369485 | 82.552394, 109.233153 |
| 3037 | 14 | 80.464299, 119.823914 | 76.834202, 111.856219 |
| 3038 | 15 | 61.160804, 104.870955 | 59.963639, 99.904625 |
| 3039 | 17 | 57.116943, 88.483424 | 51.108436, 83.554273 |
| 3076 | 10 | 144.168939, 109.159642 | 142.601243, 104.155247 |
| 3077 | 9 | 146.169512, 107.177456 | 144.645940, 102.608800 |
| 3078 | 10 | 142.447424, 104.370302 | 140.934938, 100.266567 |
| 3079 | 9 | 135.698023, 101.860246 | 134.123206, 97.828363 |
| 3080 | 9 | 129.604772, 100.847437 | 126.828637, 96.563474 |
| 3081 | 9 | 130.234103, 100.899287 | 121.040480, 95.758200 |
| 3082 | 11 | 140.139675, 106.019418 | 124.963153, 98.117559 |
| 3083 | 9 | 134.978340, 102.310800 | 120.256105, 94.672439 |
| 3084 | 11 | 151.503458, 119.949809 | 126.915181, 103.332472 |

These numbers multiply the energy in the corresponding cell in the return bound
\[
 \left|\int a(I-C_a)r_q\, \frac{\chi j}{2\det A}\nabla h^TA\nabla h\right|
 \le \tfrac12\left\|{\chi j\,a A\over\det A}\right\|_{\infty,\mathrm{op}}
       \|(I-C_a)r_q\|_\infty\,\|\nabla h\|_2^2 .
\]
For the present frozen raw matrix one can use \(a A/\det A=C\,\operatorname{cof}B/\det B\) exactly, where \(B=(X,M;M,C)\) and \(\det B=KW+F\). Thus the two frozen factors of \(J\) cancel before bounding this matrix. The physical density \(j\) along the actual segment, the cutoff and the energy of \(h\) still enter this price. The projected weak source and potential, the complete first weak test and its jump repair, all other Gauss terms and the outside cells have their separate contributions.

## Inputs and reproduction

Run the [consumer](r508_physical_material_integral/r633_compact_angular_adjoint_return.py) with a directory containing the following original inputs. Its output gives one JSON line per cell including bounds on the trial residual and on the inverse correction.

| Local input | Original member SHA-256 | Provenance |
|---|---|---|
| `geo.zip` | `fa010596c75d6e4fb28e862ee9626a988d7e102b8807f6bfd4534ed38d022bec` | Actual material coefficient budget, artifact 16225684784 |
| `two-tests17.zip` | `7323d79f4ef01e686c8cb260d9d1640dd57f913dda0ab103defa5594c5ea3a3c` | Run 48338167897, prepared part 17, artifact 16301137593, `smooth.npz`. All 172 original polynomial entries are present. Component 0 gives the unscaled signed trial. |
| `negative.zip` | `2108bec3c8b78f75db7dc8752d241a73500ddc6a8ff1c4a7482c33875f6afe9a` | Real Gauss clock in artifact 16170227061 |
| `meta.json` | `ebe7a8d8814f1adc95234692ff399f2b63a17087a3a81579466c328a03388c5b` | Original physical field in artifact 16202371315 |
| `jets.bin` | `55b0b023c82f286b2f269be58ff1010c689c61a26b832fe22027914c588e2fe5` | Same physical field |
| `all-clock.ndjson` | `279e53c1f37d8317e61f2ac62dfe4720a554c3f44d3c6eeb85e47e3b2662af6a` | Original metric clock in artifact 16242140711 |

The two central cells were evaluated first. The subsequent sixteen cells consumed the identical input hashes. All 18 rows come from the new return calculation, with the earlier local adjoint source and interface certificates retained.

The canonical sorted 18-row JSON lines use sorted keys and compact separators. Their SHA-256 is `2572f993fd9c748902554e196179e10a8e153cc2d97cd2e35c7fabe558e226b5`.

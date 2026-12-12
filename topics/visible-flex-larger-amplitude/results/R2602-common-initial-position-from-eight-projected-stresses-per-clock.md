# R2602. A common initial position from eight projected stresses per clock

**Numerical implementation of R2590.** Use the high spatial grid for the thirteen positive positions of R2530 B. For the other 25 positive times of R2566 use their own lower-grid positions and Jacobians. The largest square root of the projected quadratic cost at zero in units of $10^{-11}$ is $.857074$ (at $.972$) for the first set and $2.134719$ (at $1/3$) for all 38 clocks. These values include the penalty on the moving linear correction. At zero the reduced and full linear models agree in exact arithmetic.

Here are measured maxima of the same projected costs, square-rooted, after changing a **single** common initial coefficient vector in the $(46,33,27)$ space. The three lengths are relative strengths of smoothing the initial displacement. The two sets of clocks define separate experiments. The entries only bound the cost from below in the exact projected model, and are themselves floating point outputs. Small entries can conceal components orthogonal to every test. No physical error estimate for a changed initial surface is inferred from this table.

Clock count|Length|Retained directions|$\mu=10^{-3}$|$10^{-5}$|$10^{-7}$|$10^{-9}$|$10^{-11}$
---:|---:|---:|---:|---:|---:|---:|---:
13|.002|104|.36970|.21991|.08225|.02717|.00234
13|.025|104|.40706|.24213|.12274|.06112|.05020
13|.2|97|.55064|.43099|.28605|.19794|.07481
38|.002|304|1.41452|.86598|.36371|.07653|.00411
38|.025|303|1.46641|1.10239|.42172|.21748|.03869
38|.2|288|1.91585|1.46793|1.34605|.68485|.35966

**Construction.** For each clock whiten the eight projected test coordinates by the eigendecomposition of $K$, flooring its eigenvalues at $10^{-10}$ times the largest. Stack the resulting tests. Give the physical initial field the squared norm formed by the discrete mean of the squared Fourier amplitudes of position, first and second material derivatives, scaling the derivative orders by $\ell$ and $\ell^2$ respectively. Count the mixed second derivative twice in the square. Use the regular polar tangent and flat polar Hessian on the disk. The implementation adds $10^{-12}I$ to each of the radial normal blocks on the effective coefficients. This gives a positive matrix $M$ and a constrained inverse $R$ on the zero waist row.

Writing $A$ for the stacked whitened initial Jacobian, the minimum-penalty displacement at fixed response is in the range of $RA^T$ by orthogonality. For unit eigenvectors $v$ of $ARA^T$ with eigenvalues $\sigma^2>0$ the vectors $RA^T v/\sigma$ are $M$-orthonormal. In the table retain eigenvalues above $10^{-13}$ of the largest, write $x$ in this basis, and take up to 24 reweighted solves on
$$
 \left(\frac{\sum w_t \|a_t-A_t x\|^6}{\sum w_t}\right)^{1/3}+\mu\|x\|^2.
$$
Here $a_t$ is the whitened projected discrepancy, $A_t$ includes the basis transform, and the weights are 2.5 at the thirteen higher-grid times and one elsewhere. Keep the least objective from the current iterate and the first twelve dyadic step sizes toward the weighted solve. No optimality is needed for the measured attainable values.

For the 38-clock run with $\ell=.025,\ \mu=10^{-7}$ the sampled norms of the initial position change, both first derivatives and all three second derivatives respectively are below $(1.974\cdot10^{-8},2.543\cdot10^{-7},7.756\cdot10^{-7},3.878\cdot10^{-5},7.653\cdot10^{-6},3.348\cdot10^{-5})$. Smaller penalties can increase the second derivatives sharply. The physical-prices workflow tests a two-term update of the original nonlinear Gram equations to test the gap between the projected and actual costs.

**Reproduction.** In each group columns give partition, state NPZ SHA-256, artifact ID and ZIP SHA-256. The three smoothing lengths appear in increasing order. Each state contains the full physical displacements, including all reporting digits.

[Program and inputs](https://github.com/Rogerhu12/math-research-public/blob/aaa35ffa69030b7267e3e535b99a6767a4203673/.github/workflows/larger-6b811939-projected-physical-stresses-across-thirty-eight-fixed-metric-clocks.yml) · [Public run 48954758389](https://github.com/Rogerhu12/math-research-public/actions/runs/48954758389) for the eight tests per clock.

~~~
0 6f0d2ecfe3143f26d1b7184d3315116ae750cdd02d4336841f763431f61f6ee2 16608769436 0e26bd9d149041feccacf4ada07f838794b1137552bca1982e0f48cc2376868d
1 4cdab84f4299dd4a4f47d03906153cfc3cd85307a92a34d322596fc850abd985 16608228675 7902f49d4cac0f3896b4d4715d6129f71a22eeb4514818123e95057e964c73b5
2 b0c556290ac613ff3220c50c2604badec3a5ca7e909b2740642f63c93315f6be 16608353368 eba727a2f0bb0c771d4be2220dee05dc446f1b5eef7a99b948cbdfc09954cd9e
3 fab42c624fda1646715ee85b9b89c70512922006f1ec1b9a260ca1e863d52515 16609605310 a718a8a1b360a77c719cee96ccc12bce1c9c45d913f00aeb8d1b6098396cd7e8
4 3bd68e01cb2ed1fa49abc14ec459470f512376867c52be3d2318c008d84ee2f6 16608949387 f23b0b991e506cc91cb2b43caf9b805345566ba5e45319bb401cc6f83b3437f8
5 37780abbf7bc25719779dbb46e9dede8db13fdb7e77ac288bd314249bab549a9 16609770584 dfcc7e39aa507c94d0dd282668266b20e1f8bcd3c53a3b561e07b59fc222d6ae
6 00724466437eeac5731d19610327bdc3d91af12ff6b894c11649eb0c1f9d173b 16609496019 436e2843d602328e684400a58b0152b8144ad929da221b14ccdefd92612c820d
7 d656458672b579b968547566c57b0dde2286636c1dc95be315d3d6f11a3fbc2f 16609855750 32bd9b8f911fac57171932eb9a75c4a48d2684089181a048361307248a727b19
8 0fb20b38ee41936c8a2d88aebf25b84265baecfbb6660b4dcb04267969c99d64 16610235075 a2fa271b064a9476322f92be02238ca19b27fce81db485b38094c8176473d93b
~~~

[Program and inputs](https://github.com/Rogerhu12/math-research-public/blob/574c160c070bab673604172f74b8f9194028d907/.github/workflows/larger-6b811939-initial-metric-on-the-thirteen-high-resolution-material-spheres.yml) · [Public run 48957378424](https://github.com/Rogerhu12/math-research-public/actions/runs/48957378424) for the thirteen-clock fit.

~~~
0 f19175452b6b8087a9142e28738c777c4b7520ebad3ccb50e8a4c3740fbcdd9e 16610550196 b1a55f3245848045396ea12b589e471657c5f719fb35dd0b5ea0c96e73b6739a
1 93ab1c92aa8c79e6d5a0780660e3862c1364671b7b27f33243cf90d8dc21987d 16609901978 5f6b42b6b5c4cfd967527c0bf5b64a7b76ed08a410c3456915afc9adcb4b1fdf
2 c770af1256620cd0f6672b06e67949cc488e95606b863a6395ab188e44904728 16609842935 1b5166daa1a4f5906627d094b94dda66559da0a25b8c93cfc515836a08250e1a
~~~

[Program and inputs](https://github.com/Rogerhu12/math-research-public/blob/bacf1a8e5329f17cc90d6678c6ce47118d1d3b45/.github/workflows/larger-6b811939-coupled-physical-stresses-on-the-entire-second-mesh.yml) · [Public run 48957677926](https://github.com/Rogerhu12/math-research-public/actions/runs/48957677926) for the entire second time mesh.

~~~
0 82dd860aa8fcc127755858c08bab417a84a3400664e5a6bf330254418433a5c8 16609558916 3aa9c42e82b94de222f39c535fb1c5448a96ec99aed26d8a0c3f45181565784b
1 e139b3f83c35e5eff612991709d94018da2f525166afae2d136287266bfd6b70 16609709492 466da8042ef5b359a2b2ac31a14628efcc47978427fa81b6974bd37155964fd7
2 0360918970753b8f6e6e4aaa471df9807024f1b5eb7b23421b86f8115bd6c921 16610071961 1ae2f38650fdaed28b25388c5313e27fb1ab596d33fe8d2a9bfbbc6e232a0b37
~~~

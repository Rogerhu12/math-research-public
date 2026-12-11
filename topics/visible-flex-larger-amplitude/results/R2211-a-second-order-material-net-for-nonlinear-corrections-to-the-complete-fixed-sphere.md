# R2211. A second-order material net for nonlinear corrections to the complete fixed sphere

The same R2167 sphere with fixed $g_*=F_0^*e$ admits four continuous spatially $C^2$ corrections and a continuous convex mixture. All have whole-domain Gram error $<.998$ ppm, reach $>.330796$, $\delta_{\rm mat}>.6633335$ and $\delta_E>.0650335$. On 263 physical times all five peak at $5/256$. The same-run independent baseline is $1.635578407$ ppb. Four successive meshes give $1.572715496,1.527682981,1.490169659,1.426946485$ ppb, and the mixture gives $1.426946757$ ppb. Its independent score improves at 249 times and ties the other 14. The grid evidence remains above $.01$ ppb.

Let $S$ be one current R2167 surface, $\kappa=3.023$, and write $d,h,k$ for uniform bounds on an ambient displacement's first, second and third derivatives. The latter is an essential bound for the piecewise cubic fields, whose Hessians are Lipschitz. On R2203's finite material net of covering radius $\ell$ compute its squared-tangent distortion $g_P$ relative to $S$ and an upper bound $\theta_P$ for $|v\cdot D^2U[a,v]|$ over unit tangents at each node. The Frobenius norm of the tangential tensor symmetrized in the two $v$ slots suffices. The whole-surface distortion is at most
$$
g_P+\ell\{2\kappa(2d+d^2)+2(\theta_P+dh)\}+\ell^2(k+3\kappa h).
$$
Indeed unit parallel vectors along any unit-speed path have ambient derivative of norm $\le\kappa$. Transport the three tangent slots back to a net point. Their changes and the change of Hessian enlarge the trilinear bound by at most $(3\kappa h+k)s$ at distance $s$. Differentiate $|(I+DU)v|^2-1$ and integrate from $0$ to $\ell$. This uses no derivative of the surface curvature. For Fourier words $k\le\sum|c_j|\,|\xi_j|^3$. For cardinal cubics it is bounded by the square root of the sum over all ordered triples of the squared suprema of vector third differences divided by the sixth power of mesh width. Differentiation of cardinal splines and their positive partition of unity give this bound globally, including support boundaries.

Use the smaller of this bound and R2203's first-order bound. If the three base spectral weights sum to $s$, R2171's two signed vertex tests and R2150's zero vertex give the sharper actual base error $[380(1-s)+869s]$ ppb; the upper and lower tests are convex combinations with the original $J$ of weight $1-s$. R2203's continuous segment rule now uses the resulting allowance to $.9979$ ppm. Mix the safe stage positions by weights proportional to $\exp(-(\mathrm{score}-\min\mathrm{score})/.006)$ on the two design grids, with the exponent truncated at $-700$. Each ambient derivative has norm $\le900\cdot10^{-9}$, so the negative Gram variance of the mixture is at most $.00081$ ppb relative to the base. R2195's position and reach transfer applies to all these actual fields.

[Fixed source and parameters](https://github.com/Rogerhu12/math-research-public/blob/bead081e26ee1f37bf3b9eaf579cf17cc35b4818/.github/workflows/larger-6b811939-projected-hessian-material-net.yml) · [Run 48897394018](https://github.com/Rogerhu12/math-research-public/actions/runs/48897394018). The independent grid is $(241,171,173,.683)$. Ordered uncompressed JSON SHA-256.

```
ab3aa1e485a40181192de49ffe3ef754dd5cbc55665e8e844ae3d10c3d986066
008015919c995ca19e8ae5b1e1a86006a845f8a54bda51d498ea0c29a2329a1b
535efe91eb76a8f896597be32a745a8a93d75f6b5786a60dd1dbea9dec65d2b1
408ba51394e695c5ae7051e2ae0dbf2d9394a56477db30a00c433d8294710ca8
a9d8e91207f78d9cabb1116629c8ce1c21d47e0f0b61ad7dd773f7d5127ba86b
ba3ef319f89c06ff58b9279ab049b0034a5a4a0f8cebfe61f4d326fae568e6b2
71a6b7f7f6fd553c36e73754e0bf9d1c99d51a269a0c3b18123e27dde73772ee
a26f1bc474920d2b35f9a5564a3a21fb6b2967dd42dd03053fe61bea4528655d
4658897a50f0812f356d0de66235c984111fa5a5373b4605f8e49a3e1485579b
02ea10b5323e0c4ac3b6c314cd20a20d408c1e7b7cf5e9d552f820ef89081dca
6c5d30cedd31c164f22928dea7790e10ecf8671965bcd17e8f22479d52180ba3
7bfccbf839cf9dc16cac63460b8671cead87f91e2e8029896666fc2d3d890106
```

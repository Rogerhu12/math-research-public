# Two spatial and conormal boundary tests on the first enclosed conformal polar reference

Official run 47478259882, job 145542771584, completed on December 5. At relative metric tolerance $10^{-6}$ and curvature budget $1/.36$, two joint boundary tests returned rigorous lower ratios $0.95459185$ and $0.97476139$ for the specified measured rim polygons. A ratio greater than one would contradict the tolerance and curvature budget. These two tests allow the specified height $H=1.65$.

The reference is the compact positive conformal change selected from run 47470700809, SHA-256 `e4831c20135c28a3692ae51785a4b6c008b25027b9533202df8feb5df26bff46`. Its two hard collars match the original metric and its conformal modulus is unchanged. Each computation recovered its earlier divergence-free vector stream and added a new three-component conormal test. The two spatial rims use the half-length large shoulder and the physical nonround polar disk with $b=1.0726640446073425$, $q=0.5147716563010207$, $h=0.7896890059432246$. The signed numerator incorporates both actual Cartesian positions and outward material conormals. Each denominator uses directed radial and angular enclosures of the curvature, flux mismatch, and tolerance terms. [Joint boundary inequality](../results/R939-two-registered-spatial-rims-determine-the-best-upper-metric-bound-of-any-annular-filling-through-divergence-free-vector-fluxes.md)

| Quantity | $12\times32$ | $24\times64$ |
|---|---:|---:|
| Position pairing | .9022727000 | .9186977357 |
| Conormal pairing | .0229023634 | .0230415592 |
| Directed upper budget | .9691839073 | .9661228903 |
| Directed lower ratio | .9545918544 | .9747613934 |
| Final quadrature ratio before the directed enclosure | .9753293543 | .9853210204 |
| Implied upper pole height with the remaining pose fixed | 3.849898546 | 2.893085501 |
| Gradient difference | $5.63\,10^{-9}$ | $9.45\,10^{-9}$ |

The pole-height upper endpoints are rounded outward. Each layout also saves its full linear response to a rigid rotation about the marked pole and a translation of the cap. The spatial/conormal boundary error coefficients are respectively $.807619/.035430$ and $.764765/.030907$ when rounded up. The formal lower ratios refer to the declared 4096-vertex measured polygons. A 393-label independent comparison to the 16384-source-angle data differed by $4.09\,10^{-7}$ in position and $4.21\,10^{-6}$ in the tangent. A strict test on the continuum Cauchy donor would require uniform transfers of both boundary functions. These results do not certify a spatial filling.

The artifact is `15916340674`, 594772 bytes, SHA-256 `7f3034b571d1f5feee25f52c41fee031105757ea961034179c11aebed075625e`. The coarse pair of full vector fields is `joint-hard-spatial-and-conormal-flux-0.npz`, 267635 bytes, SHA-256 `f1cfd7450b6a21002ff336f33f42dadaa26c4c6ca274ef580fda7d75f7e8efcf`. The fine pair is `joint-hard-spatial-and-conormal-flux-1.npz`, 322702 bytes, SHA-256 `a07c202853fa9a066bd5f5220d16fb3dbfb572d55212390b50cde2f2f903ace6`. The official source blob is `21f4d888e0d58f0852f9ea8c0af7b2eba85e150d`, the checked input SHA-256 is `0e1612c04cdabd7667df8cd3203398dddb27cb52087dcd9783f755dbe4d8e136`, and the trigger is `e4cad9aa22f0fd513999b3c39a977456ffa6308c`. [Official calculation](https://github.com/Rogerhu12/math-research-public/actions/runs/47478259882)

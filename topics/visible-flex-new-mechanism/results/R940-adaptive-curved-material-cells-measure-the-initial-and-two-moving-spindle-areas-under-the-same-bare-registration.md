# Area on identical bare material cells of three spindle surfaces

Run [47635064292](https://github.com/Rogerhu12/math-research-public/actions/runs/47635064292), job 146036187649, compares the initial object with physical anchors 3 and 8 of family 3a153db089c398311cd9c44112db3901dfd3af3c at times 0.4297180823948236 and 1. It evaluates all three surfaces at identical bare material parameters. The independent material optimizations used for earlier Gram tests therefore introduce no quadrature displacement here.

On a material cell $C$ choose a unit vector $n_C$. With the boundary orientation induced by $N$ the area identity is

$$
 A(C)=\frac12n_C\cdot\oint_{\partial C}(X-O)\times dX+
       \frac12\int_C|N-n_C|^2\,dA.
$$

The choice of the fixed origin $O$ cancels on the closed boundary. The identity follows from Stokes' theorem and $1=n_C\cdot N+|N-n_C|^2/2$. The implementation compares Simpson integration of this expression with direct Simpson integration of the surface density. A smooth positive vertical speed $1+cB(z)$ changes the area by the exact tangential cofactor at every sampled point and translates the upper hard cap rigidly. The fixed hard contribution 3.820588076184087 is included in the normalization.

The three stages contain 864, 3456 and 6816 cells. The final stage refines the largest observed disagreements and brings each of the three surfaces to 27852 distinct evaluated nodes. Values below are relative area differences in parts per million, before applying any height correction.

| Cells | Anchor 3, curved | Anchor 3, direct | Anchor 8, curved | Anchor 8, direct |
|---:|---:|---:|---:|---:|
| 864 | −56.1844 | −46.2800 | 50.5817 | −337.1231 |
| 3456 | −45.5168 | −63.9548 | 67.8957 | 83.4148 |
| 6816 | −46.9568 | −40.7312 | 71.8626 | 67.3754 |

The final curved/direct scalar roots for $c$ are 0.0006508834361 and 0.0005645924247 at anchor 3, and −0.0009658263563 and −0.0009054912926 at anchor 8. At the curved-rule root the direct-rule residual is +6.225724 and −4.488943 ppm respectively. At the direct-rule root the curved-rule residual is −6.225706 and +4.488836 ppm. These are independent numerical quadrature comparisons. The reported parameters were left outside the physical family. The adaptive rankings give no directed error bound.

The same evaluation finds signed curvature ranges [−3.769753499, 3.587610543] and [−4.894355707, 3.110546990] on the final two meshes. In particular the terminal negative peak lies beyond the absolute curvature found by the earlier full contact-taper sampling. The archive includes all source coordinates, surface jets, signed curvatures and subdivisions.

Source 877951a93c59231b36d81bad1a72156af4fc8522, configuration 6a98d67617a0626d3de56b965f846e205a65f780, trigger cf9ab5b087a0c486547df93d7b0814cce528bc3e. Execution including import took 346.277865263 seconds. Artifact 15982626196 is 13509341 bytes, SHA-256 e95cac7f751f19d041fcab088bc352a04f9df082e02673fe6f8c5a1412f3f3ae.

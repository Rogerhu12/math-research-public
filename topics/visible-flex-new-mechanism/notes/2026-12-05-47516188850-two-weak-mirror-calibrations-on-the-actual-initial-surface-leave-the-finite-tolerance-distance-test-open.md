# Two weak-mirror distance calibrations on the physical initial annulus

The later reflection would exchange the two orthogonal marked pairs on the initial annulus. The explicit strong mirror joins its pair in length $1.6577265286$. A scalar potential on the same initial annulus gives the weak-pair lower bound $|f(B)-f(A)|/\|df\|_{L^\infty(I_0^{-1})}$. If that lower bound exceeds the strong arc length by a factor $\sqrt{(1+\epsilon)/(1-\epsilon)}$, the fixed initial metric fails the reflection condition at error $\epsilon$. The weak mirror itself has length $1.6953326957$, exceeding the strong arc by $0.0376061671$. This difference between specific curves can test exact reflection by agreement on the marked polar disk. A finite-tolerance distance comparison also needs a lower bound over all connecting paths.

The true initial immersion was restored from run 47512733808. Its lower marks are on the native shoulder at $s=.045$, its upper marks on the nonround isometric cap at $\alpha=.723$. Both selected rays retain their physical material labels. The finite distance program evaluated $d f^T I_0^{-1}d f$ on three layouts with graded radial cells and included the hard boundaries. Two different clamped radial quintic and even angular bases were fitted with twelve initial gradient directions, four directional passes and one further exchange of up to 170 spatial sites per basis. Both fits use the same strong curve and weak endpoints.

| Potential | Weak trace gap | Maximum sampled gradient after exchange | Global gradient bound needed at one ppm | Weak distance if the sampled maximum were global |
| --- | ---: | ---: | ---: | ---: |
| Six even angular terms | 1.6643420692 | 1.0380592843 | 1.0039897270 | 1.6033208261 |
| Nine even angular terms | 1.6673939741 | 1.0921767979 | 1.0058307434 | 1.5266703864 |

The sampled gradients already exceed the permitted bounds for both potentials. Neither one establishes a single-tolerance obstruction for this initial metric. The calculation is independent of the two-boundary Dirichlet-to-Neumann test and leaves the shortest weak connection undetermined.

## Reproducibility

GitHub Actions run [47516188850](https://github.com/Rogerhu12/math-research-public/actions/runs/47516188850), job 145662148129, ran the scientific calculation in 338.7462 s. The trigger was `8d910132f88abd31ecf9549f249f62d59cff7d37`, the source blob was `0dfa78e1d5f1247a61460047c0ad55b8f227416f`, and the configuration SHA-256 was `0839c1ff73f1250588fa97cecacc4f9a85aa510b918a78bdbada527c9544cb00`. Artifact 15931376353 contains three sampled initial tensors and four reconstructible potentials, 1,301,027 archive bytes, SHA-256 `0777ba8af732f0cc7f34036639ef257ffc4fe57ec068aebbb2cadd4d5c4f2042`. All four previous tested potentials, including the two before exchanging spatial sites, are preserved.

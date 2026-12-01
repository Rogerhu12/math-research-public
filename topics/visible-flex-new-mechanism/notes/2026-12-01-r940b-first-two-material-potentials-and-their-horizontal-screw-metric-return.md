# B0 sphere after the two material-potential fits

The run started from the completed B0 state in [46602864121](https://github.com/Rogerhu12/math-research-public/actions/runs/46602864121). It fitted the two material potentials to the true velocity plane, recovered the horizontal screw metric on the marked sphere, and tested the resulting positions and local Cartesian corrections. The input, the reference metric and the initial physical shape are the ones in the published B0 driver at commit `fa194c6d96f0bef17809427ff8acf4918d83d2c4`.

| Returned trajectory | Local spatial updates in this run | Worst measured relative metric error | Largest measured $0.1D_{\rm samp}|\kappa|$ | Largest signed ball defect | Two-component material lower reading divided by sampled initial diameter |
| --- | ---: | ---: | ---: | ---: | ---: |
| Previously selected trajectory | 0 | 0.05057321314683416 | 0.9891793072428968 | −5.0349664435621964e−11 | 0.008183542613922712 |
| Exploratory design 3221 | 2 | 369.01983611638593 | 1787567.713235764 | 1.0501033192546771 | 0.18950828186596888 |

The selector accepted zero new physical trajectories. The two local updates belong to design 3221. The signed contact defects use the code's squared-distance convention. The three finite rules use 48/66/91 radial divisions and 67/97/137 angles before inclusion of the inherited labels. The finite amplitude denominator is the measured initial diameter. The computation gives neither a continuous upper bound for that diameter nor a full-surface upper bound for material displacement. It leaves the fixed-metric, reach, material-motion and unlabelled-image qualifications open.

The official job completed on 2026-12-01 at 08:44:11 UTC. Its new exclusive scientific time was 949483845653 ns. The parent recorded 485845235713 ns. Artifact `15465964731` has 101165 bytes and SHA-256 `5de83ce2ed4f19223379cec54e71fb906b675293025d487ff3a4c58f2d27c0ab`. [Run 46607149122, job 142502704882](https://github.com/Rogerhu12/math-research-public/actions/runs/46607149122/job/142502704882)

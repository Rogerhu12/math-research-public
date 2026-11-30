# Twelve meridional shape changes on the fixed retimed surface

The implicit meridional solver accepted 12 spatial changes in 172 finite trials, starting from the preceding 16-change surface. All 28 changes belong to the same fixed material `800ba02b033bfbff951208eb99f47e5c8c5e250292fad1b28f4d6ddecd1e89bb`. At each trial the meridional directions satisfied three discrete endpoint moment equations at each of the 39 interpolation angles. The resulting shared position field defined the surface whose six jets and metrics were measured. All twelve centered derivative checks passed, with largest reported normalized error $3.424\times10^{-8}$. The two training grids determined acceptance. [Public run 46412127330](https://github.com/Rogerhu12/math-research-public/actions/runs/46412127330)

| Independent observation | Initial | Final |
| --- | ---: | ---: |
| Peak relative Gram eigenvalue error | 0.94773127 | 0.92121904 |
| Peak absolute principal curvature times required radius | 2.81474746 | 2.58617418 |
| Least squared normal-ball clearance | −0.05051966 | −0.04779007 |
| Antipodal whole-mesh separation, sampled source to entire opposite mesh | 0.79435001 | 0.79324151 |
| Whole initial-phase diameter for this candidate | 3.18467810 | 3.20141872 |
| Largest relative excess of inward-ball centers plus two radii over the same phase diameter | 0.04750855 | 0.05028844 |

The final independent radial Gram error was $-0.92071976$ at $(y,p,\beta)=(0.52173913,5.68026689,0.56548668)$. The mixed error reached $-0.60277407$ at $(0.28260870,3.27394060,1.57079633)$, and the angular error $-0.19504503$ at $(0.52173913,2.60551663,3.14159265)$. The seam discrepancy stayed below $2.28\times10^{-13}$ and no duplicate vertex was observed. The curvature and normal-ball requirements still fail, the sampled macroscopic motion is below $0.3D$, and the three metric errors remain far from the requested tolerance. The solver reports no continuous qualification.

The run completed successfully at 11:51:21 UTC on 2026-11-30, job `141825460591`, commit `11e7d7c29611da22fc4e2d0bc35163cc155d81b4`. It recorded 7,897 new scientific units and 360,410,498,609 exclusive scientific nanoseconds. The artifact `15375382032` contains 1,478,020 bytes, SHA-256 `9924230a34e9732c6f631484fa095f62d709b312869f5f9d68a8e88f9d094768`. It holds the final 50-dimensional control vector, the shared spatial position coefficients, both training histories and the independent registered partners.

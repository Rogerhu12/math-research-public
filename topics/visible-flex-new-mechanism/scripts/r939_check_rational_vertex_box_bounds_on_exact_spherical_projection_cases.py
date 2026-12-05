"""One deterministic exact check of the new local rational projection helper."""
import argparse, hashlib, json, time
from pathlib import Path
from fractions import Fraction as F
import r939_bound_affine_projection_angles_from_actual_vertex_enclosures_with_exact_rational_polygon_extrema as bound


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    start = time.perf_counter_ns()
    true = ((F(1), F(0), F(0)),
            (F(99,101), F(20,101), F(0)),
            (F(99,101), F(0), F(20,101)))
    assert all(bound.dot(v, v) == 1 for v in true)
    zero = ((0,0,0),(0,0,0),(0,0,0))
    shifts = [zero,
              ((F(1,10**6),0,0),(0,-F(1,10**6),0),(0,0,F(1,10**6))),
              ((0,F(1,10**7),0),(0,0,0),(-F(1,10**6),0,0))]
    split = [((1,0,0),(F(1,2),F(1,2),0),(F(1,2),0,F(1,2))),
             ((0,1,0),(0,F(1,2),F(1,2)),(F(1,2),F(1,2),0)),
             ((0,0,1),(F(1,2),0,F(1,2)),(0,F(1,2),F(1,2))),
             ((F(1,2),F(1,2),0),(0,F(1,2),F(1,2)),(F(1,2),0,F(1,2)))]
    records = []
    for case, displacement in enumerate(shifts):
        V = tuple(tuple(a+b for a,b in zip(v,d)) for v,d in zip(true,displacement))
        errors = tuple(sum(abs(x) for x in d) for d in displacement)
        assert all(bound.dot(bound.subtract(v,w),bound.subtract(v,w)) <= e*e
                   for v,w,e in zip(V,true,errors))
        proof = bound.face_box_certificate(V,errors,1,bits=80)
        assert proof["status"] == "certified"
        n = proof["oriented_normal"]
        # Every point of this affine plane has n dot y = n dot V[0].
        # The maximum squared norm on its triangle is attained at a vertex.
        # Radial projection onto the unit sphere thus gives this exact maximum
        # of 1-(n dot N)^2/(n dot n), attained at a longest vertex.
        maxnorm = max(bound.dot(v,v) for v in V)
        exact_sine2 = 1-bound.dot(n,V[0])**2/(bound.dot(n,n)*maxnorm)
        assert proof["sine_square_upper"] >= exact_sine2
        assert proof["energy_factor_upper"]**2*(1-exact_sine2) >= 1
        if case == 0:
            exact_plane_distance2 = bound.dot(n,V[0])**2/bound.dot(n,n)
            # On the exact inscribed triangle, maximal sphere distance is
            # bounded by 1-distance(origin,plane).
            assert bound.sqrt_bracket(exact_plane_distance2,80)[0] > 1-proof["distance_upper"]
        refined = bound.face_box_certificate(V,errors,1,regions=split,bits=80)
        assert refined["status"] == "certified"
        assert refined["sine_square_upper"] >= exact_sine2
        same = bound.oriented_adjacent_face_test(proof,proof,80)
        assert same["status"] == "certified"
        opposite = dict(proof,oriented_normal=tuple(-x for x in n))
        flipped = bound.oriented_adjacent_face_test(proof,opposite,80)
        assert flipped["status"] == "not_certified"
        records.append(dict(case=case,proof=proof,refined=refined,
                            exact_sine_square=exact_sine2,same_orientation=same,
                            opposite_orientation=flipped))
        print("RATIONAL_VERTEX_BOX_CASE "+json.dumps(dict(case=case,
              sine_square_upper=float(proof["sine_square_upper"]),
              exact_sine_square=float(exact_sine2),
              energy_factor_upper=float(proof["energy_factor_upper"]),
              exact_inequalities=True)),flush=True)
    thin = (true[0],true[1],(F(999999,1000001),0,F(2000,1000001)))
    assert all(bound.dot(v,v)==1 for v in thin)
    thin_face = bound.face_box_certificate(thin,(0,0,0),1,bits=80)
    assert thin_face["status"]=="not_certified" and "distance_upper" in thin_face
    stencil = bound.stencil_face_certificate(thin_face,true,(0,0,0),bits=80)
    assert stencil["status"]=="certified"
    n = stencil["oriented_normal"]
    exact_thin = 1-bound.dot(n,thin[0])**2/(bound.dot(n,n)*max(bound.dot(v,v) for v in thin))
    assert stencil["sine_square_upper"]>=exact_thin
    assert stencil["energy_factor_upper"]**2*(1-exact_thin)>=1
    records.append(dict(case="thin_face_with_balanced_external_stencil",
                        failed_direct_bound=thin_face,proof=stencil,exact_sine_square=exact_thin))
    coarse = ((F(1),0,0),(F(3,5),F(4,5),0),(F(3,5),0,F(4,5)))
    assert bound.face_box_certificate(coarse,(0,0,0),1)["status"] == "not_certified"
    # A degenerate band polygon still has exact endpoints.
    value,_,_ = bound.polygon_quadratic_max(0,F(1,3),F(1,4),(1,0,1))
    assert value == F(1,16)
    result = dict(status="complete",cases=records,
                  degenerate_band_maximum=value,coarse_bound_not_certified=True,
                  scientific_wall_ns=time.perf_counter_ns()-start,
                  new_spindle_points=0,new_pdes=0,new_models=0)
    target = args.out/"verification.json"
    target.write_text(json.dumps(result,default=lambda x:str(x) if isinstance(x,F)
                                 else x,indent=2)+"\n")
    digest = hashlib.sha256(target.read_bytes()).hexdigest()
    print("RATIONAL_VERTEX_BOX_COMPLETE "+json.dumps(dict(status="complete",
          cases=len(records),scientific_wall_ns=result["scientific_wall_ns"],
          bytes=target.stat().st_size,sha256=digest)),flush=True)


if __name__ == "__main__":
    main()

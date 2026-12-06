"""Pay one closed R422 parameter cell after its genuine polar crossing."""
import bisect
import json
import pathlib
import subprocess


def signed_root_states(script, directory, environment, rows, geometry, sign, end, radii):
    args = [str(x) for x in (script, rows, geometry, sign, end, 4096, 40, 32)]
    run = subprocess.run(["node", *args], cwd=directory, env=environment,
                         capture_output=True, text=True, check=False)
    reached = {}
    for line in run.stdout.splitlines():
        if not line.startswith("row "):
            continue
        row = json.loads(line[4:])
        index = row[0]
        if not (0 <= index <= end and row[1] == radii[index] and row[2]["F"] > 0):
            raise ValueError("nonpositive or mismatched root checkpoint")
        reached[index] = row
    if run.returncode == 0:
        if end not in reached:
            raise ValueError("missing final root checkpoint")
        return reached, None
    # root.mjs prints this enclosure only after all preceding accepted intervals.
    rejected = []
    for line in run.stderr.splitlines():
        try:
            state = json.loads(line)
        except (json.JSONDecodeError, ValueError):
            continue
        if isinstance(state, dict) and {"i","l","F","E","J"} <= state.keys() and state["F"] <= 0:
            rejected.append(state)
    if not reached or len(rejected) != 1 or rejected[0]["i"] < max(reached):
        detail = [s[:300] for s in run.stderr.splitlines() if not s.startswith("data:")]
        raise RuntimeError(f"root sign {sign} failed: {detail[-3:]}")
    return reached, rejected[0]


def pay(result, *, node, parallel, last_obj, dump, working, shared, environment, trial, ann_geo,
        root_geo, rows, radii, weights, requested_end, root_script, scalar_script,
        overlap_script, annular_script):
    tmp = pathlib.Path(working)
    if "archivedRootEnds" in result:
        saved = result.pop("archivedRootEnds")
        if len(saved) != 2 or any(row[0] != requested_end or row[1] != radii[requested_end]
                                  or row[2]["F"] <= 0 for row in saved):
            raise ValueError("archived signed root prefix")
        end = requested_end
        result["rootEnds"] = saved
    else:
        proofs = parallel(lambda sg: signed_root_states(root_script, tmp, environment, rows,
                           root_geo, sg, requested_end, radii), (-1, 1))
        common = set(proofs[0][0]) & set(proofs[1][0])
        if not common:
            raise ValueError("no common verified signed-root ring")
        end = max(common)
        if radii[end] <= .061:
            raise ValueError("root ellipticity stops before the overlap")
        result["rootEnds"] = [proof[0][end] for proof in proofs]
        result["rootRejections"] = [proof[1] for proof in proofs]

    def scalar_file(sg):
        path = tmp / f"scalar-{sg}.json"
        node(scalar_script, rows, root_geo, sg, end, 4096, 40, 32, dest=path)
        return path

    scalar_files = parallel(scalar_file, (-1, 1))
    count = 4
    total = len(weights) - 1
    leaf_files = []
    first_required = None
    attempts = []
    seen = set()
    for target in (".040", ".045", ".050", ".055", ".060"):
        source = {"R422_LAST_ROOT_ROW": str(end), "R422_FIRST_ROOT_RADIUS": target}
        corners = last_obj(node(overlap_script, trial, rows, ann_geo, extra=source))
        if corners["k2"] != end or corners["y2"] != radii[end]:
            raise ValueError("mismatched outer root circle")
        if corners["k1"] in seen:
            continue
        seen.add(corners["k1"])
        if first_required is None:
            first_required = bisect.bisect_right(weights, corners["y1"]) - 1
            if not (0 <= first_required < total and weights[first_required] <= corners["y1"]):
                raise ValueError("uncovered first root circle")
        ring_file = tmp / f"rings-{corners['k1']}.json"
        dump(ring_file, corners)
        summed = [last_obj(node(shared / "scalar-sum.mjs", path, sg, ring_file))
                  for sg, path in zip((-1,1),scalar_files)]
        before = [int(row["scalarGainLower"])-int(cost)
                  for row,cost in zip(summed,corners["required"])]
        step = {"target": target, "y1": corners["y1"], "y2": corners["y2"],
                "preliminary": list(map(str,before))}
        attempts.append(step)
        if min(before) <= 0:
            continue
        if not leaf_files:
            def check_leaves(j):
                start = first_required + (total-first_required)*j//count
                stop = first_required + (total-first_required)*(j+1)//count
                path = tmp / f"leaves-{j}.txt"
                node(annular_script, trial, ann_geo, ",".join(map(str,range(start,stop))), dest=path)
                return j,start,stop,path
            leaf_files = parallel(check_leaves, range(count))
        parts = tmp / "parts"
        parts.mkdir(exist_ok=True)
        def local_transfer(arg):
            j,start,stop,path=arg
            record=last_obj(node(shared/"transfer.mjs",path,start,stop,ring_file))
            record.update(trial=result["trial"],geometry=result["annularGeometry"],total=total,
                          leftBoundary=weights[first_required],rightBoundary=weights[-1],
                          firstRequired=first_required,knots=result["geometryKnots"])
            dump(parts/f"part-{j}.json",record)
        parallel(local_transfer,leaf_files)
        ann=last_obj(node(shared/"cropped-join.mjs",parts))
        if ann["trial"]!=result["trial"] or ann["geometry"]!=result["annularGeometry"] or (
                ann["from"] > corners["y1"] or ann["to"] < result["polar"]["rings"][-1]):
            raise ValueError("insufficient annulus domain or mismatched signatures")
        area=(6*int(ann["overlapIntegralRhoP"])+4)//5
        net=[z-area for z in before]
        step.update(physicalArea=str(area),net=list(map(str,net)))
        result.update(overlap=corners,scalar=summed,preliminaryAreaPrices=list(map(str,before)),
                      annular=ann,physicalArea=str(area),net=list(map(str,net)))
        if min(net)>0:
            if int(result["rim"]["signedRimPrice"])<=0:
                raise ValueError("unpaid rim moment")
            result["trueSignedFirstLower"]=result["rim"]["signedRimPrice"]
            result["circleAttempts"]=attempts
            break
    if "trueSignedFirstLower" not in result:
        result["circleAttempts"]=attempts
        raise ValueError("no strictly paid pair of inner overlap crossings")

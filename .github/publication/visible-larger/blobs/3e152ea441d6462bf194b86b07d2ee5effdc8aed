"""Shared named tables for finite physical conclusions and original measurement identities."""


def leaves(value, path=()):
    # JSON object keys are strings. An integer step is always an array index.
    # Empty containers are values in their own right, including at the root.
    if isinstance(value, dict) and value:
        for key, item in value.items():
            yield from leaves(item, path+(key,))
    elif isinstance(value, (list, tuple)) and value:
        for index, item in enumerate(value):
            yield from leaves(item, path+(index,))
    else:
        yield path, value


def table(items):
    labels = list(items)
    fields = [dict(leaves(items[name])) for name in labels]
    paths = sorted({key for row in fields for key in row},
                   key=lambda p:tuple((0,k) if isinstance(k,str) else (1,k) for k in p))
    all_columns = set(range(len(paths)))
    patterns = []
    pattern_index = {}
    row_patterns = []
    values = []
    for row in fields:
        present = tuple(i for i,path in enumerate(paths) if path in row)
        if present not in pattern_index:
            absent = sorted(all_columns.difference(present))
            pattern_index[present] = len(patterns)
            patterns.append({"absent":absent} if len(absent)<=len(present)
                            else {"present":list(present)})
        row_patterns.append(pattern_index[present])
        values.append([row.get(path) for path in paths])
    return {"row_labels":labels,"column_paths":[list(path) for path in paths],
            "presence_patterns":patterns,"row_presence_pattern":row_patterns,"values":values}


def compact_stage_and_refinement(records):
    stages = records.get("finite_stage_conclusions",{})
    data = {}
    headers = {}
    keep = {"stage","level","design","family","status","score","closed_point_sha256",
            "actual_returned_validation_phases","original_report_sha256","failure"}
    for name, stage in stages.items():
        data[name] = {key:value for key,value in stage.items() if key not in keep}
        headers[name] = {key:value for key,value in stage.items() if key in keep}
    if data:
        records["finite_stage_conclusions"] = headers
        records["measured_stage_values"] = table(data)

    for parent,array in (("frozen_field_independent_refinement","evaluation_levels"),
                         ("frozen_macro_lip_fields","evaluations")):
        independent = {}
        for name,sample in records.get(parent,{}).items():
            if not isinstance(sample.get(array),list):
                continue
            ids = []
            for index,item in enumerate(sample[array]):
                label = name+"#"+str(index)
                independent[label] = item
                link = {"measurement":label}
                if isinstance(item,dict) and "level" in item:
                    link["level"] = item["level"]
                ids.append(link)
            sample[array] = ids
        if independent:
            records[parent+"_measured_values"] = table(independent)


def compact_branch_extrema(records):
    # Group the actual measurements by logical report kind. Numeric phases
    # use the original report's list of physical phase values. The table
    # keeps every other field, including explicit null and empty containers.
    if "actual_level_scientific_conclusions" not in records:
        return
    metrics = records.pop("actual_level_scientific_conclusions")
    kinds = {}
    phase_lists = {}
    for name,values in metrics.items():
        kind = name.rsplit("/",1)[-1].rsplit("-",1)[0]
        phases = []
        phase_number = {}
        if isinstance(values,dict):
            measured = {}
            for label,row in values.items():
                if isinstance(row,dict) and type(row.get("phase")) in (int,float):
                    phase = row["phase"]
                    token = (type(phase),repr(phase))
                    if token not in phase_number:
                        phase_number[token] = len(phases)
                        phases.append(phase)
                    row = {**row,"phase":phase_number[token]}
                measured[label] = row
        else:
            measured = values
        kinds.setdefault(kind,{})[name] = measured
        phase_lists.setdefault(kind,{})[name] = phases
    records["measured_extrema_by_report_kind"] = {
        kind:{"original_phase_values":phase_lists[kind],"measurements":table(group)}
        for kind,group in kinds.items()}

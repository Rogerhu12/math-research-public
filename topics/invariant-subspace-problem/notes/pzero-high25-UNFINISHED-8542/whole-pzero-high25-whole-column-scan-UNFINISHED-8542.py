# Whole p=0, 25 physical residuals. Static incomplete input, never run.
# This component consumes the chart's ordered paid supports. Their complete
# original 33-row pullback and the assignment of physical leaves are separate
# dependencies. It proves the finite member/nonmember question only.

def make_whole_column_scan(runtime, arithmetic, model_kernel):
    tick, remember = runtime["tick"], runtime["remember"]
    zero_poly = model_kernel["zero"]
    labels = (("PB", "PC", "NB", "NC", "kappaE2", "EB", "EC") +
              tuple("HB" + str(i) for i in range(4)) +
              tuple("HC" + str(i) for i in range(4)) + ("Rell",) +
              tuple("P" + str(i) for i in range(6, 14)) + ("N8",))

    def separating_functional(ring, columns, scan, target):
        field = ring.field
        remainder = scan["actualTargetRemainder"]
        row = next(i for i, value in enumerate(remainder) if value)
        # Transpose the sequence v <- v-v[p]*pivot_vector in reverse order.
        # This gives the exact functional producing the chosen free remainder
        # coordinate, also when a later pivot has a smaller row index.
        functional = [field.one if i == row else field.zero for i in range(ring.dim)]
        for pivot_row in reversed(sorted(scan["pivots"])):
            vector = scan["pivots"][pivot_row][0]
            correction = arithmetic["dot"](functional, vector, field.zero)
            functional[pivot_row] = functional[pivot_row] - correction
        for column in columns:
            tick()
            assert not arithmetic["dot"](functional, column, field.zero)
        target_value = arithmetic["dot"](functional, target, field.zero)
        assert target_value == remainder[row] and target_value
        return dict(row=row, coefficients=tuple(functional),
                    targetValue=target_value, completeColumnCount=len(columns))

    def product_target(kernel, entries, frozen_names, data, label):
        # Every entry is an actual finite-algebra factor and its positive-clearing
        # witness. In particular a zero numerator or denominator is preserved.
        ring = kernel.ring
        assert tuple(row["name"] for row in entries) == tuple(frozen_names)
        assert len(frozen_names) == len(set(frozen_names)) and frozen_names
        sources = data["sources"]
        assert tuple(row["name"] for row in entries[-25:]) == tuple(
            "den:" + name for name in labels)
        for row, source in zip(entries[-25:], sources):
            assert row["finiteFactor"] == source.d and row["fractionNode"] == source.node
        values=[]
        products=[]
        def factor(value, origin):
            ix=len(values)
            values.append(dict(index=ix,kind="factor",finite=value,
                               canonical=kernel.lift(value),origin=origin))
            return ix
        def multiply(left,right,origin):
            tick()
            a,b=values[left],values[right]
            value=a["finite"]*b["finite"]
            _,tags,normal=kernel.value_product(a["finite"],b["finite"],value,
                (label,"support-product-including-fixed-power",len(products)))
            ix=len(values)
            values.append(dict(index=ix,kind="multiply",left=left,right=right,
                               finite=value,canonical=kernel.lift(value),origin=origin,
                               completeOrdinaryTags=tags,actualProductReturn=normal))
            products.append(ix)
            return ix
        prefix=factor(ring.one,("chart-projector",))
        for i,row in enumerate(entries):
            tick()
            assert row["physicalOperand"] is not None
            assert row["ordinaryPayment"] is not None
            assert row["scope"] in ("original-p0", "actual-chart", "positive-clearing")
            next_factor=factor(ring.coerce(row["finiteFactor"]),("fixed-entry",i))
            prefix=multiply(prefix,next_factor,("support-prefix",i))
        # 60 = 4+8+16+32. Every square or product is reduced at once,
        # including the ordinary phi and model cofactors of that product.
        power_two={1:prefix}
        for k in (2,4,8,16,32):
            power_two[k]=multiply(power_two[k//2],power_two[k//2],("square",k))
        target=power_two[4]
        for k in (8,16,32):
            target=multiply(target,power_two[k],("accumulate",k))
        assert values[target]["finite"]==values[prefix]["finite"]**60
        return dict(support=values[prefix]["finite"], target=values[target]["finite"],
                    entries=tuple(entries), power=60, literalOperands=values,
                    allOrdinaryProducts=products,prefixIndex=prefix,targetIndex=target)

    def scan_chart(kernel, data, entries, frozen_names, label):
        ring = kernel.ring
        assert tuple(data["labels"]) == labels
        assert len(data["sources"]) == 25 and 1 <= ring.dim <= 60
        assert ring.name == "position_Z" and ring.degree == 6
        assert len(ring.basis) == ring.dim
        numerators = tuple(f.n for f in data["sources"])
        basis = tuple(ring.basis)
        coords, records = [], []
        # Materialize and verify each column before a single member target is
        # passed to elimination. Bounds never depend on rank or support value.
        for i, numerator in enumerate(numerators):
            for j, basis_element in enumerate(basis):
                tick()
                value = basis_element*numerator
                vector = tuple(ring.coords(value))
                assert len(vector) == ring.dim and ring.from_coords(vector) == value
                _, tags, relation = kernel.value_product(
                    basis_element, numerator, value, (label, labels[i], j))
                coords.append(vector)
                records.append(dict(source=i, basisIndex=j, sourceNode=data["sources"][i].node,
                                    actualBasis=basis_element, actualNumerator=numerator,
                                    actualProduct=value, coordinates=vector,
                                    ordinaryModelTags=tags, fullProductReturn=relation))
        columns = tuple(coords)
        assert len(columns) == len(records) == 25*ring.dim
        remember("ALL_25_TIMES_DIMENSION_COLUMNS_BEFORE_SCAN",
                 dict(chart=label, dimension=ring.dim, labels=labels,
                      basis=basis, allNumerators=numerators, columnRecords=records))
        support = product_target(kernel, entries, frozen_names, data, label)
        target = support["target"]
        target_coordinates = tuple(ring.coords(target))
        scan = arithmetic["linear_columns"](columns, ring.field,
                    (label, "one-full-25-column-scan"), target_coordinates)
        assert len(scan["completeScans"]) == len(scan["scanRanks"]) == len(columns)
        assert len(scan["pivots"]) == scan["scanRanks"][-1]
        membership, separation = None, None
        if scan["member"]:
            membership = kernel.field_column_identity(numerators, basis,
                scan["memberColumnTags"], target, (label, "fixed-power-member"))
        else:
            separation = separating_functional(ring, columns, scan, target_coordinates)
        result = dict(chart=label, field=ring.field.field_id, dimension=ring.dim,
                      ordered25Labels=labels, finiteSupports=support, allSources=data["sources"],
                      allColumns=records, allColumnCoordinates=columns,
                      target=target, targetExponent=60, scan=scan,
                      member=scan["member"], finiteMembership=membership,
                      nonmemberDual=separation, ordinary33Return=None)
        remember("WHOLE_PZERO_COMPLETE_ACTUAL_25_COLUMN_QUESTION", result)
        return result

    return dict(labels=labels, scan_chart=scan_chart)

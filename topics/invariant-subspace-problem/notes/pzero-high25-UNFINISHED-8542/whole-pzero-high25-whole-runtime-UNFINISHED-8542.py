# Whole p=0 input runtime: small exact profiles, complete proof object registry,
# deterministic graph stream hashing. Static, unregistered and unexecuted.
# START is supplied by the sole entry, whose first executable clock precedes
# flint/source imports. All operations here are inside the SAME 900-second cap.

def make_whole_runtime(start_ns, clocks, limits, flint, streams, module_pins):
    time,resource,signal=clocks["time"],clocks["resource"],clocks["signal"]
    sys,json,hashlib,types=streams["sys"],streams["json"],streams["hashlib"],streams["types"]
    assert limits==dict(innerSeconds=900,addressSpaceBytes=6*1024**3,outerSeconds=960)
    assert resource.getrlimit(resource.RLIMIT_AS)==(limits["addressSpaceBytes"],)*2
    deadline_ns=start_ns+900*10**9
    records,stages,contexts,idempotents=[],{}, {},{}
    total_output=[0]
    runtime={}
    def tick():
        if time.monotonic_ns()>=deadline_ns: raise TimeoutError("whole input deadline")
    def remember(kind,obj):
        ix=len(records)
        records.append((str(kind),obj))
        stages.setdefault(str(kind),[]).append(ix)
        return ix
    def lookup(ix):
        assert type(ix) is int and 0<=ix<len(records)
        return records[ix]
    def single(kind):
        ids=stages[kind]
        assert len(ids)==1
        return records[ids[0]][1]
    def public(x):
        if x is None or type(x) in (int,bool,str):
            return x
        if isinstance(x,flint.fmpz):
            return int(x)
        if isinstance(x,flint.fmpq):
            # Never use default=int on a rational.
            return str(x)
        if type(x) in (tuple,list):
            return [public(v) for v in x]
        if type(x) is dict:
            assert all(type(k) is str for k in x)
            return {k:public(v) for k,v in x.items()}
        raise TypeError(("unregistered summary type",type(x).__name__))
    def emit(stage,**values):
        tick()
        obj=dict(stage=stage,elapsedMilliseconds=(time.monotonic_ns()-start_ns)//10**6,
                 maxRSSKiB=int(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss),**values)
        data=json.dumps(public(obj),sort_keys=True,separators=(",",":"),ensure_ascii=True)
        size=len(data.encode("ascii"))+1
        if total_output[0]+size>60*1024:
            raise RuntimeError("summary size budget before emission")
        total_output[0]+=size
        print(data,flush=True)
    class ContextFactory:
        def get(self,variables,order):
            names=tuple(variables)
            ctx=flint.fmpq_mpoly_ctx.get(names,order)
            contexts[id(ctx)]=(ctx,names,str(order))
            return ctx
    def register_idempotent(value,origin,role):
        # A shared exact zero/one object may be reused in later splits.
        # Keep the complete history and make the newest origin available.
        rec=dict(value=value,completeSplit=origin,role=role)
        old=idempotents.setdefault(id(value),[])
        old.append(rec)
    def idempotent_origin(value):
        history=idempotents[id(value)]
        assert history[-1]["value"] is value
        return history[-1]
    def uprofile(q):
        degree=int(q.degree())
        return dict(degree=degree,nonzeroCoefficients=sum(1 for i in range(degree+1) if q[i]))
    def mprofile(p):
        return dict(degrees=[int(d) for d in p.degrees()],terms=int(len(p.to_dict())))
    runtime.update(fmpq=flint.fmpq,fmpq_poly=flint.fmpq_poly,
        fmpq_mpoly_ctx=ContextFactory(),remember=remember,lookup=lookup,one_record=single,
        tick=tick,emit=emit,uprofile=uprofile,mprofile=mprofile,
        register_idempotent_origin=register_idempotent,idempotent_origin=idempotent_origin,
        unit_origin=lambda name,b:runtime["bridge"].unit_origin(name,b))

    # Semantic fields reproduce each exact mathematical value and its
    # provenance. Evaluation and object-ID caches are derivable and excluded.
    # The complete chronological record bank is a separate root.
    class_fields={
        "Field":("phi","field_id","zero","one","z"),
        "CF":("field","v"),
        "FieldAlgebra":("field","dim","id","zero","one","basis"),
        "Tower":("parent","field","id","coefficients","degree","dim","name",
                 "origin","zero","one","generator","basis"),
        "TowerElement":("ring","coefficients"),
        "Restriction":("parent","field","id","idempotent","origin","selected","lift_basis",
                       "index_map","pivots","dim","zero","one","basis"),
        "RestrictedElement":("ring","coefficients"),
        "FiniteFraction":("ring","n","d","node"),"Dual":("a","b","zero"),
        "Context":("ring","values","label","ancestry","nil_closures","supports","swapped"),
        "Kernel":("ring","field","label","model_records","monic","restrictions",
                  "field_model","field_record","projector","projection_model","divisors","generators"),
        "X":("i",),"Certificate":("generators","labels","c","value"),
        "Pair":("left","right","difference"),
        "Scope":("kernel","E","idem_error","model_payments","origin"),
        "Value":("finite","raw","canonical","fee","origin"),
        "JetPolynomial":("terms",)
    }
    def hash_graph(mathematical_roots):
        tick()
        frozen_count=len(records)
        digest=hashlib.sha256()
        count=[0]
        def put(data):
            digest.update(data)
            count[0]+=len(data)
        def uint(n):
            assert type(n) is int and n>=0
            data=bytearray()
            while n>=128:
                data.append(128|(n&127));n>>=7
            data.append(n);put(bytes(data))
        def string(s):
            data=s.encode("utf-8")
            uint(len(data));put(data)
        def integer(x):
            sign=1 if x<0 else 0
            a=abs(x)
            data=a.to_bytes((a.bit_length()+7)//8,"big")
            put(bytes((sign,)));uint(len(data));put(data)
        queue=[];indexes={}
        # Environment-owned functions/modules are addressed by their fixed
        # code roles. Their clocks, file descriptors and transient caches
        # are not mathematical inputs. Their stored proof payloads ARE roots.
        core={id(v):(v,k) for k,v in runtime.items()
              if k in ("tick","remember","lookup","one_record","emit","uprofile","mprofile",
                       "register_idempotent_origin","idempotent_origin","unit_origin",
                       "fmpq_mpoly_ctx","bridge")}
        core[id(runtime)]=(runtime,"whole-runtime")
        def scalar(v):
            if v is None: put(b"0");return True
            if type(v) is bool: put(b"Y" if v else b"N");return True
            if type(v) is int: put(b"I");integer(v);return True
            if type(v) is str: put(b"S");string(v);return True
            if type(v) is bytes: put(b"B");uint(len(v));put(v);return True
            if isinstance(v,flint.fmpz):put(b"Z");integer(int(v));return True
            if isinstance(v,flint.fmpq):put(b"Q");string(str(v));return True
            return False
        def ref(v):
            if scalar(v): return
            key=id(v)
            if key in core:
                val,name=core[key];assert v is val
                put(b"K");string(name);return
            if key in contexts:
                val,names,order=contexts[key];assert v is val
                put(b"C");uint(len(names))
                for name in names:string(name)
                string(order);return
            if isinstance(v,type):
                put(b"T");string(v.__module__);string(v.__qualname__);return
            found=indexes.get(key)
            if found is None:
                found=len(queue);indexes[key]=found;queue.append(v)
            else:
                assert queue[found] is v
            put(b"R");uint(found)
        def named(s):
            put(b"D");string(s)
        def ordered(xs):
            uint(len(xs))
            for item in xs:ref(item)
        def key_order(v):
            if type(v) in (str,int,bool):return (type(v).__name__,v)
            if type(v) is tuple:return ("tuple",tuple(key_order(t) for t in v))
            raise TypeError(("unordered non-scalar proof key",type(v).__name__))
        def obj(v):
            cls=type(v)
            if cls is list: named("list");ordered(v);return
            if cls is tuple: named("tuple");ordered(v);return
            if cls is dict:
                named("dict");uint(len(v))
                for k,value in v.items():ref(k);ref(value)
                return
            if cls in (set,frozenset):
                named(cls.__name__);ordered(sorted(v,key=key_order));return
            if isinstance(v,flint.fmpq_poly):
                named("QQ-univariate-polynomial");n=int(v.degree())+1;uint(n)
                for i in range(n):ref(v[i])
                return
            if isinstance(v,flint.fmpq_mpoly):
                named("QQ-multivariate-polynomial");ctx=v.context()
                assert id(ctx) in contexts
                ref(ctx)
                terms=v.to_dict()
                uint(len(terms))
                for powers,q in sorted(terms.items()):
                    uint(len(powers))
                    for d in powers:uint(int(d))
                    ref(q)
                return
            if cls is types.FunctionType:
                named("source-pinned-function");string(v.__module__);string(v.__qualname__)
                uint(v.__code__.co_firstlineno)
                ref(v.__defaults__);ref(v.__kwdefaults__)
                cells=v.__closure__ or ()
                uint(len(cells))
                for name,cell in zip(v.__code__.co_freevars,cells):
                    string(name);ref(cell.cell_contents)
                return
            if cls is types.MethodType:
                named("bound-source-method");ref(v.__func__);ref(v.__self__);return
            if cls.__name__ in class_fields:
                named("source-pinned-object");string(cls.__module__);string(cls.__qualname__)
                fields=class_fields[cls.__name__];uint(len(fields))
                for name in fields:string(name);ref(getattr(v,name))
                return
            raise TypeError(("unregistered exact proof value",cls.__module__,cls.__qualname__))
        put(b"whole-pzero-25-33-exact-graph-v1")
        ref(dict(modules=module_pins,mathRoots=mathematical_roots,records=records))
        i=0
        while i<len(queue):
            if i%32==0:tick()
            put(b"O");uint(i);obj(queue[i]);i+=1
        assert frozen_count==len(records)
        put(b"E");uint(i);uint(frozen_count)
        tick()
        return dict(sha256=digest.hexdigest(),bytes=count[0],objects=i,
                    records=frozen_count,fullExactGraph=True)
    runtime["hash_graph"]=hash_graph
    return runtime

# Independent audit of the saved harmonic witness

**PASS** for the fixed 68-vertex certificate, using both static code review
and an independently executed read-only check of the saved JSON under
Python optimization. This acceptance concerns a finite counterexample to
constant 3, not a universal theorem or a novelty claim.

Initially executed and accepted snapshots:

- `verify_harmonic_witness.py` SHA-256:
  `0e0856dea52fee75edf9ce8cca5325faea567fd827312c75dd66cb4603a8961c`.
- `data/harmonic-witness-verification.json` SHA-256:
  `bafc86ed10a4e11deb9d2df72a52104d0d00393530df2244757dd76bcfc59e24`.
- Canonical graph-and-matching object SHA-256:
  `feeda86c04ceece969c30a6eaa3197c5e4be38875820db14ea3c9f6b0d2c184b`.
- Independently executed audit-source SHA-256:
  `58808f24d67b92f518a875962013f75795c7806dcd8829814824936889c255c5`.

The symbolic four-class family calculation was previously accepted at
`overnight-harmonic-finite-envelope.md` SHA-256
`472ef2b424312967e926d5895e162987839d81f883f307bd5a277a77836d914c`.
The current review confirms that the saved concrete graph is its b=4,
a=64 instance, independently of merely trusting that formula.

Metadata-only correction closed after that execution. The corrected accepted
generator SHA-256 is
`643ef6246039b166923ead82bf0243b4ee520332f1882de5507fd0c8eb106f27`,
and corrected accepted saved-JSON SHA-256 is
`01d06eabdd5e819d15cb0422499ba2bfe2a18ccdcb2ade01434a210db99d9620`.
The timing key is now `internal_verification_wall_seconds`, retaining its
value `0.000730083993403241`; the receipt's generator digest was updated.
I read back these fields and hashed both corrected files. For a stronger
metadata-diff check, reversing only the timing-key rename in the generator,
and that rename plus the script-digest update in the JSON, reproduced both
original accepted file hashes above. Therefore no graph, matching, rational
value, other metadata, or formatting changed. The graph-and-matching digest
remains `feeda86c04ceece969c30a6eaa3197c5e4be38875820db14ea3c9f6b0d2c184b`.
This was read-only file consistency hashing; no certificate or numerical
diagnostic was rerun. The initial exact execution remains valid for the
unchanged mathematical content and verification logic.

## Static code and certificate review

The generator constructs hubs 0 through 3, paired vertices 4 through 63,
and singletons 64 through 67. Its edge-set union contains six hub-clique
edges, 256 hub-to-other-side edges, and 30 internal matching edges: 292
distinct simple edges in total. I read the full saved edge list and matching.

The degrees are 67 at each of four hubs, 5 at each of 60 paired vertices,
and 4 at each of four singleton vertices. Their sum is
4*67+60*5+4*4=584=2*292. Vertex 0 is adjacent to every other vertex,
which supplies a direct connectivity certificate; the generator also
checks connectivity by traversal.

The explicit perfect matching consists of the 30 paired edges together
with (0,64), (1,65), (2,66), and (3,67). Every vertex occurs once.
This gives feasible matching mass 34, while summed vertex capacities
give every fractional matching mass at most 68/2=34. Thus F=34 is
certified exactly without a solver.

The generator recomputes all degrees from its actual edges and sums
Fraction(2,d_u+d_v) over every edge. It compares that sum with the
separate four-class formula, yielding

    H = 188476/14271,
    8F-(H+3)^2 = 1901310431/203661441 > 0.

Since H+3 is positive, the squared inequality proves
H < sqrt(8F)-3. All checks use an explicit require function that raises
ValueError; no assertion is removed by python -O. The independently
executed checker below also uses explicit conditionals and exceptions
and actually ran with optimization active.

The generator is a checker for a fixed constructed graph, rather than
an importer of arbitrary saved candidate JSON. That is appropriate for
its stated scope, but motivated the independent saved-file check below.

## Hash procedure and independent saved-file check

The object hashed as graph_sha256 contains order, the full ordered edge
list, and the perfect matching. Sorted JSON keys and compact separators
make the serialization deterministic. Python tuples in the generator
and lists in parsed JSON serialize to the same JSON arrays. The digest
identifies this labeled certificate, including its matching and array
orders; it is not an unlabeled graph-isomorphism invariant.

The independent check read the saved JSON without importing or running
the generator. It checked the complete edge set against a direct pair
predicate, degrees by summing incidence over edges, connectivity from
the universal hub, perfect-matching coverage and membership, the exact
fractional optimum, direct rational harmonic sum, positive rational gap,
and both canonical graph and generator-source hashes. All passed.

The check did not overwrite the generator or saved receipt. The exact
command is retained below. Its audit_source digest covers the executed
inner source, not the small exec wrapper.

## Execution receipt

The lead approved and reserved a one-second process cap before execution.

- Command: the exact python3 -O here-document below.
- Process timeout: 1,000 ms.
- Exit code: 0.
- Optimization active: true.
- Measured internal audit wall time: 0.0011927079758606851 seconds.
- Tool-reported waiting wall time: 0.03621 seconds.
- Conservatively charged diagnostic budget: the full one-second cap.
- Seed: none; fixed deterministic certificate.
- No numerical enumeration, random search, publication, or core write.

The timing-label qualification is resolved: the corrected key
internal_verification_wall_seconds accurately describes a timer starting
inside verify() and evaluated before output serialization and writing.
It is not a measurement of the full interpreter process. No graph,
matching, rational, or graph-object hash certificate changed.

## Exact independent command

```bash
python3 -O - <<'PY'
audit_source = "import hashlib\nimport json\nfrom fractions import Fraction\nfrom pathlib import Path\nfrom time import monotonic\nstarted = monotonic()\nreceipt_path = Path(\"data/harmonic-witness-verification.json\")\nreceipt = json.loads(receipt_path.read_text())\ngraph = receipt[\"graph\"]\nedges = [tuple(e) for e in graph[\"edges\"]]\nedge_set = set(edges)\nif graph[\"order\"] != 68 or len(edges) != 292 or len(edge_set) != 292:\n    raise ValueError(\"order, size, or duplicates\")\nexpected = {(i,j) for i in range(68) for j in range(i+1,68)\n            if i < 4 or (4 <= i < 64 and i % 2 == 0 and j == i+1)}\nif edge_set != expected:\n    raise ValueError(\"saved graph does not have the claimed structure\")\nif not all((0,v) in edge_set for v in range(1,68)):\n    raise ValueError(\"universal hub connectivity certificate missing\")\ndegree = [sum(v in e for e in edges) for v in range(68)]\nif degree != [67]*4 + [5]*60 + [4]*4:\n    raise ValueError(\"saved degrees\")\nmatching = [tuple(e) for e in graph[\"perfect_matching\"]]\nif len(matching) != 34 or sorted(v for e in matching for v in e) != list(range(68)):\n    raise ValueError(\"matching does not cover each vertex once\")\nif not all(tuple(sorted(e)) in edge_set for e in matching):\n    raise ValueError(\"matching edge absent\")\nmass = Fraction(len(matching))\nif 2*mass != graph[\"order\"] or str(mass) != receipt[\"fractional_matching_mass\"]:\n    raise ValueError(\"fractional optimum certificate\")\nharmonic = sum((Fraction(2,degree[u]+degree[v]) for u,v in edges),Fraction())\ngap = 8*mass-(harmonic+3)**2\nif harmonic != Fraction(receipt[\"harmonic_index\"]):\n    raise ValueError(\"saved harmonic index\")\nif gap != Fraction(receipt[\"positive_squared_gap_8F_minus_Hplus3_squared\"]) or gap <= 0:\n    raise ValueError(\"saved positive gap\")\ncanonical = json.dumps(graph,sort_keys=True,separators=(\",\",\":\")).encode()\ngraph_hash = hashlib.sha256(canonical).hexdigest()\nscript_hash = hashlib.sha256(Path(\"verify_harmonic_witness.py\").read_bytes()).hexdigest()\nif graph_hash != receipt[\"graph_sha256\"] or script_hash != receipt[\"script_sha256\"]:\n    raise ValueError(\"graph or generator hash\")\nprint(json.dumps({\"status\":\"PASS\",\"optimization_active\":not __debug__,\n    \"harmonic\":str(harmonic),\"F\":str(mass),\"gap\":str(gap),\n    \"graph_sha256\":graph_hash,\"generator_sha256\":script_hash,\n    \"audit_source_sha256\":hashlib.sha256(audit_source.encode()).hexdigest(),\n    \"internal_wall_seconds\":monotonic()-started},sort_keys=True))\n"
exec(compile(audit_source, '<independent-saved-json-audit>', 'exec'))
PY
```

## Scope of acceptance

The symbolic four-edge-class derivation and direct edge-level computation
are distinct exact procedures, and the saved candidate has now also passed
an independently executed checker under optimization. They share the
mathematical graph definition, as they should; this is not a claim of
independent human implementation, external peer review, or formal proof.

No mathematical correction is requested. The finite counterexample may
be promoted with the exact certificate above while keeping novelty and
the universal upper-bound proof separate.

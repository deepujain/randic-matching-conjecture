# Forward-citation and publication audit

Date: 27 November 2026. This is an AI-assisted bibliographic audit, not external expert refereeing. Scope: the citation trail of Akbari et al., *Lower bounds for the Randić index in terms of matching number*, arXiv:2402.12884, particularly the general positive-constant conjecture and possible earlier equivalents of `nu^2 <= R m`.

## Result and decision relevance

No direct duplicate of the general matching lower bound was identified in the accessible citation trail. This is qualified negative search evidence, not a claim of novelty. One relevant citing journal article could not be read in full. Accordingly this audit supports **retain the short proof as a novelty candidate; hold submission and first-resolution claims**, rather than either a breakthrough claim or a finding of rediscovery.

## Exact database trail

The following public APIs were queried without an API key, payment, or account creation. A sandbox DNS failure was resolved by the normal network-capable execution path. API notices were treated as data; no request to acquire a key was followed.

1. [OpenAlex exact title search](https://api.openalex.org/works?filter=title.search:Lower%20bounds%20for%20the%20Randi%C4%87%20index%20in%20terms%20of%20matching%20number&per-page=100) returned one record: [W4392012713](https://openalex.org/W4392012713), DOI [10.48550/arXiv.2402.12884](https://doi.org/10.48550/arXiv.2402.12884). Its sole location is the arXiv submitted version. The record reported two citations and an update date of 24 November 2026. This does not rule out an unlinked journal version.
2. [OpenAlex forward citations](https://api.openalex.org/works?filter=cites:W4392012713&per-page=100) returned exactly two records. Both are listed below; the result was not truncated or sampled.
3. [Semantic Scholar exact arXiv-ID lookup](https://api.semanticscholar.org/graph/v1/paper/ARXIV:2402.12884?fields=title,year,externalIds,citationCount,citations.title,citations.externalIds) returned HTTP 429. Its citation graph was **not** inspected. A browser-tool attempt also failed. No access restriction was bypassed.
4. Crossref title search, including a refined search with author Haslegrave, did not return an exact journal counterpart. Crossref is not a comprehensive preprint or forward-citation database; this is only a failed metadata match.
5. The [primary arXiv record](https://arxiv.org/abs/2402.12884) still identifies v2, 20 August 2024, as the latest revision and provides no journal reference. Its abstract continues to describe the extension from near-perfect matchings to all graphs as conjectural. That documents this version's content, not the current status of the problem across all literature.

## The two indexed citing works

### 1. Liu, Nan, O and Zheng, arXiv:2607.23918v2

Primary source inspected: [full HTML paper](https://arxiv.org/html/2607.23918v2). OpenAlex record: [W7171488060](https://openalex.org/W7171488060).

The central matching inequality is `R <= sqrt(nu (n - nu))` for König-Egerváry graphs, including bipartite graphs. The paper then determines the maximum of `R - nu` over all graphs of a fixed order. These are upper bounds on the index or difference, rather than the general lower bound in our manuscript. The introduction cites Akbari et al. specifically for lower bounds, while the bibliography still cites their arXiv v2. Inspection of the accessible paper did not locate `nu^2 <= R m`, a fractional-matching analogue, or a resolution of Akbari et al.'s positive-constant conjecture. Its concluding remarks give restricted subcubic difference bounds and a different general minimization question; these do not supply the needed universal lower bound.

Assessment: relevant later work, **no equivalent result located**. This is a content comparison, not proof that every possible implication has been exhausted.

### 2. Du, Hu, Liu, O and Zheng, subcubic difference bounds

Title: *Sharp bounds for the difference between the Randić index and the matching number of subcubic graphs*. Verified DOI: [10.1016/j.dam.2026.11.041](https://doi.org/10.1016/j.dam.2026.11.041). OpenAlex: [W7236329684](https://openalex.org/W7236329684). Publisher metadata: [Crossref exact DOI record](https://api.crossref.org/works/10.1016/j.dam.2026.11.041).

Crossref confirms the title, five authors and scheduled print issue March 2027. OpenAlex dates its record to 18 November 2026. These are different metadata fields: the scheduled print date must not be misreported as proof that the article is unavailable before 2027. The publisher PII is `S0166218X26006153`.

The accessible 2026 Liu et al. primary paper identifies this work as solving extrema of `R - nu` for connected subcubic graphs, and gives its restricted minimum and maximum formulas. Such a restricted theorem cannot by itself settle a universal all-graph lower bound. However, the new article's own abstract and full text were **not obtained**: ScienceDirect returned HTTP 403, the DOI/linking page failed in the browser tool, and the public Elsevier API returned HTTP 429. Crossref supplied no abstract, and OpenAlex had no abstract or open-access alternate location.

Assessment: **probably different central scope, but incompletely inspected**. An introductory general lemma could still overlap our candidate; excluding that possibility requires the text. No purchase or contact was attempted.

## Scope limits

- Two indexed citers are not necessarily all actual citing papers. OpenAlex can omit or mislink citations, especially very recent ones.
- Semantic Scholar coverage remains unchecked because of rate limiting.
- The Du et al. full text is an explicit unresolved gap. Its title and indirect description are insufficient grounds for categorical exclusion.
- No systematic MathSciNet, zbMATH, book, non-English or unindexed manuscript coverage was available in this bounded audit.
- Correctness of a short proof and failure to find a duplicate are separate questions. This report does not certify originality or publication importance.

## Reproducible focused queries

```text
GET https://api.openalex.org/works?filter=title.search:Lower%20bounds%20for%20the%20Randi%C4%87%20index%20in%20terms%20of%20matching%20number&per-page=100
GET https://api.openalex.org/works?filter=cites:W4392012713&per-page=100
GET https://api.openalex.org/works/W4392012713?select=id,title,doi,primary_location,locations,cited_by_count,updated_date
GET https://api.openalex.org/works/W7236329684
GET https://api.crossref.org/works/10.1016/j.dam.2026.11.041
GET https://api.crossref.org/works?query.title=Lower%20bounds%20for%20the%20Randi%C4%87%20index%20in%20terms%20of%20matching%20number&query.author=Haslegrave&rows=10
GET https://api.semanticscholar.org/graph/v1/paper/ARXIV:2402.12884?fields=title,year,externalIds,citationCount,citations.title,citations.externalIds
```

Supplementary web queries used exact paper title, exact new DOI, and the Akbari matching-conjecture wording. These supplement the explicit citation graph; they are not counted as independent comprehensive databases.

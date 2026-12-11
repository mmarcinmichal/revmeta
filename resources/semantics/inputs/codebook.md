# RevMeta Coding Codebook

This Codebook defines how to code review publications with the 102 RevMeta terms in 14 facets. For each term, the `CODE WHEN` Gates and `DO NOT CODE WHEN` exclusions decide coding; boundary notes and examples explain their application. The REVIEW-depth term `hasOrganizingLens.CrossLayerLens`, including its two `Research-only Gate` bullets, has not been validated for routine coding.

## Short notation glossary — editorial explanations, not new rules

The glossary serves readability only. **It does not establish new coding conditions, numeric thresholds or rules for recognizing the absence of a feature.** The term's `CODE WHEN` and `DO NOT CODE WHEN` instructions and boundary notes decide.

| Notation | Explanatory meaning |
| --- | --- |
| `OWN_REVIEW` | The review study presented in the analyzed publication, not the studies it cites. |
| `OWN_PUBLICATION` | The analyzed publication itself and its communicative function, distinct from the functions of cited texts. |
| `INCLUDED_CORPUS` | Sources actually included in the analysis as evidence, not merely potentially eligible documents. |
| `CENTRAL_TEXT` | Passages stating the nature and purpose of the publication, e.g. the title, abstract, aims and the authors' contribution statements. |
| `METHODS_TEXT` | Parts describing the methodology of the review study, including relevant methodological supplements. |
| `EXPLICIT` / `EXPLICITLY` | An overt statement by the authors referring to the analyzed review, not an inference from silence alone or from the title of a cited work. |
| `OBJECT_LEVEL` | Treating the category as an actual object of analysis, not merely a mention or an auxiliary feature. |
| `CROSS_SOURCE` | Comparing or relating content from different included sources, not merely listing them bibliographically. |
| `MATERIAL` / `substantive` | A substantively relevant development of the function or analysis; **no automatic threshold on the number of paragraphs, tables or pages**. |

**Examples:** source examples are identified bibliographically. An example from a real article may still be a coding hypothesis; **it does not thereby become an independently verified gold label**.

## revmeta:hasReviewDesign — review design

**Tier:** `CORE_FACET`  
**Definition:** Relates a review publication to the methodological review design realized by the reported review investigation, not merely to a synthesis technique, speed modifier, update mode, or publication genre label.

**Boundary:** Design values are not globally mutually exclusive. SystematicReviewDesign requires conjunction of review-level systematic framing + process realization; label alone and search alone are each insufficient. Unit of analysis: the OWN_REVIEW reported by the publication.

### `revmeta:hasReviewDesign.NarrativeReviewDesign` — Narrative review design

**Depth:** `CORE_FACET`  
**Definition:** A review design explicitly presented as a narrative review or clearly organized as an author-led narrative review design rather than merely using narrative prose for synthesis.

**CODE WHEN**
- Gate 1 — positive design identification: EITHER (a) CENTRAL_TEXT or METHODS_TEXT EXPLICITLY identifies the OWN_REVIEW as a narrative review, narrative literature review, narrative overview or equivalent named author-led review design; OR (b) the publication provides positive methodological evidence that authors deliberately use an author-led narrative-review design, including purposive selection of the literature **and** interpretive organization of that literature as the review plan. An author-applied label is not mandatory for route (b), but both features must be supported by the OWN_REVIEW account.
- Gate 2 — compatible realization: The publication describes or demonstrably performs the review component so identified. A distinct design used by an **independently described component** is not an automatic veto; a merely narrative reporting or synthesis style is not the methodological review design.

**DO NOT CODE WHEN**
- Do not infer this design from the absence of PRISMA, protocol, named databases, search strings, appraisal or other systematic methods.
- Do not infer from narrative prose, the use of NarrativeSynthesis, informal structure, chronological presentation or the mention of a narrative review among INCLUDED_CORPUS sources.
- Do not use the unlabeled route when the paper supplies only generic author organization without an affirmative account of the choice and treatment of the source literature as its review design.

**Boundary notes**
- Preserve the registry's **explicitly presented OR clearly organized as author-led** alternative; do not silently convert it into a mandatory self-label.
- Differentiate own-review design from NarrativeSynthesis in usesSynthesisMethod. Cross-design co-occurrence needs independent methodological evidence; the same narrative paragraph cannot satisfy two design terms merely by shared wording.
- Evidence limitation: the approved unlabeled narrative-review design route (b) lacks a separately adjudicated positive example; this is an empirical validation gap, not a pending decision on the rule.

**Positive examples**
- Schematic, labeled: the methods identify a narrative review and describe how sources were selected and interpretively organized around the author's questions.
- Schematic, unlabeled (NOT an anchored precedent): a review's methods explicitly describe deliberate purposive literature selection and author-led interpretive organization as its review design, without applying a narrative-review label.

**Negative examples**
- A scoping/umbrella review reports 'findings were synthesized narratively', but does not independently realize an author-led narrative review design.
- A paper lacks systematic protocol details but offers no affirmative evidence of a narrative review design.

### `revmeta:hasReviewDesign.IntegrativeReviewDesign` — Integrative review design

**Depth:** `CORE_FACET`  
**Definition:** A review design explicitly using an integrative review approach to combine heterogeneous forms of literature or evidence within one review design.

**CODE WHEN**
- Gate 1 — integrative design framing: CENTRAL_TEXT or METHODS_TEXT EXPLICITLY identifies the OWN_REVIEW as an integrative review/integrative literature review or describes the application of a named integrative-review methodology to its review design.
- Gate 2 — integrative realization: METHODS_TEXT describes bringing different **forms of literature or evidence** (for example empirical and theoretical or qualitative and quantitative findings) together in the OWN_REVIEW, and the synthesis/results actually integrate them rather than merely listing them in parallel.

**DO NOT CODE WHEN**
- Do not infer an integrative review from heterogeneous source types, multiple outcomes, or several sections on different disciplines without a positive integrative-design cue.
- Do not treat MixedMethodsSynthesis or a mixed-methods systematic review as interchangeable with IntegrativeReviewDesign.

**Boundary notes**
- An integrative design may use several synthesis methods, but no single method entails the design.
- The relevant heterogeneity is in the evidence/literature deliberately integrated by OWN_REVIEW; it is not a claim about source formats alone.
- Source example: Lyu et al. (2024), pp. 1–3, support a source-specific IntegrativeReviewDesign two-Gate reading; this is not an independently adjudicated label. The source reports contradictory qualitative/quantitative study counts.

**Positive examples**
- Schematic: the authors name an integrative review methodology and explain how qualitative empirical and theoretical evidence was combined into an integrative account.

**Negative examples**
- A review draws on both observational and qualitative sources, but never identifies or applies an integrative review methodology.
- A mixed-methods synthesis integrates results without constituting an explicitly integrative-review design.

### `revmeta:hasReviewDesign.ScopingReviewDesign` — Scoping review design

**Depth:** `CORE_FACET`  
**Definition:** A review design explicitly conducted as a scoping review to map the extent, characteristics, concepts, or evidence landscape of a field.

**CODE WHEN**
- Gate 1 — scoping design framing: CENTRAL_TEXT or METHODS_TEXT EXPLICITLY identifies the OWN_REVIEW as a scoping review/study, or METHODS_TEXT says a named scoping-review methodology was used for OWN_REVIEW.
- Gate 2 — compatible purpose and method: The review aims to chart, characterize, explore, categorize or synthesize the **range, nature, characteristics, methods, concepts, factors or available evidence** relevant to its delimited research topic, and the reported selection/charting/analysis procedure is consistent with that scoping purpose.

**DO NOT CODE WHEN**
- Do not infer ScopingReviewDesign from broad topical coverage, descriptive tables, PCC terminology alone or an evidence-map output without review-level scoping design support.
- Do not exclude a declared scoping review merely because it addresses a narrowly defined population, a specific phenomenon, factors or concepts rather than the size of an entire field.
- Do not infer SystematicMappingDesign merely because a scoping review maps identified findings against a framework.

**Boundary notes**
- Scoping may examine the nature, types or characteristics of evidence within a bounded phenomenon; it need not be limited to counting publications across an entire research field.
- Respect the difference between charting concepts/factors **within included sources** and systematically mapping the **distribution of studies** in a research area.
- Review design and synthesis method are independent. No automatic entailment of SystematicReviewDesign from the use of a structured scoping search.

**Positive examples**
- Schematic: the authors identify JBI scoping methodology, select a body of studies and chart barriers/facilitators into conceptual domains.
- Schematic: a declared scoping review charts the conduct and reporting features of earlier scoping reviews.

**Negative examples**
- A survey classifies a research topic into a taxonomy but never uses a scoping review design.
- A systematic mapping paper catalogs studies by publication year and method; a scoping design is not separately identified.

### `revmeta:hasReviewDesign.SystematicMappingDesign` — Systematic mapping design

**Depth:** `CORE_FACET`  
**Definition:** A review design whose declared methodological purpose is systematic mapping/classification of a research area using an explicit systematic study-selection process.

**CODE WHEN**
- Gate 1 — mapping design framing: CENTRAL_TEXT or METHODS_TEXT EXPLICITLY presents OWN_REVIEW as a systematic mapping study/review or a mapping-design investigation whose declared methodological purpose is to systematically chart or classify the research literature in an area.
- Gate 2 — systematic selection and mapping realization: METHODS_TEXT reports explicit sources/retrieval and selection criteria for the research-literature corpus, and the selected studies are organized/classified according to the declared mapping questions or coding dimensions.

**DO NOT CODE WHEN**
- Do not infer this design from the existence of a taxonomy, mapping table, evidence visualization or bibliometric chart alone.
- Do not infer from a scoping review mapping **findings** (such as barriers or constructs) to a conceptual framework, or from ordinary systematic-review result categorization.
- Do not infer solely from including grey literature in a multivocal review.

**Boundary notes**
- The mapped entity is the research landscape/corpus; charting **substantive findings** within included studies is not alone a systematic mapping *review design*.
- ScopingReviewDesign and SystematicMappingDesign may co-occur only when both design procedures are separately established.

**Positive examples**
- Schematic: the authors explicitly present a systematic map, specify search/selection rules and classify included publications by research characteristics.

**Negative examples**
- Schematic: authors map extracted barriers/facilitators to the Theoretical Domains Framework in their scoping review, without a separately declared systematic mapping-study design.

### `revmeta:hasReviewDesign.SystematicReviewDesign` — Systematic review design

**Depth:** `CORE_FACET`  
**Definition:** A review design in which the publication frames the review itself as systematic and realizes that framing through an explicit, structured/reproducible evidence search or retrieval process plus explicit screening/selection/eligibility decisions for a bounded evidence set.

**CODE WHEN**
- Gate 1 — systematic review framing: CENTRAL_TEXT or METHODS_TEXT EXPLICITLY frames the OWN_REVIEW itself as a systematic review, systematic literature review, or equivalent review-level systematic design; statements about systematic reviews in INCLUDED_CORPUS are insufficient.
- Gate 2 — structured retrieval: The reported methods establish a **structured/reproducible** search or retrieval process for OWN_REVIEW, identifying the information sources and search approach (for example strategies/terms/limits in METHODS_TEXT or an available referenced methodological supplement). No particular line-by-line search-string format is mandatory, but an uncorroborated self-label is not sufficient.
- Gate 3 — eligibility and bounded selection: The publication reports explicit screening, eligibility or selection rules and an identifiable resulting included evidence set.

**DO NOT CODE WHEN**
- Do not code solely from the 'systematic review' label when Gate 2 or Gate 3 cannot be supported by available publication evidence.
- Do not code from a structured search alone when OWN_REVIEW is not framed as systematic; do not transfer the design of included systematic reviews to OWN_REVIEW.
- Do not require critical appraisal, PRISMA checklist completion, a meta-analysis, two reviewers or a particular database as universal ontological conditions.

**Boundary notes**
- Reporting completeness, risk of bias and methodological quality are distinct from design identity. PRISMA is a **reporting** guideline, not an instrument to assess how well a review was conducted.
- A missing or inaccessible supplement leaves retrieval evidence **unverified** unless other accessible method statements substantiate the gate; failure to satisfy a positive gate is **not** automatically evidence for NEGATIVE_VERIFIED.
- Review-level systematic framing and a realized search/selection process are both necessary under the unchanged registry definition. A 'rapid' or 'living' modifier does not itself defeat systematic design.

**Positive examples**
- Schematic: a review names itself systematic, describes databases/search strategy and eligibility/selection, and identifies its included literature.
- Schematic: the main article provides systematic framing, search sources and included-study selection, while precise reproducibility details are referred to supplementary eMethods.

**Negative examples**
- A title says 'systematic review' but the available materials provide no structured search/retrieval or eligibility account; a positive design conclusion remains unsubstantiated, not necessarily verified false.
- A literature review reports a database search but lacks review-level systematic framing.

### `revmeta:hasReviewDesign.QualitativeEvidenceSynthesisDesign` — Qualitative evidence synthesis design

**Depth:** `CORE_FACET`  
**Definition:** A review design whose primary methodological design is synthesis of qualitative evidence or qualitative findings.

**CODE WHEN**
- Gate 1 — qualitative synthesis design: CENTRAL_TEXT or METHODS_TEXT EXPLICITLY identifies OWN_REVIEW as a qualitative evidence synthesis, qualitative systematic review, qualitative metasynthesis *design* or another clearly equivalent qualitative-evidence-synthesis design.
- Gate 2 — primary purpose and realization: The OWN_REVIEW's primary methodological purpose is to integrate **qualitative evidence or qualitative findings** drawn from INCLUDED_CORPUS sources; the analysis reports an actual synthesis of those findings. Included primary studies may use qualitative or mixed methods, provided the reviewed evidence being synthesized is qualitative and central.

**DO NOT CODE WHEN**
- Do not infer this design from one qualitative discussion, thematic labels, quotations, or an isolated qualitative strand inside a review whose primary design is different.
- Do not automatically equate QualitativeEvidenceSynthesisDesign with a particular usesSynthesisMethod value (e.g. ThematicSynthesis, QualitativeMetaSynthesis).

**Boundary notes**
- The methodological design is defined by its primary focus on the synthesis of qualitative evidence/findings, not by whether every included *source* is exclusively a qualitative study.
- A mixed-methods review can contain qualitative synthesis; independent positive evidence must establish an entire qualitative-evidence-synthesis review design before co-coding.

**Positive examples**
- Schematic: the review explicitly names a qualitative evidence synthesis and synthesizes qualitative primary findings as its central objective.

**Negative examples**
- A mixed-methods systematic review includes a qualitative thematic component but does not describe a separately primary qualitative-evidence-synthesis design.

### `revmeta:hasReviewDesign.RealistReviewDesign` — Realist review design

**Depth:** `CORE_FACET`  
**Definition:** A review design explicitly using realist review methodology to explain how and why outcomes arise in contexts through mechanisms or comparable realist constructs.

**CODE WHEN**
- Gate 1 — realist review framing: CENTRAL_TEXT or METHODS_TEXT EXPLICITLY identifies the OWN_REVIEW as a realist review, realist synthesis *design*, or another named realist review methodology.
- Gate 2 — realist explanatory realization: The methods/results develop or refine programme theory, context–mechanism–outcome configurations, or **comparably explicit realist constructs** to explain how and why outcomes arise in particular contexts.

**DO NOT CODE WHEN**
- Do not infer realist design from the words context, mechanism, theory, causal pathway or realist mentioned only in citations or a discussion paragraph.
- Do not treat RealistSynthesis as an automatic design assertion; the design and method require their own evidence.

**Boundary notes**
- Named realist methodology must be tied to the OWN_REVIEW and accompanied by explanatory realist reasoning, not just conventional thematic synthesis.
- An independently supported systematic search procedure does not negate the realist review design.

**Positive examples**
- Schematic: the review explicitly presents realist methodology and uses context–mechanism–outcome configurations to explain the synthesis.

**Negative examples**
- A conventional systematic review discusses contextual moderators and mechanisms of action, without reporting a realist review methodology.

### `revmeta:hasReviewDesign.MetaNarrativeReviewDesign` — Meta-narrative review design

**Depth:** `CORE_FACET`  
**Definition:** A review design explicitly using meta-narrative methodology to examine how different research traditions have conceptualized and studied a topic.

**CODE WHEN**
- Gate 1 — meta-narrative framing: CENTRAL_TEXT or METHODS_TEXT EXPLICITLY describes OWN_REVIEW as a meta-narrative review or names application of meta-narrative review methodology.
- Gate 2 — research-tradition realization: The review compares how **distinct research traditions, paradigms or disciplinary narratives** conceptualize, study and develop the topic; that comparison is integral to its explanatory organization and not a generic chronological retelling.

**DO NOT CODE WHEN**
- Do not infer meta-narrative design from a narrative summary, a historical timeline, interdisciplinary coverage, or citation of an earlier meta-narrative study.
- Do not equate MetaNarrativeSynthesis alone with the named review design.

**Boundary notes**
- Evaluate research-tradition logic as the OWN_REVIEW's design; NarrativeReviewDesign and NarrativeSynthesis are distinct from MetaNarrativeReviewDesign.
- Do not exclude an independently established systematic design solely because meta-narrative methodology is also used; assess each term's gates separately.

**Positive examples**
- Schematic: authors identify meta-narrative methodology and compare how research traditions developed conceptions of their topic.

**Negative examples**
- A historical survey describes a field in chronological order across disciplines, without a meta-narrative research-tradition method.

### `revmeta:hasReviewDesign.UmbrellaReviewDesign` — Umbrella review design

**Depth:** `CORE_FACET`  
**Definition:** A review-of-reviews design in which existing systematic reviews or comparable secondary syntheses are the principal evidence units.

**CODE WHEN**
- Gate 1 — review-of-reviews design: CENTRAL_TEXT or METHODS_TEXT EXPLICITLY identifies the OWN_REVIEW as an umbrella review, overview of reviews, or review of reviews; OR METHODS_TEXT positively establishes a review-of-reviews methodological design that searches for, selects and analyzes earlier reviews as the review's evidence units, rather than merely using them as bibliographic material.
- Gate 2 — principal evidence units and their analysis: Existing systematic reviews or comparable secondary syntheses constitute the principal INCLUDED_CORPUS of the OWN_REVIEW and their review-level findings, conclusions, methods or characteristics are substantively compared, appraised, aggregated or interpreted by the OWN_REVIEW. A numerical majority of reviews alone does not establish this gate without a review-of-reviews design and realization.

**DO NOT CODE WHEN**
- Do not infer an umbrella design from incidental mentions/citations of earlier reviews, a bibliography, a prevalence count of reviews, or a table of their metadata alone.
- Do not infer or negate UmbrellaReviewDesign solely from another self-label (for example scoping review, tertiary study or meta-narrative review). Distinct review-level designs require independent positive evidence.
- Do not require a synthesis of substantive health or research outcomes **as an additional necessary gate**; the unchanged RevMeta definition does not impose that restriction.

**Boundary notes**
- The review itself—not an included source or a secondary method it discusses—must realize a review-of-reviews design. Earlier systematic reviews/comparable secondary syntheses must be its principal evidence units.
- Review-level methodological attributes may be analyzed; however, a cross-sectional or bibliometric **study about reviews** is not automatically a review-of-reviews design merely because the observed units are reviews. Where methodology is unclear, do not assert a positive design by majority count.
- Cochrane Overviews of Reviews are typically outcome-oriented and narrower; that is a methodology-specific requirement, **not an automatically imported restriction on this RevMeta concept**.
- `hasEvidenceSourceRole.SecondaryStudyReport`, `hasAnalyticalObjectType.ExistingReview` and `UmbrellaReviewDesign` test different facets. No automatic cross-facet entailment.

**Positive examples**
- Schematic: the OWN_REVIEW is explicitly described as an umbrella review; inclusion is principally systematic reviews and their findings are synthesized.
- Schematic: an umbrella review integrates outcome evidence from several previous meta-analyses.

**Negative examples**
- A systematic review includes primary studies and cites earlier reviews in its background; those earlier reviews are not its principal evidence units.
- A bibliometric or cross-sectional study samples reviews solely to measure their publication characteristics and does not present or realize a review-of-reviews design. Mere sampling of reviews is not positive umbrella evidence.

### `revmeta:hasReviewDesign.SystematizedReviewDesign` — Systematized review design

**Depth:** `CORE_FACET`  
**Definition:** A review design that deliberately adopts selected elements of a systematic-review process while explicitly presenting the review as systematized, systematised, semi-systematic, or as an intentionally limited systematic approach. Its identification depends on positive evidence of that methodological intention, not on an external judgment that a purported systematic review is insufficiently reported or methodologically weak.

**CODE WHEN**
- Gate 1 — deliberately partial design framing: CENTRAL_TEXT or METHODS_TEXT EXPLICITLY identifies the OWN_REVIEW as a systematized/systematised/semi-systematic review; OR EXPLICITLY explains that it intentionally applies a selected or limited subset of systematic-review methods, identifying the deliberate methodological scope/limits without presenting the same component as a full systematic review.
- Gate 2 — methodological realization: METHODS_TEXT provides positive evidence that the OWN_REVIEW actually implemented the chosen systematic-review elements (such as structured retrieval, screening/eligibility, appraisal or systematic extraction/synthesis), corresponding to the intentional partial-design framing in Gate 1.

**DO NOT CODE WHEN**
- Do not use `SystematizedReviewDesign` as an ex-post downgrade of a claimed systematic review solely because its search is narrow, a database is missing, a PRISMA item is unreported, methodological quality is weak, or a critic believes it falls short.
- Do not infer intentional partial design from an isolated database search, bibliographic screening step, selective citation practice, rapid execution or authorship constraints in the absence of an explicit partial-design intention.
- Do not treat `SystematizedReviewDesign` as a fallback when `SystematicReviewDesign` lacks verifiable evidence; failure of a positive assertion is not proof of a different design.

**Boundary notes**
- The distinctive property is a deliberately limited **methodological design**, not the degree of reporting completeness or the adequacy of its quality appraisal.
- `SystematicReviewDesign` and `SystematizedReviewDesign` must be assessed independently on the same OWN_REVIEW; one undifferentiated full-systematic claim should not be assigned both from the same evidence. Distinct review components may provide independent grounds for different design terms.
- Grant and Booth (2009) describe systematized reviews as adopting parts of a systematic process, but their typological classification of another publication does not itself prove that the publication's authors declared deliberate partial design. This Codebook gate is RevMeta's accepted evidence criterion, not a verbatim quote from that typology.
- No source example has yet been independently verified as an intentionally partial design; the examples below are schematic.

**Positive examples**
- Schematic (NOT an anchored precedent): authors explicitly describe a semi-systematic review and identify which structured search and screening elements they deliberately used while distinguishing the approach from a full systematic review.
- Schematic (NOT an anchored precedent): the methods explain that the review intentionally used selected systematic procedures for a limited evidence survey and describe their actual implementation without claiming a full systematic review.

**Negative examples**
- A publication calls itself a systematic review but omits several PRISMA items; an external assessment of incompleteness does not establish an intentionally partial systematized design.
- A rapid systematic review reports an accelerated process but no deliberate choice of a systematized or partial design.
- A general literature review reports a database query without any statement that the review design was intentionally partial or semi-systematic.


---

## revmeta:hasPublicationFunction — publication function

**Tier:** `CORE_FACET`  
**Definition:** Relates a review publication to a principal communicative or scholarly function that is explicitly cued and materially realized in the publication.

**Boundary:** The same publication may realize several functions. Distinguish function from design, contribution claim, and output artifact. Unit of analysis: the publication as a whole.

### `revmeta:hasPublicationFunction.SurveyFunction` — Survey function

**Depth:** `CORE_FACET`  
**Definition:** A principal publication function that explicitly presents the article as a survey or field-organizing survey and materially realizes that role.

**CODE WHEN**
- Gate 1 — explicit own-publication function: The article's CENTRAL_TEXT or article-type metadata clearly frames the publication as a survey, field-organizing survey, or an unambiguously equivalent survey function. Equivalent phrasing must affirm that the OWN_PUBLICATION has a principal field- or subfield-organizing purpose, realized by organizing or comparing an identifiable body of research; exhaustive coverage is not universally required. A passing word 'overview' is not a sufficient function cue.
- Gate 2 — substantive field organization: The body materially organizes, compares or synthesizes prior research into a field-level structure, such as methodological families, thematic categories, problem classes or a comparison framework. The survey purpose is realized rather than merely announced.

**DO NOT CODE WHEN**
- Do not infer SurveyFunction from generic 'overview'/'comprehensive overview' language alone, a review-design label, a citations-heavy introduction, or a catalog/table of papers without an identifiable survey purpose.
- Do not infer the review publication's function from a questionnaire/survey instrument used by one or more included studies; the survey must describe the OWN_PUBLICATION.

**Boundary notes**
- SurveyFunction is a communicative function; SystematicReviewDesign, ScopingReviewDesign and SystematicMappingDesign are methodological designs that can coexist only on independent positive evidence.
- A publication titled 'review' can still explicitly realize a survey function; conversely a 'survey of respondents' is not a survey of research literature.
- The surveyed domain may be an explicitly scoped field or subfield; field organization must be the publication's own principal function. Neither exhaustive field coverage nor a fixed number of included sources or taxonomic categories is implied.

**Positive examples**
- **Source example, not an adjudicated label:** Zhou et al., *Graph neural networks: a review of methods and applications*, [DOI 10.1016/j.aiopen.2021.01.001](https://doi.org/10.1016/j.aiopen.2021.01.001): **PDF p. 1 Abstract and p. 2/journal p. 58 Introduction** explicitly identify OWN_PUBLICATION as a field survey, and **§§2–8** materially organize/compare GNN architectures, computational modules and applications. The author text supports Gate 1 and Gate 2; this is not a double-coded or adjudicated label.

**Negative examples**
- A completed systematic review gives a high-level 'overview' of results without expressly organizing a research field as a survey.
- Survey questionnaires are included studies' data-collection methods, not the publication's own communicative function.

### `revmeta:hasPublicationFunction.StateOfTheArtFunction` — State-of-the-art function

**Depth:** `CORE_FACET`  
**Definition:** A principal publication function whose explicit objective is to characterize the current state, current landscape, or current research frontier of a field at a defined time and which materially realizes that temporal/current-state characterization.

**CODE WHEN**
- Gate 1 — explicit current-state function: The OWN_PUBLICATION identifies characterization of the current state, contemporary research landscape, latest established approaches, state of the art or research frontier **as a principal or co-principal communicative objective**, not merely as attributes of objects it reviews.
- Gate 2 — temporally anchored synthesis: The article materially distinguishes what is currently established, dominant, emerging, limited or unsettled within an identifiable contemporary/reference period. The temporal scope can be clear from the publication's framing; the definition does not mandate an exact calendar cutoff or a date value in each evidence quote.

**DO NOT CODE WHEN**
- Do not infer from recency alone, recently published examples, a literature search's year cutoff alone, or wording like 'state-of-the-art model' that describes the studied methods rather than the article's function.
- Do not equate a review of progress over decades with current-state characterization unless its purpose explicitly culminates in a contemporary field assessment.

**Boundary notes**
- StateOfTheArtFunction is about the present **state of a field**; SurveyFunction is about organizing field knowledge. Both may apply with independent cues and realization.
- VisionFunction addresses a developed future target/trajectory; describing the current frontier is not sufficient to establish such a vision.

**Positive examples**
- **Source example (both Gates; not an adjudicated label):** Firth et al., *The “online brain”: how the Internet may be changing our cognition*, **PDF p.2 / journal p.120**, explicitly calls OWN_PUBLICATION a *state-of-the-art review* of current leading hypotheses and uses contemporary evidence from psychology, psychiatry and neuroimaging to assess attention, memory and social cognition. **PDF pp.3–8** develop the current state and its limits. Unlike reviewed 'state-of-the-art models', this is a stated **own-publication function**.
- Schematic: the introduction states an aim to assess what methods are currently established in a field; the analysis compares the present leading approaches, emerging trends and gaps.

**Negative examples**
- The authors review papers published in the last three years but never frame current-state characterization as a purpose.
- An article compares several 'state-of-the-art' algorithms as objects without a broader statement of the field's current state.

### `revmeta:hasPublicationFunction.CriticalSynthesisFunction` — Critical synthesis function

**Depth:** `CORE_FACET`  
**Definition:** A principal publication function explicitly aimed at interpretive critique of assumptions, contradictions, limitations, validity, paradigms, or applicability across the literature.

**CODE WHEN**
- Gate 1 — explicit critical function: CENTRAL_TEXT or an equivalent prominent aim frames the OWN_PUBLICATION as examining, challenging or critically interpreting assumptions, conceptual tensions, contradictions, validity, applicability, paradigms or underlying methods **across the literature**. Literal use of 'critical' is evidence, but not a substitute for the stated critical purpose.
- Gate 2 — cross-literature interpretive realization: The body develops a substantive critique that compares and interprets evidence, arguments, assumptions or constructs from more than one relevant scholarly source or body of work; it goes beyond merely listing paper limitations or numerical risk-of-bias ratings.

**DO NOT CODE WHEN**
- Do not infer from the adjective 'critical' in a title, normal limitations paragraphs, one disputed study, routine quality-appraisal scoring or a purely polemical position unsupported by review-level engagement.
- Do not infer the publication's function solely from its use of a synthesis method called 'critical interpretive synthesis'; method and publication function are different facet assertions.

**Boundary notes**
- Interpretive criticism is a principal function, not necessarily the article's only function. Its purpose should be explicitly signaled and substantially supported.
- CriticalSynthesisFunction may coexist with PositionFunction, but a defended opinion is not itself cross-literature interpretive critique. Likewise, methodological synthesis is not automatically a critical function.
- 'CROSS_SOURCE' expresses critique across distinct sources, not a global mechanical 'two paragraphs or three studies' cutoff; exact conventions await separate adjudication.

**Positive examples**
- **Source example (both Gates; not an adjudicated label):** Aitkenhead et al. (2026), [DOI 10.1080/15502783.2026.2735563](https://doi.org/10.1080/15502783.2026.2735563). **PDF p.2 Abstract** explicitly presents a **systematic and critical review** of gastrointestinal measurement scales; **PDF p.36 §4 Discussion** compares conceptual and measurement inconsistencies across **126 studies**/50 scales, including absent scale selection rationales and inadequate validation; **p.44 §5.2** develops methodological implications. The substantive cross-source critique—not the title adjective—is the independent Gate-2 evidence.
- **Review-genre source example:** Zeng, Grøgaard & Björkman (2023), [DOI 10.1057/s41267-023-00600-7](https://doi.org/10.1057/s41267-023-00600-7), explicitly frame the paper as a **critical review**; they describe own-review synthesis of 126 articles, and critically interpret conflicting definitions, mechanisms and research outcomes across sources. The article is a strong direct source for testing *both* Gates, **not** an adjudicated profile or preapproved positive.
- Schematic, conceptual anchor: Dixon-Woods et al. (2006) identify problematic assumptions about access to healthcare in different literatures and develop an interpretive alternative; the same paper also presents a methodological innovation, so this is evidence of *critical activity*, not an independently adjudicated RevMeta profile.

**Negative examples**
- A systematic review reports risk-of-bias scores for every study but offers no cross-source interpretation of their conceptual or methodological implications.
- A Perspective article criticizes a theory in its conclusion but does not carry out a review-level interpretive critique of the literature.

### `revmeta:hasPublicationFunction.TutorialFunction` — Tutorial function

**Depth:** `CORE_FACET`  
**Definition:** A principal publication function that explicitly teaches or explains a field, method, or body of concepts to enable reader understanding or practice.

**CODE WHEN**
- Gate 1 — explicit educational function: The OWN_PUBLICATION's title, abstract, article type or prominent author statement explicitly identifies a tutorial, primer, instructional/educational guide, or a clearly equivalent primary purpose to teach readers a field or method.
- Gate 2 — pedagogical realization: The text materially teaches underlying concepts, analysis choices, procedures or application steps, e.g. through organized explanations, worked cases, FAQs, annotated decisions or instructive examples. No one pedagogical presentation format is universally required.

**DO NOT CODE WHEN**
- Do not infer TutorialFunction from a standard background section, a plain literature taxonomy, a figure explaining a model, or the fact that the publication is easy to read.
- Do not infer a tutorial about conducting a review solely because the article describes its own research methods; the methods must be taught as an intended reader-facing function.

**Boundary notes**
- **Genuine ambiguity, not a positive by lexical matching:** Yang et al., *Advancing Multi-Robot Networks via MLLM-Driven Sensing, Communication, and Computation: A Comprehensive Survey*, **p.34 §VI**, describes its own work as a *survey and tutorial*, while **pp.4–8** explain technical modules/architectures. Whether tutorial teaching is actually a **principal purpose** distinct from an explanatory survey is unresolved; do **not** auto-code solely from a concluding self-description.
- TutorialFunction characterizes the scholarly/communicative aim, not the methodological design of the author's own research.
- Publisher genre metadata can support framing, but a label must be materially realized. A tutorial about methodological studies may be a Commentary and might not independently meet the inclusion scope of a **review publication**.
- Distinguish the teaching role from TaxonomyArtifact, WorkflowArtifact and MethodologicalContribution; the latter need their own facet evidence.

**Positive examples**
- **Strong two-Gate source example:** Kato, Zhang, Paul & Reisner (2014), [DOI 10.1039/C4CS00031E](https://doi.org/10.1039/C4CS00031E), original [Royal Society of Chemistry article HTML](https://pubs.rsc.org/en/content/articlehtml/2014/cs/c4cs00031e), explicitly classified `Tutorial Review` and supplied with **five `Key learning points`** (Gate 1). §§2.2–2.3 teach experimental setup and electrode-material choice, §2.7 explains validation/control experiments and §2.8 compares protein immobilization techniques (Gate 2). The publisher genre **alone** would remain insufficient.
- External publisher full-text demonstration (not a corpus article or validated RevMeta profile): Mbuagbaw et al. (2020), *A tutorial on methodological studies: the what, when, how and why*, expressly present an educational objective, use FAQs and examples, and explain study design/selection/analysis choices.
- Another external article (publisher abstract only): *Critically reviewing literature: A tutorial for new researchers* (2019) presents a three-stage instructional model with tips and worked examples.

**Negative examples**
- A review has an explanatory Introduction and describes a standard search method but does not undertake a reader-facing tutorial.
- The review summarizes other researchers' tutorials as included sources without itself teaching readers.

### `revmeta:hasPublicationFunction.PositionFunction` — Position function

**Depth:** `CORE_FACET`  
**Definition:** A principal publication function that explicitly advances or defends a scholarly position, stance, or normative claim.

**CODE WHEN**
- Gate 1 — explicit stance: CENTRAL_TEXT or a comparably prominent author statement explicitly advances/defends a substantive scholarly or normative position, thesis or advocated course of action **as a function of OWN_PUBLICATION**.
- Gate 2 — argumentative realization: The article materially develops the evidence, reasoning, objections or implications that defend that specific position; the stance is not an isolated remark at the end of a discussion.

**DO NOT CODE WHEN**
- Do not infer from concluding recommendations, ordinary interpretations of data, rhetorical confidence, or a policy implication that is not a defended article-level position.

**Boundary notes**
- A PositionFunction **defends** a stance; a PerspectiveFunction **interprets** the field and need not take a prescriptive side. Both may coexist if each is independently and materially evidenced.
- The genre of a Position/Perspective paper does not automatically establish that the publication is in RevMeta's review-investigation scope.

**Positive examples**
- **Stance source example (function strongly supported; review scope unadjudicated):** Rudin, *Stop Explaining Black Box Machine Learning Models for High Stakes Decisions and Use Interpretable Models Instead*, **PDF p.1 Abstract/Introduction** strongly advocates inherently interpretable models for high-stakes decision-making instead of post-hoc explanation; **pp.2–6** defend this position by comparing trade-off assumptions, explanation fidelity, risks and application examples. The [published journal version](https://www.nature.com/articles/s42256-019-0048-x) is expressly identified as a `Perspective`, yet a defended **stance** is not automatically cross-literature `CriticalSynthesisFunction`, and the article is not automatically a **review** in RevMeta's scope.
- Schematic, external published boundary case (scope not adjudicated): Rudin (2019) develops a sustained argument advocating interpretable rather than black-box models in high-stakes decisions.

**Negative examples**
- A systematic review suggests further empirical studies at the end but does not devote its principal communicative function to defending a normative scholarly position.

### `revmeta:hasPublicationFunction.PerspectiveFunction` — Perspective function

**Depth:** `CORE_FACET`  
**Definition:** A principal publication function that explicitly offers a perspective or interpretive viewpoint on a field rather than only summarizing evidence.

**CODE WHEN**
- Gate 1 — explicit viewpoint: CENTRAL_TEXT or publisher article-type metadata EXPLICITLY presents OWN_PUBLICATION as a perspective/viewpoint or specifies a substantial interpretive viewpoint on a research field.
- Gate 2 — interpretive realization: A materially developed interpretation frames, reconsiders or offers a distinctive lens on the field beyond straightforward summary of prior evidence.

**DO NOT CODE WHEN**
- Do not infer solely from an ordinary author interpretation in Discussion, a single speculative paragraph or the article-type label when the text itself does not materially develop a viewpoint.

**Boundary notes**
- Publisher 'Perspective' is a framing cue rather than proof of methodological review design or the scope of RevMeta; realize the view in the article before coding.
- PositionFunction may be independently present where the same publication defends a substantive thesis rather than only presenting its interpretive lens.
- Gate 2 is justified by the **already approved facet-level definition** that requires material realization; this is not an unapproved new meaning of PerspectiveFunction.

**Positive examples**
- **Field-viewpoint source example (review scope open):** Preskill, *Quantum Computing in the NISQ era and beyond*, **PDF p.1 Introduction** expressly assesses the field's current status and future potential while articulating a **cautious interpretation of near-term prospects** as the author's main message; **pp.15–16 §8 Summary** develop this interpretive standpoint. The article says it derives from a keynote and lacks a comprehensive reference list: review inclusion must be decided separately; it is not publisher-identified as a formal `Perspective` article.
- Schematic, external boundary case (scope not adjudicated): a journal labels an article Perspective and the author develops a field-level interpretation supported by conceptual arguments.

**Negative examples**
- An article is styled Perspective but only reports original experimental results with no developed viewpoint about the field.
- A completed review explains its pooled result in Discussion without framing an independent interpretive perspective.

### `revmeta:hasPublicationFunction.VisionFunction` — Vision function

**Depth:** `CORE_FACET`  
**Definition:** A principal publication function that explicitly articulates a desired or anticipated future state, architecture, principles, or development trajectory for a field and substantively develops that future-oriented view.

**CODE WHEN**
- Gate 1 — explicit future-oriented vision: Prominent author framing EXPLICITLY presents a future target state, preferred architecture, shared principles, anticipated field development or substantive technology trajectory **as a principal or co-principal publication function**, rather than incidental background or speculation.
- Gate 2 — substantive elaboration: The envisioned future is developed through concrete dimensions, principles, milestones, assumptions, architecture or consequences, rather than a generic optimism/pessimism forecast.

**DO NOT CODE WHEN**
- Do not infer VisionFunction from a generic future-work section, isolated projections or a list of research questions alone.
- Do not infer a visionary publication from describing the *current* research frontier or from authors merely hoping their method will eventually be used.

**Boundary notes**
- **Strong future-state material but principal-function decision still pending:** Preskill, **pp.14–16 §7/§8**, develops the transition from NISQ to large-scale fault-tolerant quantum computing as a technical target, distinct from simply listing experiments. Yang et al., **p.34**, describe an envisioned R2X orchestration layer for multi-robot networks. Do **not** infer `VisionFunction` from future-state content alone without the independently required **principal/co-principal communicative function** and review scope.
- VisionFunction concerns a developed future state or trajectory, whereas AgendaSettingFunction organizes research questions or priorities to investigate; distinct and independently supported versions may coexist.
- StateOfTheArtFunction concerns the current field status; a paper may discuss current limitations while developing a future vision but cannot be assigned both without separate evidence.

**Positive examples**
- Schematic: the abstract frames an intended field-wide future architecture and sections develop its components, requirements and path toward adoption.
- Source example, not an adjudicated case: Preskill (2018) discusses the NISQ era and the prospects for large-scale quantum computing; distinguish forecast from explicit future vision in its full text.

**Negative examples**
- A survey lists five unanswered questions and makes no future-state/trajectory argument.
- A review calls a method promising but does not develop a vision.

### `revmeta:hasPublicationFunction.AgendaSettingFunction` — Agenda-setting function

**Depth:** `CORE_FACET`  
**Definition:** A principal publication function that explicitly structures, prioritizes, or formulates multiple future research directions or questions as a major purpose of the publication.

**CODE WHEN**
- Gate 1 — multiple distinct directions: The article explicitly identifies and organizes at least **two** distinct future research questions, lines of inquiry, priorities or challenges as a coherent agenda. This is the ordinary meaning of **multiple**; no higher threshold applies. A numbered list is neither obligatory nor sufficient; differences and relationships between directions must be intelligible.
- Gate 2 — major publication function and realization: Prominent author framing, or an explicitly framed and substantively developed dedicated agenda presented as a major scholarly aim, establishes that developing or prioritizing future research directions is a **principal or co-principal purpose of OWN_PUBLICATION**. The directions are justified, structured or prioritized in relation to the reviewed evidence. A dedicated Future Work section alone, even with multiple directions, does not establish a major publication function.

**DO NOT CODE WHEN**
- Do not infer agenda-setting from a routine conclusion with recommendations, an unprioritized list of unresolved issues or a few speculative bullets lacking principal function.
- Do not infer AgendaSettingFunction solely because a title/abstract promises 'future research' if the body does not materially develop the directions; neither the number two nor the number three proves principality.

**Boundary notes**
- **Interpretation:** `multiple` means at least two substantively distinct, evidence-grounded research directions **and** an independently evidenced principal/co-principal agenda-setting publication function; no universal three-direction threshold.
- Agenda organizes **research actions/questions**; Vision articulates a **future target state**; StateOfTheArt characterizes **current conditions**. These are separable facets and may independently co-occur.
- An agenda can be a substantive contribution in a review not solely dedicated to agendas; however, it still must be a **principal/major publication function**, as stated in the unchanged definition.
- Reference methodological context: Snyder (published online 2023; journal volume 2024) distinguishes grounded review-derived research agendas from arbitrary future-research lists; the source does not prescribe any magical numeric threshold.

**Positive examples**
- Schematic: an article announces developing a research agenda and substantively develops two distinct prioritized research programmes, each with questions, rationales and links to gaps derived from a field review.
- **Adversarial source example, not an adjudicated label:** Zhou et al., [DOI 10.1016/j.aiopen.2021.01.001](https://doi.org/10.1016/j.aiopen.2021.01.001), **PDF p. 2/journal p. 58**, the authors explicitly name four future open problems as the **third of three main stated contributions** of OWN_PUBLICATION; **PDF p. 19/journal p. 75, §9** substantively develops robustness, interpretability, pretraining and complex graph structures with evidence-based rationales. **Provisional scientific reading:** both Gates of this term are supported, with a **co-principal agenda-setting purpose** evidenced by prominent stated contribution and dedicated realized analysis. This is an **interpretive source-specific judgment**, not an independent gold profile; a discrete `ResearchAgenda` artifact or author-claimed principal `ResearchAgendaContribution` must be separately assessed. **Four items never form an automatic positive code.**
- External methodological context: Snyder's review-writing guidance emphasizes grounding an agenda in the synthesis, not an item-count threshold.

**Negative examples**
- A completed review ends with three generic 'Future research should...' bullets that are not a major purpose and are not linked to its synthesis.
- A state-of-the-art review notes two unsolved challenges but does not develop research priorities as an important scholarly contribution.

### `revmeta:hasPublicationFunction.ProtocolFunction` — Protocol function

**Depth:** `CORE_FACET`  
**Definition:** A principal publication function that presents the planned methods or protocol for a review or synthesis before or independently of reporting completed review findings.

**CODE WHEN**
- Gate 1 — protocol-publication purpose: CENTRAL_TEXT EXPLICITLY identifies the OWN_PUBLICATION as a review/synthesis protocol, **or** states that its principal scholarly purpose is to set out a planned review approach before or independently of completed synthesis findings.
- Gate 2 — planned-methods realization: The substantive content specifies intended review questions, eligibility, search, study selection, extraction/charting or synthesis procedures; completed review findings are not presented as the article's main scholarly product. An article may describe a future protocol in detail without thereby being a separate completed review.

**DO NOT CODE WHEN**
- Do not code an ordinary completed review because it registers, cites, links to, or briefly summarizes its earlier protocol.
- Do not infer ProtocolFunction from the mere use of the word 'protocol' for a clinical, computational or experimental method unrelated to planning the review investigation.

**Boundary notes**
- ProtocolFunction is the communicative function of the **publication containing a planned review**, not the status of the review's registration or a referenced standalone protocol.
- A standalone registered protocol can be the principal publication function even before retrieval/selection has been executed. A hybrid report requires separately demonstrated principal roles for planned methods and completed findings.
- **Source example:** López-González et al. (2023), DOI `10.1136/bmjopen-2022-064769`: the authors explicitly publish a **planned scoping review protocol**, not completed scoping synthesis. Its registration status is a separate, unresolved evidence question and must not be inferred from the article type.

**Positive examples**
- **Protocol-function source example, not an adjudicated label:** López-González et al. (2023), [DOI 10.1136/bmjopen-2022-064769](https://doi.org/10.1136/bmjopen-2022-064769), **p. 1 Abstract and publisher type `Protocol`**, **p. 2 author aim**, **pp. 3–4 own planned search/eligibility diagrams**, and **p. 6 prospective data extraction/coding**. This text directly supports Gate 1 (own article's protocol purpose) and Gate 2 (detailed *planned* methods; not a completed results synthesis). Planned doctoral thesis/grey-literature inclusion is **not** a realized mixed corpus or review-registration assertion.
- Further source example (a **different** paper from López-González et al.): *Update to the PRISMA guidelines for network meta-analyses and scoping reviews and development of guidelines for rapid reviews: a scoping review protocol* (2025), DOI 10.11124/JBIES-24-00308, reports the planned research protocol rather than completed scoping-review results.
- **Independent protocol-versus-registration contrast (not an adjudicated label):** Luchowska et al. (2024), [DOI 10.1136/bmjopen-2024-088169](https://doi.org/10.1136/bmjopen-2024-088169), presents planned-review methods while the own article says OSF registration **will** occur; de Araujo et al. (2026), [DOI 10.1136/bmjopen-2025-101779](https://doi.org/10.1136/bmjopen-2025-101779), presents a similarly planned review but expressly says its review protocol **has been registered** with OSF. Both can illustrate publication-function Gates, but only the second original author text supports the separate `Registered` completed-registration Gate. No external OSF record was independently verified.
- Schematic: a journal publishes a review protocol specifying intended PCC question, searches, screening, charting and synthesis before reporting review findings.

**Negative examples**
- Schematic: a completed systematic review reports prospective PROSPERO protocol registration and its completed evidence synthesis; citing a protocol is not sufficient for ProtocolFunction.
- A computer-science review discusses a cryptographic security protocol but does not publish a protocol for reviewing literature.

---

## revmeta:hasEvidenceSourceRole — evidence source role

**Tier:** `CORE_FACET`  
**Definition:** Relates the review to semantic roles played by sources that materially contribute analyzable evidence to the included corpus, including primary/secondary/survey/practice-based evidence and methodological-guidance evidence.

**Boundary:** Source roles may coexist. MethodologicalGuidanceSource is role-based, not a document type: a Guideline/Standard/JournalArticle can bear this role, and a methodological empirical study can additionally be PrimaryStudyReport if both roles are material. Unit of analysis: the INCLUDED_CORPUS. One included source bearing the role may suffice **only if that source materially contributes evidence to the central analysis**; an incidental mention or bibliography citation is insufficient. No minimum percentage of sources is imposed.

### `revmeta:hasEvidenceSourceRole.PrimaryStudyReport` — Primary study report

**Depth:** `CORE_FACET`  
**Definition:** An included source whose semantic role is to report original primary research that contributes analyzable evidence to the review.

**CODE WHEN**
- Gate 1 — inclusion: Original primary research reports are part of the INCLUDED_CORPUS of the OWN_REVIEW.
- Gate 2 — role fit: The sources report original primary research (their own data, experiments, observations, or original technical results).
- Gate 3 — analyzed: At least one such source is ANALYZED: its content is synthesized, categorized, compared, or interpreted in the main analysis.

**DO NOT CODE WHEN**
- Do not infer from isolated/background primary-study citations or document format alone.

**Boundary notes**
- Document type does not determine primary-study role.
- Code only if primary reports materially contribute analyzable evidence.
- A formal included-study table is helpful but not required for narrative surveys when the role is clear from the substantive analysis.

**Positive examples**
- Schematic: the included-studies table identifies original empirical studies whose results are substantively compared or interpreted in the synthesis.

**Negative examples**
- Primary study report sources are mentioned in background/search eligibility but are not shown to contribute analyzable evidence to the final corpus.
- Primary studies are cited in the introduction to motivate the review, while the included corpus consists only of prior reviews.

### `revmeta:hasEvidenceSourceRole.SecondaryStudyReport` — Secondary study report

**Depth:** `CORE_FACET`  
**Definition:** An included source whose semantic role is to report a prior secondary synthesis such as a review or meta-analysis.

**CODE WHEN**
- Gate 1 — inclusion: Prior reviews, meta-analyses, or other secondary syntheses are part of the INCLUDED_CORPUS of the OWN_REVIEW.
- Gate 2 — role fit: The sources report a prior secondary synthesis such as a review or meta-analysis, whether or not they are the sole corpus type.
- Gate 3 — analyzed: At least one such source is ANALYZED: its content is synthesized, categorized, compared, or interpreted in the main analysis.

**DO NOT CODE WHEN**
- Do not code reviews cited only for background/positioning.

**Boundary notes**
- Do not infer from a paper being called a review unless it is included as evidence.
- ExistingSurvey is not automatically co-coded; apply each role definition independently.

**Positive examples**
- Schematic: an umbrella review extracts and compares pooled estimates from included meta-analyses, showing the material role of prior secondary syntheses.

**Negative examples**
- Secondary study report sources are mentioned in background/search eligibility but are not shown to contribute analyzable evidence to the final corpus.
- Related Work compares the present survey with five earlier reviews; none is part of the analyzed corpus.

### `revmeta:hasEvidenceSourceRole.ExistingSurvey` — Existing survey

**Depth:** `CORE_FACET`  
**Definition:** An included source whose semantic role is an existing survey publication that is itself analyzed by the current review/survey.

**CODE WHEN**
- Gate 1 — inclusion: Existing survey publications are part of the INCLUDED_CORPUS of the OWN_REVIEW.
- Gate 2 — role fit: The included sources are existing field-organizing survey publications whose own survey coverage, structure, findings or concepts are relevant to the current review. An existing survey is **not excluded** simply because it also synthesizes findings from primary studies; independently evaluate SecondaryStudyReport.
- Gate 3 — analyzed: At least one such source is ANALYZED: its content is synthesized, categorized, compared, or interpreted in the main analysis.

**DO NOT CODE WHEN**
- Do not code the current paper's own SurveyFunction here.
- Do not infer from references to surveys in background.

**Boundary notes**
- An included survey publication is substantively used as evidence.
- Do not automatically treat it as SecondaryStudyReport, nor treat the roles as exclusive; co-code only when the survey also satisfies the independent SecondaryStudyReport gates.

**Positive examples**
- Schematic: a tertiary study includes earlier field-organizing surveys of X and substantively compares their coverage, methodological classifications and taxonomies.

**Negative examples**
- Existing survey sources are mentioned in background/search eligibility but are not shown to contribute analyzable evidence to the final corpus.
- The current paper calls itself a survey; this is its own SurveyFunction, not an included-source role.
- An included questionnaire-based primary study is labeled 'survey' but does not function as a survey of existing research literature.

### `revmeta:hasEvidenceSourceRole.PracticeBasedSource` — Practice-based source

**Depth:** `CORE_FACET`  
**Definition:** An included source whose evidential role is to contribute practitioner, professional, operational, organizational, policy/practice, or other practice-origin knowledge/data substantively to the synthesis, regardless of document format.

**CODE WHEN**
- Gate 1 — inclusion: Institutional, organizational, government, professional, or practitioner-origin sources are part of the INCLUDED_CORPUS of the OWN_REVIEW.
- Gate 2 — role fit: The sources contribute operational, practice, or policy evidence or data, regardless of document format.
- Gate 3 — analyzed: At least one such source is ANALYZED: its content is synthesized, categorized, compared, or interpreted in the main analysis.

**DO NOT CODE WHEN**
- Do not classify methodological guidance as practice-based solely because it gives recommendations.
- Document type or grey-literature status alone is insufficient.

**Boundary notes**
- Organizational/government reports can qualify when they materially provide operational/practice/policy evidence. Methodological guidance is coded under MethodologicalGuidanceSource.

**Positive examples**
- Schematic: professional implementation reports and practitioner case studies contribute operational data that the review synthesizes, independently of journal or grey-literature format.

**Negative examples**
- Practice-based sources are mentioned in background/search eligibility but are not shown to contribute analyzable evidence to the final corpus.
- A reporting guideline for trials is included for its methodological recommendations; evaluate MethodologicalGuidanceSource.

### `revmeta:hasEvidenceSourceRole.MethodologicalGuidanceSource` — Methodological guidance source

**Depth:** `CORE_FACET`  
**Definition:** An included source whose evidential role is to provide methodological knowledge, guidance, recommendations, reporting/conduct guidance, or method-focused evidence about how research, reviews, evidence synthesis, appraisal, measurement, or reporting should be designed or performed, where that methodological content materially contributes to the review synthesis.

**CODE WHEN**
- Gate 1 — inclusion: Guidance documents, methodological recommendations, methodological studies, reporting/conduct guidance, or comparable method-focused sources are part of the INCLUDED_CORPUS of the OWN_REVIEW.
- Gate 2 — role fit: The sources provide methodological knowledge about how research, reviews, evidence synthesis, appraisal, measurement, or reporting should be designed or performed.
- Gate 3 — analyzed: At least one such source is ANALYZED: its content is synthesized, categorized, compared, or interpreted in the main analysis.

**DO NOT CODE WHEN**
- Do not code domain-practice/policy guidance as methodological guidance when its role is operational or clinical/professional practice; evaluate PracticeBasedSource instead.
- Do not infer from document type alone: a Guideline or Standard document is not automatically a MethodologicalGuidanceSource.
- Do not code methodological guidance cited only as the current review’s own procedural authority unless it is itself part of the analyzed evidence corpus.

**Boundary notes**
- This is an evidence-source role, not a document type. It is independent of Guideline, Standard, JournalArticle, TechnicalReport, etc.
- It can co-occur with PrimaryStudyReport or SecondaryStudyReport when the same included source materially bears both roles.

**Positive examples**
- A scoping review synthesizes reporting recommendations and methodological guidance studies to compare how mapping reviews should be conducted and reported.
- A review analyzes methodological papers and guidance documents about automation or evidence-synthesis methods as evidence units.

**Negative examples**
- The authors state that they followed PRISMA or Cochrane guidance, but those documents are not analyzed as evidence.
- A clinical guideline is included for its practice recommendations rather than methodological guidance; evaluate PracticeBasedSource and document type independently.

---

## revmeta:hasSourceDocumentType — source document type

**Tier:** `OPTIONAL_DETAIL`  
**Definition:** Relates the review to document or publication types demonstrably present in the included analyzable corpus.

**Boundary:** Documentary forms are independent of evidence roles and corpus-composition boundedness. Do not import the stronger bounded-final-corpus threshold from hasCorpusComposition into source-document presence decisions. Unit of analysis: the INCLUDED_CORPUS; one demonstrated **included analyzable source** of the type can suffice. An eligibility restriction proves presence only together with a nonempty realized included corpus and no reported exceptions. Do not import hasCorpusComposition bounded-final-corpus tests.

### `revmeta:hasSourceDocumentType.JournalArticle` — Journal article

**Depth:** `OPTIONAL_DETAIL`  
**Definition:** A scholarly article published in a journal.

**CODE WHEN**
- Gate 1 — demonstrated inclusion: At least one source in the INCLUDED_CORPUS is identified as a journal article by the included-source list, table, appendix, or corpus description; OR a mandatory type-restrictive eligibility rule, a reported nonempty realized INCLUDED_CORPUS and no stated exceptions together establish that the included sources are of this type.
- Gate 2 — type fit: The identified source is a scholarly article published in a journal, according to the venue information or the review's own typing of its sources.

**DO NOT CODE WHEN**
- An allowed/eligible-type list alone is insufficient.
- Search scope alone is insufficient.
- Reference-list formatting alone is insufficient.

**Boundary notes**
- The review's own typing of an included source is useful positive evidence unless contradicted by the source's actual venue/type; do not infer from reference formatting or the databases searched.
- Code the **version actually included**: a journal article extending an earlier conference paper is JournalArticle when that journal version is in the analyzed corpus, not merely because a later version exists. Distinct separately included versions must be independently evidenced.

**Positive examples**
- The final included-corpus table or text demonstrates at least one included journal article.

**Negative examples**
- The protocol says that journal article sources were eligible, but the final corpus does not demonstrate that any were included.
- The reference list contains many journal references, but the publication never identifies which sources form the included corpus.

### `revmeta:hasSourceDocumentType.ConferencePaper` — Conference paper

**Depth:** `OPTIONAL_DETAIL`  
**Definition:** A paper published in or as part of a scholarly conference/proceedings venue.

**CODE WHEN**
- Gate 1 — demonstrated inclusion: At least one source in the INCLUDED_CORPUS is identified as a conference paper by the included-source list, table, appendix, or corpus description; OR a mandatory type-restrictive eligibility rule, a reported nonempty realized INCLUDED_CORPUS and no stated exceptions together establish that the included sources are of this type.
- Gate 2 — type fit: The identified source is a paper published in or as part of a scholarly conference or proceedings venue, including workshop papers published in proceedings.

**DO NOT CODE WHEN**
- An allowed/eligible-type list alone is insufficient.
- Search scope alone is insufficient.
- Reference-list formatting alone is insufficient.

**Boundary notes**
- Proceedings-paper publication genre is distinct from the publisher's book-series imprint; identify the **included paper** as ConferencePaper if supported, without automatically co-coding or excluding an independently included book/chapter.
- Code the version actually included; do not add JournalArticle for a later extended version of the same work.

**Positive examples**
- The final included-corpus table or text demonstrates at least one included conference paper.

**Negative examples**
- The protocol says that conference paper sources were eligible, but the final corpus does not demonstrate that any were included.
- The review searched two proceedings databases, but no included source is identified as a conference paper.

### `revmeta:hasSourceDocumentType.Preprint` — Preprint

**Depth:** `OPTIONAL_DETAIL`  
**Definition:** A manuscript publicly disseminated before or without formal version-of-record publication.

**CODE WHEN**
- Gate 1 — demonstrated inclusion: At least one source in the INCLUDED_CORPUS is identified as a preprint by the included-source list, table, appendix, or corpus description; OR a mandatory type-restrictive eligibility rule, a reported nonempty realized INCLUDED_CORPUS and no stated exceptions together establish that the included sources are of this type.
- Gate 2 — type fit: The identified source is a manuscript publicly disseminated before or without formal version-of-record publication.

**DO NOT CODE WHEN**
- An allowed/eligible-type list alone is insufficient.
- Search scope alone is insufficient.
- Reference-list formatting alone is insufficient.

**Boundary notes**
- Code the version actually included; do not automatically add JournalArticle for a later version of the same work. If two separately included versions are actually analyzed, evaluate each type independently, without inferring version duplication from metadata.
- For corpus composition, RevMeta operationally treats scholarly preprints as academic literature unless contrary corpus logic is explicit.

**Positive examples**
- The final included-corpus table or text demonstrates at least one included preprint.

**Negative examples**
- The protocol says that preprint sources were eligible, but the final corpus does not demonstrate that any were included.
- An included work carries a preprint-server identifier in the reference list, while the included-studies table lists its journal version.

### `revmeta:hasSourceDocumentType.Thesis` — Thesis

**Depth:** `OPTIONAL_DETAIL`  
**Definition:** A dissertation or thesis submitted for an academic degree.

**CODE WHEN**
- Gate 1 — demonstrated inclusion: At least one source in the INCLUDED_CORPUS is identified as a thesis by the included-source list, table, appendix, or corpus description; OR a mandatory type-restrictive eligibility rule, a reported nonempty realized INCLUDED_CORPUS and no stated exceptions together establish that the included sources are of this type.
- Gate 2 — type fit: The identified source is a dissertation or thesis submitted for an academic degree.

**DO NOT CODE WHEN**
- An allowed/eligible-type list alone is insufficient.
- Search scope alone is insufficient.
- Reference-list formatting alone is insufficient.

**Boundary notes**
- Doctoral and master's theses both qualify.
- A journal article derived from a thesis is typed as JournalArticle, not Thesis.

**Positive examples**
- The final included-corpus table or text demonstrates at least one included thesis.

**Negative examples**
- The protocol says that thesis sources were eligible, but the final corpus does not demonstrate that any were included.
- Eligibility criteria state that dissertations were excluded; this is explicit counter-evidence, not merely missing evidence.

### `revmeta:hasSourceDocumentType.TechnicalReport` — Technical report

**Depth:** `OPTIONAL_DETAIL`  
**Definition:** A formal technical or research report issued outside ordinary journal/conference publication.

**CODE WHEN**
- Gate 1 — demonstrated inclusion: At least one source in the INCLUDED_CORPUS is identified as a technical report by the included-source list, table, appendix, or corpus description; OR a mandatory type-restrictive eligibility rule, a reported nonempty realized INCLUDED_CORPUS and no stated exceptions together establish that the included sources are of this type.
- Gate 2 — type fit: The identified source is a formal technical or research report issued outside ordinary journal/conference publication.

**DO NOT CODE WHEN**
- An allowed/eligible-type list alone is insufficient.
- Search scope alone is insufficient.
- Reference-list formatting alone is insufficient.

**Boundary notes**
- Distinguish from WhitePaper by purpose/provenance: technical/research reporting versus advocacy/authoritative explanatory document.

**Positive examples**
- The final included-corpus table or text demonstrates at least one included technical report.

**Negative examples**
- The protocol says that technical report sources were eligible, but the final corpus does not demonstrate that any were included.
- An included industry document self-identifies as a white paper; evaluate WhitePaper.

### `revmeta:hasSourceDocumentType.WhitePaper` — White paper

**Depth:** `OPTIONAL_DETAIL`  
**Definition:** An authoritative or policy/industry-oriented white paper used as an included source.

**CODE WHEN**
- Gate 1 — demonstrated inclusion: At least one source in the INCLUDED_CORPUS is identified as a white paper by the included-source list, table, appendix, or corpus description; OR a mandatory type-restrictive eligibility rule, a reported nonempty realized INCLUDED_CORPUS and no stated exceptions together establish that the included sources are of this type.
- Gate 2 — type fit: The identified source is an authoritative or policy/industry-oriented white paper, judged by source self-identification and purpose.

**DO NOT CODE WHEN**
- An allowed/eligible-type list alone is insufficient.
- Search scope alone is insufficient.
- Reference-list formatting alone is insufficient.

**Boundary notes**
- Distinguish from TechnicalReport; use source self-identification and purpose rather than publisher type alone.

**Positive examples**
- The final included-corpus table or text demonstrates at least one included white paper.

**Negative examples**
- The protocol says that white paper sources were eligible, but the final corpus does not demonstrate that any were included.
- An included research-institute report presents study results and does not call itself a white paper; evaluate TechnicalReport.

### `revmeta:hasSourceDocumentType.Guideline` — Guideline

**Depth:** `OPTIONAL_DETAIL`  
**Definition:** A formal guideline or recommendations document used as an included source.

**CODE WHEN**
- Gate 1 — demonstrated inclusion: At least one source in the INCLUDED_CORPUS is identified as a guideline by the included-source list, table, appendix, or corpus description; OR a mandatory type-restrictive eligibility rule, a reported nonempty realized INCLUDED_CORPUS and no stated exceptions together establish that the included sources are of this type.
- Gate 2 — type fit: The identified source is a formal guideline or recommendations document, including guidance on research methods, reporting, conduct, clinical/professional practice or policy. The type is determined by the included document's nature, not the subject area of its recommendations.

**DO NOT CODE WHEN**
- An allowed/eligible-type list alone is insufficient.
- Search scope alone is insufficient.
- Reference-list formatting alone is insufficient.

**Boundary notes**
- A guideline gives recommendations, including recommendations for research methods, reporting, practice or policy; a Standard is issued as a formal technical/professional/regulatory standard. The distinction is documentary, not whether recommendations are 'methodological'.
- A methodological reporting guideline can be `Guideline` as document type without automatically being `MethodologicalGuidanceSource`; that separate role requires substantive analyzed use.

**Positive examples**
- The final included-corpus table or text demonstrates at least one included guideline.

**Negative examples**
- The protocol says that guideline sources were eligible, but the final corpus does not demonstrate that any were included.
- An included document from a standards body sets normative requirements; evaluate Standard.

### `revmeta:hasSourceDocumentType.EditorialCommentary` — Editorial or commentary

**Depth:** `OPTIONAL_DETAIL`  
**Definition:** An editorial, commentary, viewpoint, or comparable short opinion/interpretive publication used as an included source.

**CODE WHEN**
- Gate 1 — demonstrated inclusion: At least one source in the INCLUDED_CORPUS is identified as an editorial or commentary by the included-source list, table, appendix, or corpus description; OR a mandatory type-restrictive eligibility rule, a reported nonempty realized INCLUDED_CORPUS and no stated exceptions together establish that the included sources are of this type.
- Gate 2 — type fit: The identified source is a formal editorial, commentary, viewpoint, or comparably short opinion/interpretive publication. A publication explicitly classified as `Perspective` may qualify if its actual document form matches this definition; a generic interpretive passage alone is insufficient.

**DO NOT CODE WHEN**
- An allowed/eligible-type list alone is insufficient.
- Search scope alone is insufficient.
- Reference-list formatting alone is insufficient.

**Boundary notes**
- Distinguish a formally published editorial/commentary/viewpoint or comparable short interpretive publication from an informal BlogPost. Do not automatically exclude a formal `Perspective` genre, but its article-type label alone is not proof of inclusion in the analyzable corpus.

**Positive examples**
- The final included-corpus table or text demonstrates at least one included editorial or commentary.

**Negative examples**
- The protocol says that editorial or commentary sources were eligible, but the final corpus does not demonstrate that any were included.
- An included entry by a journal editor on a personal website is not a formal editorial; evaluate BlogPost.

### `revmeta:hasSourceDocumentType.BlogPost` — Blog post

**Depth:** `OPTIONAL_DETAIL`  
**Definition:** A blog or web-post publication used as an included source.

**CODE WHEN**
- Gate 1 — demonstrated inclusion: At least one source in the INCLUDED_CORPUS is identified as a blog post by the included-source list, table, appendix, or corpus description; OR a mandatory type-restrictive eligibility rule, a reported nonempty realized INCLUDED_CORPUS and no stated exceptions together establish that the included sources are of this type.
- Gate 2 — type fit: The identified source is substantively a **blog or web-post publication**, established from the publication format and context. A date and personal byline are useful bibliographic cues but are **not mandatory**: institutional, anonymous or undated posts can qualify when their post format is evident.

**DO NOT CODE WHEN**
- An allowed/eligible-type list alone is insufficient.
- Search scope alone is insufficient.
- Reference-list formatting alone is insufficient.

**Boundary notes**
- A web page is not automatically a blog post: assess post/article format, site context and source provenance. A software manual, product landing page or constantly maintained reference page is not a BlogPost merely because it is online.

**Positive examples**
- The final included-corpus table or text demonstrates at least one included blog post.

**Negative examples**
- The protocol says that blog post sources were eligible, but the final corpus does not demonstrate that any were included.
- An included vendor product page is a web page but not a dated authored post.

### `revmeta:hasSourceDocumentType.BookOrChapter` — Book or chapter

**Depth:** `OPTIONAL_DETAIL`  
**Definition:** A book or book chapter used as an included source.

**CODE WHEN**
- Gate 1 — demonstrated inclusion: At least one source in the INCLUDED_CORPUS is identified as a book or book chapter by the included-source list, table, appendix, or corpus description; OR a mandatory type-restrictive eligibility rule, a reported nonempty realized INCLUDED_CORPUS and no stated exceptions together establish that the included sources are of this type.
- Gate 2 — type fit: The identified source is a monograph, an edited book, or a chapter in one.

**DO NOT CODE WHEN**
- An allowed/eligible-type list alone is insufficient.
- Search scope alone is insufficient.
- Reference-list formatting alone is insufficient.

**Boundary notes**
- Monographs and chapters of edited volumes both qualify.
- A conference paper appearing in a book-form proceedings volume remains a ConferencePaper; do not infer BookOrChapter merely from a book-series imprint. If a **separately included** monograph/edited-book chapter is itself an evidence unit, evaluate BookOrChapter on its own documentary evidence instead of imposing a global mutual-exclusion axiom.

**Positive examples**
- The final included-corpus table or text demonstrates at least one included book or chapter.

**Negative examples**
- The protocol says that book or chapter sources were eligible, but the final corpus does not demonstrate that any were included.
- An included paper appears in conference proceedings published in a book series; evaluate ConferencePaper.

### `revmeta:hasSourceDocumentType.Documentation` — Documentation

**Depth:** `OPTIONAL_DETAIL`  
**Definition:** Technical, software, platform, API, or other formal documentation used as an included source.

**CODE WHEN**
- Gate 1 — demonstrated inclusion: At least one source in the INCLUDED_CORPUS is identified as documentation by the included-source list, table, appendix, or corpus description; OR a mandatory type-restrictive eligibility rule, a reported nonempty realized INCLUDED_CORPUS and no stated exceptions together establish that the included sources are of this type.
- Gate 2 — type fit: The identified source is technical, software, platform, API, or other formal documentation.

**DO NOT CODE WHEN**
- An allowed/eligible-type list alone is insufficient.
- Search scope alone is insufficient.
- Reference-list formatting alone is insufficient.

**Boundary notes**
- Distinguish technical/software/API documentation from ProgrammeManual and from general web pages.

**Positive examples**
- The final included-corpus table or text demonstrates at least one included documentation source.

**Negative examples**
- The protocol says that documentation sources were eligible, but the final corpus does not demonstrate that any were included.
- An included manual describes how a programme is delivered; evaluate ProgrammeManual.

### `revmeta:hasSourceDocumentType.Standard` — Standard

**Depth:** `OPTIONAL_DETAIL`  
**Definition:** A formal technical, professional, or regulatory standard used as an included source.

**CODE WHEN**
- Gate 1 — demonstrated inclusion: At least one source in the INCLUDED_CORPUS is identified as a standard by the included-source list, table, appendix, or corpus description; OR a mandatory type-restrictive eligibility rule, a reported nonempty realized INCLUDED_CORPUS and no stated exceptions together establish that the included sources are of this type.
- Gate 2 — type fit: The identified source is a formal technical, professional, or regulatory standard that sets normative requirements.

**DO NOT CODE WHEN**
- An allowed/eligible-type list alone is insufficient.
- Search scope alone is insufficient.
- Reference-list formatting alone is insufficient.

**Boundary notes**
- This is the documentary form of an included standards publication.
- Do not confuse with revmeta:hasAnalyticalObjectType.Standard, which asks whether standards are themselves analyzed.

**Positive examples**
- The final included-corpus table or text demonstrates at least one included standard.

**Negative examples**
- The protocol says that standard sources were eligible, but the final corpus does not demonstrate that any were included.
- The review reports compliance with a reporting standard that is not among the included sources.

### `revmeta:hasSourceDocumentType.ProgrammeManual` — Programme manual

**Depth:** `OPTIONAL_DETAIL`  
**Definition:** A manual describing the operation, delivery, or procedures of a programme/intervention used as an included source.

**CODE WHEN**
- Gate 1 — demonstrated inclusion: At least one source in the INCLUDED_CORPUS is identified as a programme manual by the included-source list, table, appendix, or corpus description; OR a mandatory type-restrictive eligibility rule, a reported nonempty realized INCLUDED_CORPUS and no stated exceptions together establish that the included sources are of this type.
- Gate 2 — type fit: The identified source is a manual describing the operation, delivery, or procedures of a programme or intervention.

**DO NOT CODE WHEN**
- An allowed/eligible-type list alone is insufficient.
- Search scope alone is insufficient.
- Reference-list formatting alone is insufficient.

**Boundary notes**
- Distinguish operational programme/intervention manual from general Documentation or Guideline.

**Positive examples**
- The final included-corpus table or text demonstrates at least one included programme manual.

**Negative examples**
- The protocol says that programme manual sources were eligible, but the final corpus does not demonstrate that any were included.
- An included API reference is technical documentation; evaluate Documentation.

---

## revmeta:hasAnalyticalObjectType — analytical object type

**Tier:** `CORE_FACET`  
**Definition:** Relates the review to broad categories that themselves function as material analytical dimensions or direct targets of cross-corpus comparison, classification, mapping, appraisal, aggregation, interpretation, or synthesis. Mere evidence-carrier status, routine extraction, evaluation context, or named-instance occurrence is insufficient.

**Boundary:** Multi-label coexistence is allowed only when each neighbor has independent material evidence. Do not co-code broader/adjacent terms merely because one concrete object can be described in several everyday-language ways. Unit of analysis: the analysis performed by the OWN_REVIEW over its INCLUDED_CORPUS.

### `revmeta:hasAnalyticalObjectType.Study` — Study

**Depth:** `CORE_FACET`  
**Definition:** A primary study treated as an analytical carrier/object whose study-level design, setting, quality, methodology, population, distribution, or other study-level characteristics are themselves materially synthesized.

**CODE WHEN**
- Gate 1 — reviewed-literature origin: The studies are evidenced in the reviewed literature/domain or analyzed corpus, **rather than being only a newly produced artifact of OWN_REVIEW**. Review-created plots, aggregations or conceptual syntheses may nonetheless substantiate analysis of the underlying source-domain objects; do not misclassify those review outputs as pre-existing input objects.
- Gate 2 — object-level treatment: OBJECT_LEVEL: study-level characteristics (design, setting, quality, methodology, population, distribution) are themselves compared, mapped, appraised, or synthesized.
- Gate 3 — substantive cross-corpus treatment: The object category is materially compared, classified, aggregated, appraised, mapped, interpreted or synthesized **across the reviewed corpus**, drawing on relevant evidence from more than one included source. This may be demonstrated by a sustained comparative argument, narrative synthesis, table, figure, or analytical classification **without requiring any particular document format or paragraph count**. Mere extraction/listing of routine attributes, background citation, evaluation context or a named-instance mention is insufficient.

**DO NOT CODE WHEN**
- Do not code Study merely because primary studies are the evidence sources or because their findings are synthesized.

**Boundary notes**
- Evidence-source role PrimaryStudyReport does not entail analytical-object Study.

**Positive examples**
- A section and a table analyze the distribution of study designs, sample sizes, and risk-of-bias ratings across the included studies and interpret the pattern.

**Negative examples**
- A characteristics-of-included-studies table lists design and sample size per study, but the synthesis addresses only the studies' findings.

### `revmeta:hasAnalyticalObjectType.EffectEstimate` — Effect estimate

**Depth:** `CORE_FACET`  
**Definition:** A quantitative effect/performance estimate or comparable normalized quantitative result that is itself extracted, compared, or aggregated across sources.

**CODE WHEN**
- Gate 1 — reviewed-literature origin: The effect or performance estimates are evidenced in the reviewed literature/domain or analyzed corpus, **rather than being only a newly produced artifact of OWN_REVIEW**. Review-created plots, aggregations or conceptual syntheses may nonetheless substantiate analysis of the underlying source-domain objects; do not misclassify those review outputs as pre-existing input objects.
- Gate 2 — object-level treatment: OBJECT_LEVEL: source-reported effect sizes, odds/risk ratios, standardized effects or **directly comparable normalized performance deltas** are extracted and **substantively analyzed** through cross-source comparison, synthesis, aggregation, appraisal or interpretation. A pooled meta-analysis is **not required**, but unnormalized/incomparable raw scores are not effect estimates merely by being numerical.
- Gate 3 — substantive cross-corpus treatment: The object category is materially compared, classified, aggregated, appraised, mapped, interpreted or synthesized **across the reviewed corpus**, drawing on relevant evidence from more than one included source. This may be demonstrated by a sustained comparative argument, narrative synthesis, table, figure, or analytical classification **without requiring any particular document format or paragraph count**. Mere extraction/listing of routine attributes, background citation, evaluation context or a named-instance mention is insufficient.

**DO NOT CODE WHEN**
- Do not code simple raw metrics/counts that are not treated as comparable effect/performance estimates across sources.

**Boundary notes**
- Operational scope is cross-domain: comparable computational performance deltas may qualify when functioning analogously to effect estimates.

**Positive examples**
- Schematic: OWN_REVIEW compares source-level standardized mean differences across trials and may display them in a newly generated forest plot; the plot is an output, while source estimates are the analytical inputs.

**Negative examples**
- A table reports each paper's accuracy on different datasets under different protocols, with no normalization or cross-source comparison of the values.

### `revmeta:hasAnalyticalObjectType.ExistingReview` — Existing review

**Depth:** `CORE_FACET`  
**Definition:** A prior review publication whose review-level design, scope, quality, methods, coverage, or conclusions are themselves materially compared/appraised/mapped as review objects.

**CODE WHEN**
- Gate 1 — reviewed-literature origin: The prior reviews are evidenced in the reviewed literature/domain or analyzed corpus, **rather than being only a newly produced artifact of OWN_REVIEW**. Review-created plots, aggregations or conceptual syntheses may nonetheless substantiate analysis of the underlying source-domain objects; do not misclassify those review outputs as pre-existing input objects.
- Gate 2 — object-level treatment: OBJECT_LEVEL: the review-level design, scope, quality, methods, coverage, or conclusions of prior reviews are compared, appraised, or mapped.
- Gate 3 — substantive cross-corpus treatment: The object category is materially compared, classified, aggregated, appraised, mapped, interpreted or synthesized **across the reviewed corpus**, drawing on relevant evidence from more than one included source. This may be demonstrated by a sustained comparative argument, narrative synthesis, table, figure, or analytical classification **without requiring any particular document format or paragraph count**. Mere extraction/listing of routine attributes, background citation, evaluation context or a named-instance mention is insufficient.

**DO NOT CODE WHEN**
- Do not code merely because prior reviews are evidence carriers or citations.

**Boundary notes**
- EvidenceSourceRole SecondaryStudyReport does not entail AnalyticalObjectType ExistingReview.

**Positive examples**
- A table appraises 14 prior systematic reviews with a review-quality instrument and compares their scope and conclusions.

**Negative examples**
- A review aggregates effect estimates extracted from prior reviews **but never analyzes the prior reviews' own review-level scope, methods, quality, coverage or conclusions as distinct comparative objects**.

### `revmeta:hasAnalyticalObjectType.ExistingSurvey` — Existing survey

**Depth:** `CORE_FACET`  
**Definition:** A prior survey publication whose survey-level scope, organization, coverage, methods, or features are directly compared, classified, appraised, or synthesized.

**CODE WHEN**
- Gate 1 — reviewed-literature origin: The prior surveys are evidenced in the reviewed literature/domain or analyzed corpus, **rather than being only a newly produced artifact of OWN_REVIEW**. Review-created plots, aggregations or conceptual syntheses may nonetheless substantiate analysis of the underlying source-domain objects; do not misclassify those review outputs as pre-existing input objects.
- Gate 2 — object-level treatment: OBJECT_LEVEL: the survey-level scope, organization, coverage, methods, or features of prior surveys are directly compared, classified, appraised, or synthesized.
- Gate 3 — substantive cross-corpus treatment: The object category is materially compared, classified, aggregated, appraised, mapped, interpreted or synthesized **across the reviewed corpus**, drawing on relevant evidence from more than one included source. This may be demonstrated by a sustained comparative argument, narrative synthesis, table, figure, or analytical classification **without requiring any particular document format or paragraph count**. Mere extraction/listing of routine attributes, background citation, evaluation context or a named-instance mention is insufficient.

**DO NOT CODE WHEN**
- Do not code surveys discussed only in Related Work or used as background evidence.

**Boundary notes**
- EvidenceSourceRole ExistingSurvey does not entail AnalyticalObjectType ExistingSurvey.
- A survey-comparison matrix counts only when its content is interpreted as a review result; a novelty-positioning table in the Introduction or Related Work does not pass Gate 3 by itself.

**Positive examples**
- A comparison matrix contrasts nine earlier surveys by covered topics, taxonomy used, and time span, and the text interprets the coverage gaps as a result of the review.

**Negative examples**
- A Related Work table positions the paper against earlier surveys only to justify its novelty; the surveys are not synthesized as objects.

### `revmeta:hasAnalyticalObjectType.ResearchMethod` — Research method

**Depth:** `CORE_FACET`  
**Definition:** A method for conducting research, evaluation, measurement, evidence synthesis, or empirical investigation that is itself materially compared, classified, appraised, or synthesized. It does not include domain technical/computational techniques merely because authors call them methods or approaches.

**CODE WHEN**
- Gate 1 — reviewed-literature origin: The research methods are evidenced in the reviewed literature/domain or analyzed corpus, **rather than being only a newly produced artifact of OWN_REVIEW**. Review-created plots, aggregations or conceptual syntheses may nonetheless substantiate analysis of the underlying source-domain objects; do not misclassify those review outputs as pre-existing input objects.
- Gate 2 — object-level treatment: OBJECT_LEVEL: methods for conducting research, evaluation, measurement, evidence synthesis, or empirical investigation (study designs, statistical/analytical methods, evaluation methodologies, qualitative/quantitative research procedures) are compared, categorized, appraised, or synthesized as objects of the review rather than as methods used by the current review.
- Gate 3 — substantive cross-corpus treatment: The object category is materially compared, classified, aggregated, appraised, mapped, interpreted or synthesized **across the reviewed corpus**, drawing on relevant evidence from more than one included source. This may be demonstrated by a sustained comparative argument, narrative synthesis, table, figure, or analytical classification **without requiring any particular document format or paragraph count**. Mere extraction/listing of routine attributes, background citation, evaluation context or a named-instance mention is insufficient.

**DO NOT CODE WHEN**
- Do not code domain techniques for solving the subject-matter task (e.g., prompting, retrieval, fine-tuning, ranking, reasoning, generation pipelines) merely because the source calls them methods/approaches.
- Do not code the current review’s own synthesis method here; use usesSynthesisMethod.

**Boundary notes**
- ResearchMethod answers “how was research/evaluation/investigation conducted?”. Technical computational procedures answering “how does the system solve the domain task?” belong under Algorithm/ComputationalModel/Architecture as appropriate.

**Positive examples**
- A section classifies the evaluation methodologies used by included studies (user study, benchmark test, simulation) and appraises their validity.

**Negative examples**
- A survey of retrieval-augmented generation compares 'methods' such as retrievers and prompting strategies; these are domain techniques, so evaluate Algorithm.

### `revmeta:hasAnalyticalObjectType.ComputationalModel` — Computational model

**Depth:** `CORE_FACET`  
**Definition:** A computational or machine-learning model family or model instance treated as a material object of comparison, characterization, or synthesis.

**CODE WHEN**
- Gate 1 — reviewed-literature origin: The computational or machine-learning models are evidenced in the reviewed literature/domain or analyzed corpus, **rather than being only a newly produced artifact of OWN_REVIEW**. Review-created plots, aggregations or conceptual syntheses may nonetheless substantiate analysis of the underlying source-domain objects; do not misclassify those review outputs as pre-existing input objects.
- Gate 2 — object-level treatment: OBJECT_LEVEL: model families or model instances are directly compared, classified, characterized, or evaluated as objects.
- Gate 3 — substantive cross-corpus treatment: The object category is materially compared, classified, aggregated, appraised, mapped, interpreted or synthesized **across the reviewed corpus**, drawing on relevant evidence from more than one included source. This may be demonstrated by a sustained comparative argument, narrative synthesis, table, figure, or analytical classification **without requiring any particular document format or paragraph count**. Mere extraction/listing of routine attributes, background citation, evaluation context or a named-instance mention is insufficient.

**DO NOT CODE WHEN**
- Do not code when model type is only a routine attribute used to classify studies.

**Boundary notes**
- Distinguish model/model family from Algorithm (procedure) and Architecture (structural organization).
- Named model instances remain entity-extension data; the RevMeta core assertion is the broad object category.

**Positive examples**
- A section compares transformer, recurrent, and graph model families and tabulates their reported properties across included papers.

**Negative examples**
- The extraction table records 'model used' for each study as one column, and the analysis concerns clinical outcomes.

### `revmeta:hasAnalyticalObjectType.Algorithm` — Algorithm

**Depth:** `CORE_FACET`  
**Definition:** A computational or technical procedure, technique, strategy, or algorithmic approach for transforming inputs or solving a domain task that is itself materially compared, classified, evaluated, or synthesized.

**CODE WHEN**
- Gate 1 — reviewed-literature origin: The computational or technical procedures are evidenced in the reviewed literature/domain or analyzed corpus, **rather than being only a newly produced artifact of OWN_REVIEW**. Review-created plots, aggregations or conceptual syntheses may nonetheless substantiate analysis of the underlying source-domain objects; do not misclassify those review outputs as pre-existing input objects.
- Gate 2 — object-level treatment: OBJECT_LEVEL: computational/technical procedures, techniques, or strategy families (for example retrieval, ranking, prompting, fine-tuning, reasoning, search, optimization, generation) are compared, classified, evaluated, or synthesized.
- Gate 3 — substantive cross-corpus treatment: The object category is materially compared, classified, aggregated, appraised, mapped, interpreted or synthesized **across the reviewed corpus**, drawing on relevant evidence from more than one included source. This may be demonstrated by a sustained comparative argument, narrative synthesis, table, figure, or analytical classification **without requiring any particular document format or paragraph count**. Mere extraction/listing of routine attributes, background citation, evaluation context or a named-instance mention is insufficient.

**DO NOT CODE WHEN**
- Do not code research-study designs, statistical analysis methods, or evaluation/review methodology; those are ResearchMethod.
- Do not code a named algorithm mentioned only as an implementation detail or example.

**Boundary notes**
- The preferred label remains Algorithm for vocabulary stability, but operational scope includes materially analyzed computational/technical technique families. This is a label clarification, not a new class.

**Positive examples**
- The survey's core taxonomy classifies prompting and fine-tuning strategies and compares their trade-offs across papers.

**Negative examples**
- A named optimizer is mentioned as an implementation detail of one reviewed system.

### `revmeta:hasAnalyticalObjectType.Architecture` — Architecture

**Depth:** `CORE_FACET`  
**Definition:** A system, software, model, or technical architecture treated as a material object of comparison, classification, or synthesis.

**CODE WHEN**
- Gate 1 — reviewed-literature origin: The architectures are evidenced in the reviewed literature/domain or analyzed corpus, **rather than being only a newly produced artifact of OWN_REVIEW**. Review-created plots, aggregations or conceptual syntheses may nonetheless substantiate analysis of the underlying source-domain objects; do not misclassify those review outputs as pre-existing input objects.
- Gate 2 — object-level treatment: OBJECT_LEVEL: system, software, model, or technical architectures are compared or categorized, or their structural trade-offs are synthesized.
- Gate 3 — substantive cross-corpus treatment: The object category is materially compared, classified, aggregated, appraised, mapped, interpreted or synthesized **across the reviewed corpus**, drawing on relevant evidence from more than one included source. This may be demonstrated by a sustained comparative argument, narrative synthesis, table, figure, or analytical classification **without requiring any particular document format or paragraph count**. Mere extraction/listing of routine attributes, background citation, evaluation context or a named-instance mention is insufficient.

**DO NOT CODE WHEN**
- Do not code when 'architecture' is merely an attribute value assigned to studies.

**Boundary notes**
- Distinguish system/model structure from algorithm and from DesignArtifact output created by the review.

**Positive examples**
- A section contrasts centralized, federated, and edge architectures reported in the literature and synthesizes their trade-offs.

**Negative examples**
- 'Architecture type' is a column used to group studies, with no analysis of the architectures themselves.

### `revmeta:hasAnalyticalObjectType.Dataset` — Dataset

**Depth:** `CORE_FACET`  
**Definition:** A data collection/corpus whose dataset-level types, properties, availability, distribution, composition, limitations, or use patterns are themselves materially synthesized.

**CODE WHEN**
- Gate 1 — reviewed-literature origin: The datasets are evidenced in the reviewed literature/domain or analyzed corpus, **rather than being only a newly produced artifact of OWN_REVIEW**. Review-created plots, aggregations or conceptual syntheses may nonetheless substantiate analysis of the underlying source-domain objects; do not misclassify those review outputs as pre-existing input objects.
- Gate 2 — object-level treatment: OBJECT_LEVEL: dataset-level types, properties, availability, distribution, composition, limitations, or use patterns are categorized, compared, counted, characterized, or evaluated.
- Gate 3 — substantive cross-corpus treatment: The object category is materially compared, classified, aggregated, appraised, mapped, interpreted or synthesized **across the reviewed corpus**, drawing on relevant evidence from more than one included source. This may be demonstrated by a sustained comparative argument, narrative synthesis, table, figure, or analytical classification **without requiring any particular document format or paragraph count**. Mere extraction/listing of routine attributes, background citation, evaluation context or a named-instance mention is insufficient.

**DO NOT CODE WHEN**
- Do not code when a dataset merely identifies where another object (model/algorithm/framework) was evaluated.
- Do not infer Dataset solely because benchmark tables list dataset names.

**Boundary notes**
- Dataset and Benchmark may co-occur only when dataset characteristics are independently synthesized in addition to benchmark role.

**Positive examples**
- Schematic: a review compares datasets by modality, licensing, annotation scope and composition and interprets dataset-level coverage gaps (not just dataset identifiers in model-evaluation tables).

**Negative examples**
- Result tables list the dataset on which each model was evaluated.

### `revmeta:hasAnalyticalObjectType.Benchmark` — Benchmark

**Depth:** `CORE_FACET`  
**Definition:** A benchmark, benchmark suite/task, or dataset functioning as an evaluative reference whose benchmark role, coverage, design, usage, or comparative properties are themselves materially synthesized.

**CODE WHEN**
- Gate 1 — reviewed-literature origin: The benchmarks are evidenced in the reviewed literature/domain or analyzed corpus, **rather than being only a newly produced artifact of OWN_REVIEW**. Review-created plots, aggregations or conceptual syntheses may nonetheless substantiate analysis of the underlying source-domain objects; do not misclassify those review outputs as pre-existing input objects.
- Gate 2 — object-level treatment: OBJECT_LEVEL: the evaluative-reference role, coverage, design, usage, or comparative properties of benchmarks are compared, categorized, or counted and interpreted.
- Gate 3 — substantive cross-corpus treatment: The object category is materially compared, classified, aggregated, appraised, mapped, interpreted or synthesized **across the reviewed corpus**, drawing on relevant evidence from more than one included source. This may be demonstrated by a sustained comparative argument, narrative synthesis, table, figure, or analytical classification **without requiring any particular document format or paragraph count**. Mere extraction/listing of routine attributes, background citation, evaluation context or a named-instance mention is insufficient.

**DO NOT CODE WHEN**
- Do not code merely because papers report evaluation on named datasets or because generic benchmarking occurs.

**Boundary notes**
- A dataset can be Benchmark without Dataset if only its evaluative-reference role is analyzed; co-code Dataset only for independent dataset-level analysis.

**Positive examples**
- Schematic: a review compares benchmark evaluation roles, task coverage, design limits and usage patterns across included papers, rather than simply collating model scores.

**Negative examples**
- Included papers report scores on named datasets, and the survey repeats those scores without analyzing the benchmarks.

### `revmeta:hasAnalyticalObjectType.Framework` — Framework

**Depth:** `CORE_FACET`  
**Definition:** A conceptual, methodological, evaluative, or organizational framework from the reviewed domain that is itself materially compared, classified, mapped, or appraised as an organizing structure.

**CODE WHEN**
- Gate 1 — reviewed-literature origin: The frameworks are evidenced in the reviewed literature/domain or analyzed corpus, **rather than being only a newly produced artifact of OWN_REVIEW**. Review-created plots, aggregations or conceptual syntheses may nonetheless substantiate analysis of the underlying source-domain objects; do not misclassify those review outputs as pre-existing input objects.
- Gate 2 — object-level treatment: OBJECT_LEVEL: the structures, components, relations, or rules of conceptual, methodological, evaluative, or organizational frameworks are compared, classified, mapped, or appraised.
- Gate 3 — substantive cross-corpus treatment: The object category is materially compared, classified, aggregated, appraised, mapped, interpreted or synthesized **across the reviewed corpus**, drawing on relevant evidence from more than one included source. This may be demonstrated by a sustained comparative argument, narrative synthesis, table, figure, or analytical classification **without requiring any particular document format or paragraph count**. Mere extraction/listing of routine attributes, background citation, evaluation context or a named-instance mention is insufficient.

**DO NOT CODE WHEN**
- Do not code executable software merely called a framework; evaluate SoftwareTool.
- Do not code a framework produced only by the current review; use producesOutputArtifact unless prior frameworks are also analyzed.

**Boundary notes**
- Framework denotes organizing structure; SoftwareTool denotes executable/operational software. Co-code only for distinct material roles.

**Positive examples**
- A section compares five published evaluation frameworks component by component.

**Negative examples**
- A software library named 'X Framework' is compared with other tools; evaluate SoftwareTool.

### `revmeta:hasAnalyticalObjectType.SoftwareTool` — Software tool

**Depth:** `CORE_FACET`  
**Definition:** Executable software, toolkit, library, platform, package, application, or operational software framework that is itself materially compared, classified, evaluated, or synthesized.

**CODE WHEN**
- Gate 1 — reviewed-literature origin: The software tools are evidenced in the reviewed literature/domain or analyzed corpus, **rather than being only a newly produced artifact of OWN_REVIEW**. Review-created plots, aggregations or conceptual syntheses may nonetheless substantiate analysis of the underlying source-domain objects; do not misclassify those review outputs as pre-existing input objects.
- Gate 2 — object-level treatment: OBJECT_LEVEL: executable tools, toolkits, libraries, platforms, packages, or applications are review objects whose capabilities, availability, features, use, or performance are synthesized.
- Gate 3 — substantive cross-corpus treatment: The object category is materially compared, classified, aggregated, appraised, mapped, interpreted or synthesized **across the reviewed corpus**, drawing on relevant evidence from more than one included source. This may be demonstrated by a sustained comparative argument, narrative synthesis, table, figure, or analytical classification **without requiring any particular document format or paragraph count**. Mere extraction/listing of routine attributes, background citation, evaluation context or a named-instance mention is insufficient.

**DO NOT CODE WHEN**
- Do not code software mentioned only in background or used administratively by included studies.
- Do not code a conceptual/evaluative framework merely because it is called a framework.

**Boundary notes**
- Executable/operational implementation favors SoftwareTool; abstract organizing structure favors Framework.

**Positive examples**
- A feature matrix compares 12 open-source toolkits by supported functions and licence.

**Negative examples**
- Included studies used a statistics package for their analysis, which is noted in the extraction table.

### `revmeta:hasAnalyticalObjectType.ResearchTradition` — Research tradition

**Depth:** `CORE_FACET`  
**Definition:** A distinct research tradition, paradigm, school, or lineage that is itself compared or synthesized.

**CODE WHEN**
- Gate 1 — reviewed-literature origin: The research traditions are evidenced in the reviewed literature/domain or analyzed corpus, **rather than being only a newly produced artifact of OWN_REVIEW**. Review-created plots, aggregations or conceptual syntheses may nonetheless substantiate analysis of the underlying source-domain objects; do not misclassify those review outputs as pre-existing input objects.
- Gate 2 — object-level treatment: OBJECT_LEVEL: research traditions, paradigms, schools, or lineages are explicit units of analysis that are compared or synthesized.
- Gate 3 — substantive cross-corpus treatment: The object category is materially compared, classified, aggregated, appraised, mapped, interpreted or synthesized **across the reviewed corpus**, drawing on relevant evidence from more than one included source. This may be demonstrated by a sustained comparative argument, narrative synthesis, table, figure, or analytical classification **without requiring any particular document format or paragraph count**. Mere extraction/listing of routine attributes, background citation, evaluation context or a named-instance mention is insufficient.

**DO NOT CODE WHEN**
- Do not infer merely because included studies come from multiple disciplines.

**Boundary notes**
- A discipline label alone is insufficient; the tradition/paradigm must itself be compared or synthesized.
- Particularly relevant to meta-narrative work but not implied by that label alone.

**Positive examples**
- Results are organized by tradition (behavioural, cognitive, sociotechnical) and compare how each frames the problem.

**Negative examples**
- The corpus spans computer science and medicine, and the review reports counts per discipline.

### `revmeta:hasAnalyticalObjectType.BibliographicMetadata` — Bibliographic metadata

**Depth:** `CORE_FACET`  
**Definition:** Publication-level metadata (for example year, venue, authorship, citation, keyword, affiliation, or publication counts) that are materially aggregated, modeled, compared, or interpreted across the corpus.

**CODE WHEN**
- Gate 1 — reviewed-literature origin: The publication-level metadata are evidenced in the reviewed literature/domain or analyzed corpus, **rather than being only a newly produced artifact of OWN_REVIEW**. Review-created plots, aggregations or conceptual syntheses may nonetheless substantiate analysis of the underlying source-domain objects; do not misclassify those review outputs as pre-existing input objects.
- Gate 2 — object-level treatment: OBJECT_LEVEL: metadata such as year, venue, authorship, citations, keywords, affiliations, or publication counts are aggregated, modeled, compared, or interpreted for trends, distributions, or networks.
- Gate 3 — substantive cross-corpus treatment: The object category is materially compared, classified, aggregated, appraised, mapped, interpreted or synthesized **across the reviewed corpus**, drawing on relevant evidence from more than one included source. This may be demonstrated by a sustained comparative argument, narrative synthesis, table, figure, or analytical classification **without requiring any particular document format or paragraph count**. Mere extraction/listing of routine attributes, background citation, evaluation context or a named-instance mention is insufficient.

**DO NOT CODE WHEN**
- Routine extraction of author/year/venue alone is insufficient.

**Boundary notes**
- Routine extraction of year/author/venue is insufficient.
- Simple descriptive counts may support this object type without necessarily supporting BibliometricNetworkSynthesis as a method.

**Positive examples**
- Schematic: OWN_REVIEW derives a publication-year trend and co-authorship network **from metadata of the included sources**, interprets growth/clustering and treats metadata (not the newly generated network as a prior source) as the analytical object.

**Negative examples**
- The included-studies table lists author, year, and venue for identification only.

### `revmeta:hasAnalyticalObjectType.Concept` — Concept

**Depth:** `CORE_FACET`  
**Definition:** A concept, construct, term, or definition that is itself compared, synthesized, clarified, or organized.

**CODE WHEN**
- Gate 1 — reviewed-literature origin: The concepts, constructs, or definitions are evidenced in the reviewed literature/domain or analyzed corpus, **rather than being only a newly produced artifact of OWN_REVIEW**. Review-created plots, aggregations or conceptual syntheses may nonetheless substantiate analysis of the underlying source-domain objects; do not misclassify those review outputs as pre-existing input objects.
- Gate 2 — object-level treatment: OBJECT_LEVEL: concepts, constructs, terms, or definitions are direct targets of comparison, clarification, organization, or synthesis.
- Gate 3 — substantive cross-corpus treatment: The object category is materially compared, classified, aggregated, appraised, mapped, interpreted or synthesized **across the reviewed corpus**, drawing on relevant evidence from more than one included source. This may be demonstrated by a sustained comparative argument, narrative synthesis, table, figure, or analytical classification **without requiring any particular document format or paragraph count**. Mere extraction/listing of routine attributes, background citation, evaluation context or a named-instance mention is insufficient.

**DO NOT CODE WHEN**
- Do not code every topic word or construct merely mentioned.

**Boundary notes**
- Distinguish concept/construct/definition from Theory (explanatory system) and Framework (organizing structure).

**Positive examples**
- A section collects 15 definitions of 'explainability' from the literature and compares their components.

**Negative examples**
- The introduction defines key terms to set the scope of the review.

### `revmeta:hasAnalyticalObjectType.Theory` — Theory

**Depth:** `CORE_FACET`  
**Definition:** A theory or theoretical model that is itself compared, evaluated, synthesized, or mapped.

**CODE WHEN**
- Gate 1 — reviewed-literature origin: The theories are evidenced in the reviewed literature/domain or analyzed corpus, **rather than being only a newly produced artifact of OWN_REVIEW**. Review-created plots, aggregations or conceptual syntheses may nonetheless substantiate analysis of the underlying source-domain objects; do not misclassify those review outputs as pre-existing input objects.
- Gate 2 — object-level treatment: OBJECT_LEVEL: theories or theoretical models are direct analytical targets that are compared, evaluated, synthesized, or mapped.
- Gate 3 — substantive cross-corpus treatment: The object category is materially compared, classified, aggregated, appraised, mapped, interpreted or synthesized **across the reviewed corpus**, drawing on relevant evidence from more than one included source. This may be demonstrated by a sustained comparative argument, narrative synthesis, table, figure, or analytical classification **without requiring any particular document format or paragraph count**. Mere extraction/listing of routine attributes, background citation, evaluation context or a named-instance mention is insufficient.

**DO NOT CODE WHEN**
- Do not code when theory is only a study characteristic or background reference.

**Boundary notes**
- A theory cited as a study characteristic is insufficient; theories must themselves be compared/evaluated/synthesized.

**Positive examples**
- Schematic: a review compares the explanatory claims and assumptions of behaviour-change theories found across included studies, not merely the presence/absence of a theoretical label.

**Negative examples**
- The extraction table notes 'theory used: yes/no' per study without analyzing the theories.

### `revmeta:hasAnalyticalObjectType.Finding` — Finding

**Depth:** `CORE_FACET`  
**Definition:** A propositional result, conclusion, qualitative theme, interpretation, or source-level finding that is itself compared/integrated across sources as finding content.

**CODE WHEN**
- Gate 1 — reviewed-literature origin: The source-level findings are evidenced in the reviewed literature/domain or analyzed corpus, **rather than being only a newly produced artifact of OWN_REVIEW**. Review-created plots, aggregations or conceptual syntheses may nonetheless substantiate analysis of the underlying source-domain objects; do not misclassify those review outputs as pre-existing input objects.
- Gate 2 — object-level treatment: OBJECT_LEVEL: findings, conclusions, qualitative themes, or interpretations reported by sources are compared or integrated across sources as finding content.
- Gate 3 — substantive cross-corpus treatment: The object category is materially compared, classified, aggregated, appraised, mapped, interpreted or synthesized **across the reviewed corpus**, drawing on relevant evidence from more than one included source. This may be demonstrated by a sustained comparative argument, narrative synthesis, table, figure, or analytical classification **without requiring any particular document format or paragraph count**. Mere extraction/listing of routine attributes, background citation, evaluation context or a named-instance mention is insufficient.

**DO NOT CODE WHEN**
- Do not code routine extraction of study results without finding-level synthesis.
- Do not automatically co-code Finding when the specific analytical object is an EffectEstimate.
- Do not treat the current review’s own conclusion as an included-source Finding.

**Boundary notes**
- Finding is content-level synthesis; EffectEstimate is a specific quantitative result object. Co-code only when both forms are independently synthesized.

**Positive examples**
- Themes reported by 22 qualitative studies are compared and integrated into higher-order findings.

**Negative examples**
- Each included study's result is summarized in one row of a table, with no integration across rows.

### `revmeta:hasAnalyticalObjectType.InterventionOrProgramme` — Intervention or programme

**Depth:** `CORE_FACET`  
**Definition:** An intervention, service, programme, policy implementation, or organized practice intervention that is itself compared, characterized, evaluated, or synthesized.

**CODE WHEN**
- Gate 1 — reviewed-literature origin: The interventions or programmes are evidenced in the reviewed literature/domain or analyzed corpus, **rather than being only a newly produced artifact of OWN_REVIEW**. Review-created plots, aggregations or conceptual syntheses may nonetheless substantiate analysis of the underlying source-domain objects; do not misclassify those review outputs as pre-existing input objects.
- Gate 2 — object-level treatment: OBJECT_LEVEL: interventions, services, programmes, or policy implementations are compared, characterized, evaluated, or synthesized as objects.
- Gate 3 — substantive cross-corpus treatment: The object category is materially compared, classified, aggregated, appraised, mapped, interpreted or synthesized **across the reviewed corpus**, drawing on relevant evidence from more than one included source. This may be demonstrated by a sustained comparative argument, narrative synthesis, table, figure, or analytical classification **without requiring any particular document format or paragraph count**. Mere extraction/listing of routine attributes, background citation, evaluation context or a named-instance mention is insufficient.

**DO NOT CODE WHEN**
- Do not code when intervention is only a study-level eligibility attribute without material synthesis.

**Boundary notes**
- Prefer InterventionOrProgramme when the analyzed object is a deliberately delivered/implemented intervention, programme, service or exposure configuration with components/timing. Do not additionally code Practice unless professional/operational practice itself is independently synthesized.

**Positive examples**
- The review classifies the included interventions by component and delivery mode and compares their effectiveness.

**Negative examples**
- Eligibility required studies of any exercise intervention, but the synthesis addresses only the measurement properties of an outcome scale.

### `revmeta:hasAnalyticalObjectType.Mechanism` — Mechanism

**Depth:** `CORE_FACET`  
**Definition:** A causal, explanatory, behavioral, organizational, or realist mechanism that is itself analyzed or synthesized.

**CODE WHEN**
- Gate 1 — reviewed-literature origin: The mechanisms are evidenced in the reviewed literature/domain or analyzed corpus, **rather than being only a newly produced artifact of OWN_REVIEW**. Review-created plots, aggregations or conceptual syntheses may nonetheless substantiate analysis of the underlying source-domain objects; do not misclassify those review outputs as pre-existing input objects.
- Gate 2 — object-level treatment: OBJECT_LEVEL: causal, explanatory, behavioural, organizational, or realist mechanisms are explicitly compared, inferred, or synthesized as explanatory objects.
- Gate 3 — substantive cross-corpus treatment: The object category is materially compared, classified, aggregated, appraised, mapped, interpreted or synthesized **across the reviewed corpus**, drawing on relevant evidence from more than one included source. This may be demonstrated by a sustained comparative argument, narrative synthesis, table, figure, or analytical classification **without requiring any particular document format or paragraph count**. Mere extraction/listing of routine attributes, background citation, evaluation context or a named-instance mention is insufficient.

**DO NOT CODE WHEN**
- Do not code ordinary causal language without mechanisms as analytical targets.

**Boundary notes**
- Require mechanisms themselves to be analyzed/synthesized, not merely mentioned as causal language.

**Positive examples**
- The synthesis identifies and compares four mechanisms through which the programme produces outcomes.

**Negative examples**
- The discussion says in one sentence that the intervention 'may work by improving motivation'.

### `revmeta:hasAnalyticalObjectType.Repository` — Repository

**Depth:** `CORE_FACET`  
**Definition:** A repository, archive, registry, or comparable collection service that is itself compared, characterized, or evaluated.

**CODE WHEN**
- Gate 1 — reviewed-literature origin: The repositories, archives, or registries are evidenced in the reviewed literature/domain or analyzed corpus, **rather than being only a newly produced artifact of OWN_REVIEW**. Review-created plots, aggregations or conceptual syntheses may nonetheless substantiate analysis of the underlying source-domain objects; do not misclassify those review outputs as pre-existing input objects.
- Gate 2 — object-level treatment: OBJECT_LEVEL: repositories, archives, registries, or comparable collection services are compared, characterized, or evaluated.
- Gate 3 — substantive cross-corpus treatment: The object category is materially compared, classified, aggregated, appraised, mapped, interpreted or synthesized **across the reviewed corpus**, drawing on relevant evidence from more than one included source. This may be demonstrated by a sustained comparative argument, narrative synthesis, table, figure, or analytical classification **without requiring any particular document format or paragraph count**. Mere extraction/listing of routine attributes, background citation, evaluation context or a named-instance mention is insufficient.

**DO NOT CODE WHEN**
- Do not code a repository merely because it hosts supplementary material.

**Boundary notes**
- Distinguish repository/archive/registry service from Dataset (content) and ResearchResource produced by the current review.

**Positive examples**
- A table compares eight data repositories by scope, access policy, and metadata standard.

**Negative examples**
- The review deposits its extraction sheet in a public repository.

### `revmeta:hasAnalyticalObjectType.Taxonomy` — Taxonomy

**Depth:** `CORE_FACET`  
**Definition:** A taxonomy or classification scheme from the reviewed literature that is itself compared, evaluated, mapped, or synthesized.

**CODE WHEN**
- Gate 1 — reviewed-literature origin: The taxonomies or classification schemes are evidenced in the reviewed literature/domain or analyzed corpus, **rather than being only a newly produced artifact of OWN_REVIEW**. Review-created plots, aggregations or conceptual syntheses may nonetheless substantiate analysis of the underlying source-domain objects; do not misclassify those review outputs as pre-existing input objects.
- Gate 2 — object-level treatment: OBJECT_LEVEL: existing taxonomies or classification schemes are compared, evaluated, mapped, or synthesized.
- Gate 3 — substantive cross-corpus treatment: The object category is materially compared, classified, aggregated, appraised, mapped, interpreted or synthesized **across the reviewed corpus**, drawing on relevant evidence from more than one included source. This may be demonstrated by a sustained comparative argument, narrative synthesis, table, figure, or analytical classification **without requiring any particular document format or paragraph count**. Mere extraction/listing of routine attributes, background citation, evaluation context or a named-instance mention is insufficient.

**DO NOT CODE WHEN**
- Do not code a taxonomy produced by the current review as an AnalyticalObject unless prior taxonomies are also being analyzed; use TaxonomyArtifact for the produced output.

**Boundary notes**
- Distinguish taxonomies found in prior literature from TaxonomyArtifact produced by the current review.
- Taxonomy primarily classifies; Framework generally organizes relationships/processes beyond classification.

**Positive examples**
- A section compares six previously published taxonomies of X and maps their categories onto each other.

**Negative examples**
- The review proposes its own taxonomy and analyzes no earlier ones; evaluate TaxonomyArtifact.

### `revmeta:hasAnalyticalObjectType.Practice` — Practice

**Depth:** `CORE_FACET`  
**Definition:** A professional, organizational, engineering, clinical, or operational practice that is itself compared, classified, or synthesized.

**CODE WHEN**
- Gate 1 — reviewed-literature origin: The practices are evidenced in the reviewed literature/domain or analyzed corpus, **rather than being only a newly produced artifact of OWN_REVIEW**. Review-created plots, aggregations or conceptual syntheses may nonetheless substantiate analysis of the underlying source-domain objects; do not misclassify those review outputs as pre-existing input objects.
- Gate 2 — object-level treatment: OBJECT_LEVEL: professional, organizational, engineering, clinical, or operational practices are compared, classified, or synthesized.
- Gate 3 — substantive cross-corpus treatment: The object category is materially compared, classified, aggregated, appraised, mapped, interpreted or synthesized **across the reviewed corpus**, drawing on relevant evidence from more than one included source. This may be demonstrated by a sustained comparative argument, narrative synthesis, table, figure, or analytical classification **without requiring any particular document format or paragraph count**. Mere extraction/listing of routine attributes, background citation, evaluation context or a named-instance mention is insufficient.

**DO NOT CODE WHEN**
- Do not code merely because practitioners are study participants.

**Boundary notes**
- Practice is a recurring professional/organizational/clinical/engineering way of working. If the object is a deliberately delivered intervention/programme with defined components/timing, prefer InterventionOrProgramme unless practice itself is independently analyzed.

**Positive examples**
- The review classifies code-review practices reported across organizations and compares their adoption.

**Negative examples**
- Practitioners are the participants of the included interview studies, but practices are not analyzed.

### `revmeta:hasAnalyticalObjectType.Indicator` — Indicator

**Depth:** `CORE_FACET`  
**Definition:** A metric, indicator, criterion, index, score, or other operational quantity/dimension that is itself materially compared, categorized, evaluated, or synthesized across the reviewed corpus.

**CODE WHEN**
- Gate 1 — reviewed-literature origin: The metrics or indicators are evidenced in the reviewed literature/domain or analyzed corpus, **rather than being only a newly produced artifact of OWN_REVIEW**. Review-created plots, aggregations or conceptual syntheses may nonetheless substantiate analysis of the underlying source-domain objects; do not misclassify those review outputs as pre-existing input objects.
- Gate 2 — object-level treatment: OBJECT_LEVEL: metrics, indicators, criteria, indices, or scores are compared, categorized, evaluated, or synthesized.
- Gate 3 — substantive cross-corpus treatment: The object category is materially compared, classified, aggregated, appraised, mapped, interpreted or synthesized **across the reviewed corpus**, drawing on relevant evidence from more than one included source. This may be demonstrated by a sustained comparative argument, narrative synthesis, table, figure, or analytical classification **without requiring any particular document format or paragraph count**. Mere extraction/listing of routine attributes, background citation, evaluation context or a named-instance mention is insufficient.

**DO NOT CODE WHEN**
- Do not code every numeric variable extracted from a study.

**Boundary notes**
- An indicator/metric/criterion is a measured quantity or evaluative dimension; MeasurementInstrument is the tool/procedure used to obtain measurements.

**Positive examples**
- A section catalogues the evaluation metrics used across studies, groups them by what they measure, and discusses their validity.

**Negative examples**
- Outcome values are extracted for each study, without analysis of the metrics as such.

### `revmeta:hasAnalyticalObjectType.MeasurementInstrument` — Measurement instrument

**Depth:** `CORE_FACET`  
**Definition:** A scale, questionnaire, rubric, rating system, assessment instrument, or other structured instrument used to generate measurements and itself materially compared, appraised, or synthesized.

**CODE WHEN**
- Gate 1 — reviewed-literature origin: The measurement instruments are evidenced in the reviewed literature/domain or analyzed corpus, **rather than being only a newly produced artifact of OWN_REVIEW**. Review-created plots, aggregations or conceptual syntheses may nonetheless substantiate analysis of the underlying source-domain objects; do not misclassify those review outputs as pre-existing input objects.
- Gate 2 — object-level treatment: OBJECT_LEVEL: scales, questionnaires, rubrics, rating systems, or assessment instruments are appraised or compared.
- Gate 3 — substantive cross-corpus treatment: The object category is materially compared, classified, aggregated, appraised, mapped, interpreted or synthesized **across the reviewed corpus**, drawing on relevant evidence from more than one included source. This may be demonstrated by a sustained comparative argument, narrative synthesis, table, figure, or analytical classification **without requiring any particular document format or paragraph count**. Mere extraction/listing of routine attributes, background citation, evaluation context or a named-instance mention is insufficient.

**DO NOT CODE WHEN**
- Do not code an instrument merely because a study used it.

**Boundary notes**
- Distinguish scales/questionnaires/instruments from the indicators/metrics they operationalize.

**Positive examples**
- Schematic: a review substantively evaluates validity, reliability or responsiveness **of several instruments** and compares their measurement properties. COSMIN may inform the approach but is not an automatic gate.

**Negative examples**
- Included trials measured anxiety with a named scale, which is recorded as a study characteristic.

### `revmeta:hasAnalyticalObjectType.Standard` — Standard

**Depth:** `CORE_FACET`  
**Definition:** A technical, methodological, professional, reporting, or regulatory standard whose requirements/content/structure are themselves materially compared, mapped, appraised, or synthesized.

**CODE WHEN**
- Gate 1 — reviewed-literature origin: The standards are evidenced in the reviewed literature/domain or analyzed corpus, **rather than being only a newly produced artifact of OWN_REVIEW**. Review-created plots, aggregations or conceptual syntheses may nonetheless substantiate analysis of the underlying source-domain objects; do not misclassify those review outputs as pre-existing input objects.
- Gate 2 — object-level treatment: OBJECT_LEVEL: the **requirements, content, normative provisions or structure of standards themselves** are substantively compared, mapped, appraised or synthesized as analytical targets. Merely grouping other findings against the unchanged provisions of a standard **as an organizing lens** is not, without analysis of those provisions, sufficient to establish Standard as the analytical object.
- Gate 3 — substantive cross-corpus treatment: The object category is materially compared, classified, aggregated, appraised, mapped, interpreted or synthesized **across the reviewed corpus**, drawing on relevant evidence from more than one included source. This may be demonstrated by a sustained comparative argument, narrative synthesis, table, figure, or analytical classification **without requiring any particular document format or paragraph count**. Mere extraction/listing of routine attributes, background citation, evaluation context or a named-instance mention is insufficient.

**DO NOT CODE WHEN**
- Do not code a standard merely because the current review follows, cites, or reports compliance with it.

**Boundary notes**
- Standard-as-methodological-guidance **followed** by OWN_REVIEW is not Standard-as-analytical-object; nor is merely applying a standard as an organizing lens. Independently analyze its substantive requirements/provisions to support Standard.

**Positive examples**
- Schematic: the review compares the scope and specific requirements of two regulatory standards, appraises where their provisions converge or differ and interprets implications across multiple analyzed source reports.

**Negative examples**
- The review states that it follows a reporting standard and attaches the completed checklist.

---

## revmeta:hasCorpusComposition — corpus composition

**Tier:** `CORE_FACET`  
**Definition:** Classifies the included analyzable evidence corpus by whether it consists of scholarly/academic literature, grey/practice literature, or a substantive combination of both.

**Boundary:** AcademicLiteratureCorpus, GreyLiteratureCorpus, and AcademicAndGreyLiteratureCorpus are **mutually exclusive** values about the **actual analyzed INCLUDED_CORPUS**. To assert an **exclusive** academic-only or grey-only composition, evidence must sufficiently bound the corpus to support absence of the other substantive category. To assert **mixed** composition, independently positive evidence that both academic and grey/practice sources materially enter the included analysis can suffice without a complete final enumeration. This evidence distinction does **not** adopt the separately proposed global BOUNDED_CORPUS/CLOSED_CORPUS status algorithms.

### `revmeta:hasCorpusComposition.AcademicLiteratureCorpus` — Academic literature corpus

**Depth:** `CORE_FACET`  
**Definition:** An evidence corpus composed of academic/scholarly literature under the review's inclusion and analysis rules.

**CODE WHEN**
- Gate 1 — sufficiently delimited realized corpus: The OWN_REVIEW reports an **actual nonempty analyzed INCLUDED_CORPUS** with evidence sufficient to assess its overall composition and absence of a substantively included grey/practice component. This may be a complete included-source list/flow and classification, or a mandatory academic-source restriction shown to have been applied without exceptions. A search-results total, reference list, merely eligible category or proposed protocol does not establish this.
- Gate 2 — academic-only composition: The **actual analyzed corpus** is scholarly/academic literature (scholarly preprints count as academic by existing RevMeta convention), with **no substantively included grey/practice evidence source**. Absence must be supported by the Gate 1 corpus boundary, not inferred from missing mention in narrative text. A source's academic/grey status cannot be read from its URL, database or document type alone.

**DO NOT CODE WHEN**
- Do not infer academic-only composition from scholarly tone, academic citations, database use, or lack of explicit grey-literature mention in an unbounded narrative survey.

**Boundary notes**
- Operationally includes scholarly preprints for RevMeta consistency.
- Do not infer academic-only composition if practice/grey sources materially enter analysis.

**Positive examples**
- All analyzable included sources are scholarly research publications/preprints and no substantive grey/practice sources enter the synthesis.

**Negative examples**
- The search included reports and practitioner material, and some of those sources enter the analysis; the corpus is not academic-only.
- Schematic: a narrative survey cites many scholarly papers, but never supplies a sufficiently delimited **realized** analyzed evidence corpus to rule out other sources; academic-only composition cannot be affirmed.

### `revmeta:hasCorpusComposition.GreyLiteratureCorpus` — Grey literature corpus

**Depth:** `CORE_FACET`  
**Definition:** An evidence corpus composed of grey/practice/non-formally-published literature under the review's inclusion and analysis rules.

**CODE WHEN**
- Gate 1 — sufficiently delimited realized corpus: The OWN_REVIEW reports an **actual nonempty analyzed INCLUDED_CORPUS** with evidence sufficient to assess its overall composition and absence of an academic-literature component. This may be a complete included-source list/flow and classification, or a mandatory grey/practice-only restriction shown to have been applied without exceptions. A search-results total, reference list, merely eligible category or proposed protocol does not establish this.
- Gate 2 — grey-only composition: The **actual analyzed corpus** is grey/practice/non-conventionally-published literature with **no substantively included scholarly/academic evidence source**. Absence must be supported by the Gate 1 boundary, not by title or searching predominantly grey literature. A thesis or conference proceeding is not automatically classified solely from its general document-type label.

**DO NOT CODE WHEN**
- Do not infer merely because grey-literature sources were searched but none were included.

**Boundary notes**
- Use only when the analyzable corpus is composed of grey/practice/non-conventional scholarly-publication sources.
- Searches of grey literature without included grey sources are insufficient.

**Positive examples**
- The analyzable corpus consists of practice/technical/policy or other grey sources rather than scholarly research literature.

**Negative examples**
- Grey-literature websites were searched, but the included analyzable corpus contains only scholarly papers.
- Schematic: a review of organizational reports and practitioner blogs materially synthesizes peer-reviewed research papers as well; evaluate AcademicAndGreyLiteratureCorpus rather than assuming grey-only from the review's title.

### `revmeta:hasCorpusComposition.AcademicAndGreyLiteratureCorpus` — Academic and grey literature corpus

**Depth:** `CORE_FACET`  
**Definition:** An evidence corpus containing both academic literature and substantively included grey/practice literature.

**CODE WHEN**
- Gate 1 — realized inclusion of both categories: The OWN_REVIEW provides **positive, source-specific or unequivocal source-group evidence** that at least one scholarly/academic source **and** at least one grey/practice source belong to its actual analyzed INCLUDED_CORPUS. For this positively mixed class, a final number/exhaustive list of every analyzed source is **not mandatory**, provided both categories' real inclusion and use are demonstrable.
- Gate 2 — mixed substantive composition: The scholarly/academic source(s) **and** grey/practice source(s) each **substantively contribute evidence** to OWN_REVIEW's synthesis/analysis. Grey/practice citations in Background, website search results, screening lists and non-analyzed illustrative references do not satisfy this gate. No universal minimum number or percentage is required for either group; each must materially participate.

**DO NOT CODE WHEN**
- Searching grey literature without including it is insufficient.

**Boundary notes**
- Requires substantive analyzed sources from **both** academic and grey/practice categories, independently shown to belong to OWN_REVIEW's actual evidence corpus.
- A complete final corpus count/list is helpful but is **not required** for positive proof that both categories actually participate. This is distinct from asserting **absence** of a category for academic-only or grey-only.
- It is not triggered merely by broad eligibility, search scope, a background reference, or use of a grey source that never contributes analyzable evidence.
- A scholarly preprint is academic under the frozen RevMeta convention. Theses and conference proceedings can be classified differently by external grey-literature authorities; use evidenced source role and the current RevMeta policy rather than treating the word 'grey' as automatic.

**Positive examples**
- The final analyzable corpus contains both scholarly research publications and substantively included grey/practice sources.

**Negative examples**
- Both academic and grey sources were eligible, but only academic sources appear in the final analyzed corpus.
- Schematic: grey sources were screened and a policy document is mentioned in Discussion solely for context, but both the analyzed inclusion table and synthesis contain only academic evidence; the grey mention does not establish mixed composition.

---

## revmeta:usesSynthesisMethod — synthesis method

**Tier:** `CORE_FACET`  
**Definition:** Relates the review to substantive methods used to integrate, aggregate, code, map, interpret, or otherwise synthesize evidence across included sources.

**Boundary:** Explicit label plus substantive realization is sufficient; label alone is not. Nested synthesis methods may coexist. Local framework use, presentation style, and extraction are not independent synthesis methods. Unit of analysis: the synthesis performed by the OWN_REVIEW.

### `revmeta:usesSynthesisMethod.NarrativeSynthesis` — Narrative synthesis

**Depth:** `CORE_FACET`  
**Definition:** A substantive synthesis method that integrates evidence across sources through a deliberate narrative procedure. An explicit narrative-synthesis statement plus a described cross-source organization/integration step is sufficient; narrative prose alone is not.

**CODE WHEN**
- Gate 1 — positive narrative procedure: METHODS_TEXT or analysis context explicitly describes `narrative synthesis` as the OWN_REVIEW's integration method **OR** unambiguously describes a deliberately designed narrative synthesis process (e.g. grouping evidence to develop and explain cross-study relationships) without that exact label. Ordinary prose or a claim to 'narratively discuss' findings is not a substitute.
- Gate 2 — substantive integration: The review **actually** organizes and interprets evidence **across included sources**, with identifiable cross-source groupings, comparative patterns or explanatory links. Source-by-source descriptions in paragraph form are insufficient. Narrative synthesis may coexist with independent nested thematic/framework stages.

**DO NOT CODE WHEN**
- Do not code ordinary narrative reporting or discussion prose without cross-source integration.
- Do not reject a substantive narrative-synthesis stage merely because it is nested within thematic/framework/meta-synthesis.

**Boundary notes**
- Nested coexistence is allowed. The minimum positive evidence is explicit method cue + substantive cross-source realization, not a full textbook protocol.

**Positive examples**
- The methods state 'a narrative synthesis was conducted, grouping studies by outcome', and the results integrate findings across studies within each group.

**Negative examples**
- The results describe each included study in turn in prose, with no stated synthesis procedure and no cross-study integration.

### `revmeta:usesSynthesisMethod.DescriptiveMappingSynthesis` — Descriptive mapping synthesis

**Depth:** `CORE_FACET`  
**Definition:** A substantive synthesis method that systematically maps the included evidence across explicit categories, dimensions, or cells and interprets corpus-level distributions, patterns, concentrations, or gaps produced by that mapping.

**CODE WHEN**
- Gate 1 — mapping structure: The review defines or derives explicit categories, dimensions, cells, or comparable variables for mapping the evidence.
- Gate 2 — corpus application: Evidence from the **relevant included corpus or an explicitly defined analyzed subcorpus** is systematically assigned/aggregated across the mapping structure, rather than using selected isolated examples. A named subcorpus must genuinely be analyzed and its scope identifiable; a few illustrative rows do not qualify.
- Gate 3 — synthesis use: The mapped distributions, concentrations, gaps, patterns, or cross-category relations are interpreted as substantive synthesis results.

**DO NOT CODE WHEN**
- Do not code a taxonomy, table, matrix, or evidence-map display that merely organizes/presents extracted information without a substantive corpus-level mapping synthesis.
- Do not infer from the publication calling itself a survey/mapping paper unless the three mapping-synthesis gates are met.
- If structured organization exists but it is unclear whether the mapping operation itself constitutes synthesis, record AMBIGUOUS rather than forcing a positive value.

**Boundary notes**
- A produced EvidenceMap artifact and DescriptiveMappingSynthesis are independent decisions; either can occur without the other.

**Positive examples**
- A review assigns all included sources to defined categories, reports category frequencies/distributions, and interprets concentrations/gaps.
- Schematic: a review maps its clearly defined included subcorpus of methodological guidance documents across process stages and interprets corpus-level coverage and gaps.

**Negative examples**
- A taxonomy or table displays extracted categories but no corpus-wide assignment/distribution is synthesized.
- A few publication-year counts are shown without systematic mapping and interpretive use.

### `revmeta:usesSynthesisMethod.ThematicSynthesis` — Thematic synthesis

**Depth:** `CORE_FACET`  
**Definition:** A synthesis method that develops or synthesizes themes across qualitative or textual evidence.

**CODE WHEN**
- Gate 1 — identifiable own-review thematic procedure: METHODS_TEXT or results analysis explicitly reports `thematic synthesis` or `thematic analysis` **as the OWN_REVIEW's synthesis procedure**, OR gives a comparably specific positive account of coding and theme development across source findings. This does not follow from included primary studies using thematic analysis.
- Gate 2 — realized theme synthesis: Themes are demonstrably developed, compared, consolidated or interpreted **across textual/qualitative evidence from multiple included sources**, rather than being predefined section headings or themes copied unchanged from isolated studies.

**DO NOT CODE WHEN**
- Open/axial/grounded coding is not automatically ThematicSynthesis.
- Do not infer from results being organized under headings/themes without a thematic method.

**Boundary notes**
- Require theme development/synthesis across textual evidence.
- Do not silently normalize generic content analysis or open/axial coding into thematic synthesis.

**Positive examples**
- The methods describe line-by-line coding, development of descriptive themes, and analytical themes across 17 studies, and the results report those themes.

**Negative examples**
- The results are arranged under topical headings chosen by the authors, with no thematic method reported.
- The methods report open and axial coding only; do not normalize this to thematic synthesis.

### `revmeta:usesSynthesisMethod.FrameworkSynthesis` — Framework synthesis

**Depth:** `CORE_FACET`  
**Definition:** A synthesis method that systematically codes, organizes, maps, or interprets evidence across sources through an explicit analytical/a priori framework.

**CODE WHEN**
- Gate 1 — synthesis framework: METHODS_TEXT explicitly reports framework synthesis **OR** identifies a defined, pre-existing, adapted or otherwise explicitly established analytical framework to be used systematically for coding, organizing or interpreting included evidence. A named theoretical lens, compliance checklist or framework created only at the end of the review is insufficient.
- Gate 2 — realized cross-source use: The defined framework is applied systematically to included evidence across the analyzed corpus or an identified subcorpus, and the resulting framework-based categories/relations are substantively synthesized or interpreted. A one-off comparison of the final review conclusion to the framework is insufficient.

**DO NOT CODE WHEN**
- Do not infer from producing/displaying a framework.
- Do not code a one-off/local comparison of findings to a standard/framework when the main synthesis is another method and the framework is not a systematic synthesis structure.

**Boundary notes**
- A priori framework-based coding across evidence qualifies even when paired with thematic analysis; local framework reference does not.

**Positive examples**
- Findings from all included studies were coded against the domains of a pre-specified implementation framework and synthesized per domain.

**Negative examples**
- The discussion compares the review's conclusions with one published framework in a single paragraph.
- The review produces a new framework as an output but did not use a framework to code the evidence; evaluate FrameworkArtifact.

### `revmeta:usesSynthesisMethod.MetaAnalysis` — Meta-analysis

**Depth:** `CORE_FACET`  
**Definition:** A quantitative synthesis method that statistically combines effect estimates or comparable quantitative results across studies.

**CODE WHEN**
- Gate 1 — current-review statistical combination: METHODS_TEXT, a methodological supplement or results provide positive evidence of a statistical procedure **performed by OWN_REVIEW** that combines comparable effect estimates or quantitative results across studies (e.g. an identified estimator/model/effect measure, reproducible pooling description or clearly presented newly pooled results). A named model is corroborative evidence, not a separate necessary conceptual condition if actual pooling is demonstrable.
- Gate 2 — realized pooling: A newly computed summary estimate or other statistical combination across results from **multiple included studies** is reported as the OWN_REVIEW's output. Descriptive ranges/medians, study counts and previously published meta-analytic estimates quoted without recomputation do not satisfy this gate.

**DO NOT CODE WHEN**
- Do not code simple descriptive statistics or counts.

**Boundary notes**
- Statistical combination of comparable quantitative estimates is required; reporting pooled results from another review is insufficient.
- EffectEstimate object type is independently coded when estimates themselves are analytical objects.

**Positive examples**
- A random-effects model pooled risk ratios from 12 trials; forest plots and heterogeneity statistics are reported.

**Negative examples**
- The review reports the range and median of accuracies across studies.
- The review quotes a pooled estimate from a previously published meta-analysis.

### `revmeta:usesSynthesisMethod.QualitativeMetaSynthesis` — Qualitative meta-synthesis

**Depth:** `CORE_FACET`  
**Definition:** A qualitative synthesis method explicitly described as qualitative meta-synthesis or an equivalent meta-synthetic procedure.

**CODE WHEN**
- Gate 1 — identifiable qualitative meta-synthesis: METHODS_TEXT/analysis explicitly names `qualitative meta-synthesis` **OR** positively identifies a specific equivalent meta-synthetic procedure (e.g. meta-ethnography, reciprocal/refutational translation or line-of-argument synthesis), rather than merely labeling ordinary qualitative summary as synthesis.
- Gate 2 — realized interpretive integration: The claimed meta-synthetic procedure is materially performed **across qualitative findings/concepts from multiple included studies**, with an interpretive synthesis or higher-order conceptual account. A methodological label without execution or a generic list of study findings is insufficient.

**DO NOT CODE WHEN**
- Do not use as a generic label for any qualitative synthesis.

**Boundary notes**
- Require an explicit qualitative meta-synthesis or methodologically equivalent meta-synthetic procedure; generic qualitative summary is insufficient.

**Positive examples**
- The methods state 'a qualitative meta-synthesis was performed' and describe translating the findings of 14 qualitative studies into one interpretive account.

**Negative examples**
- A review summarizes qualitative studies descriptively and calls the result 'a qualitative summary'.

### `revmeta:usesSynthesisMethod.MixedMethodsSynthesis` — Mixed-methods synthesis

**Depth:** `CORE_FACET`  
**Definition:** A synthesis method that explicitly integrates quantitative and qualitative evidence or synthesis components within one mixed-methods synthesis.

**CODE WHEN**
- Gate 1 — explicit mixed evidence integration: METHODS_TEXT or the analysis account identifies a purposeful **integration of qualitative and quantitative findings or synthesis strands** by OWN_REVIEW, such as a `convergent integrated` or `convergent segregated` mixed-methods procedure, or describes a methodologically equivalent integration. A corpus containing both kinds of studies does not satisfy this gate.
- Gate 2 — integration realized: The review actually brings quantitative and qualitative evidence together into an interpretable cross-source result: **either** through transformation/translation into a common evidence form **before/within the combined synthesis** (`convergent integrated`), **or** through independent quantitative and qualitative syntheses **followed by** explicit integration/interpretation of the strands (`convergent segregated`). Both strands need not be separately synthesized **before** the combined analysis. Parallel summaries without integration do not satisfy this gate.

**DO NOT CODE WHEN**
- Do not code merely because the corpus contains quantitative and qualitative studies, or because separately reported results have no integrative interpretation. Do not require that each strand be separately synthesized before integration: an authentically convergent integrated synthesis can transform data before combining them.

**Boundary notes**
- Requires a genuine integration of quantitative and qualitative evidence, in either a convergent integrated or convergent segregated procedure, not only inclusion of diverse studies. `IntegrativeReviewDesign` is independent; cross-facet automatic implication is disallowed.
- Do not infer from an IntegrativeReviewDesign or a mixed corpus alone.

**Positive examples**
- Schematic (convergent segregated): quantitative estimates are statistically combined, qualitative findings are synthesized, then an explicit interpretive matrix integrates both strands.
- Schematic (convergent integrated): reviewers transform quantitative evidence to a compatible textual/evidential form (or vice versa), then jointly synthesize transformed quantitative and qualitative findings into one integrated account.

**Negative examples**
- The corpus contains trials and interview studies, each summarized in separate sections with no integration step.

### `revmeta:usesSynthesisMethod.RealistSynthesis` — Realist synthesis

**Depth:** `CORE_FACET`  
**Definition:** A synthesis method that explains how outcomes arise through mechanisms in contexts using realist synthesis logic.

**CODE WHEN**
- Gate 1 — realist explanatory method: OWN_REVIEW explicitly specifies a realist synthesis procedure based on context–mechanism–outcome configurations, programme theory or an equivalent realist explanatory logic, rather than generically listing contextual factors or mechanisms.
- Gate 2 — realist cross-source integration: Evidence from multiple included sources is interpreted to develop, compare, refine or test context–mechanism–outcome explanations or programme-theory relationships. Naming the `RealistReviewDesign` term alone, without such synthesis, is insufficient.

**DO NOT CODE WHEN**
- Do not infer from generic discussion of context and mechanisms.

**Boundary notes**
- Requires realist context-mechanism-outcome or equivalent explanatory integration.
- Can coexist with RealistReviewDesign but neither entails the other automatically.

**Positive examples**
- Evidence from 25 documents is configured into context-mechanism-outcome statements that refine an initial programme theory.

**Negative examples**
- The discussion remarks that effects 'depend on context' and names possible mechanisms.

### `revmeta:usesSynthesisMethod.BibliometricNetworkSynthesis` — Bibliometric/network synthesis

**Depth:** `CORE_FACET`  
**Definition:** A substantive bibliometric/scientometric or network synthesis that integrates publication/citation/co-authorship/co-word or related metadata to characterize corpus-level structure, relationships, or trends; routine publication counts alone are insufficient.

**CODE WHEN**
- Gate 1 — substantive bibliometric/scientometric or network method: OWN_REVIEW identifies a bibliometric, scientometric **or** network-analytic synthesis approach using publication/citation/coauthorship/co-word or related metadata, supported by a specified and applied analytical technique (e.g. citation-impact/performance analysis, bibliographic coupling, co-citation, collaboration or co-word mapping). A **network visualization is not required** where bibliometric synthesis is otherwise substantive.
- Gate 2 — substantive metadata synthesis: The review computes and interprets **corpus-level** publication/citation/relationship/trend structures beyond incidental descriptive counts. A performance-oriented bibliometric interpretation can qualify without network analysis, but merely plotting number of included papers per year, using bibliometric software or citing metrics does not.

**DO NOT CODE WHEN**
- Routine publication counts, year-frequency tables, coauthor names or software-generated diagrams without an explained substantive bibliometric/scientometric/network analysis do not establish the method.

**Boundary notes**
- Routine publication-year counts alone are insufficient.
- BibliographicMetadata analytical object may be positive even when the synthesis method is only descriptive mapping rather than bibliometric/network synthesis.

**Positive examples**
- Schematic (science mapping): co-citation and keyword co-occurrence networks are constructed from the included publication metadata, then their clusters and field structure are substantively interpreted.
- Schematic (non-network): source-level citation/publication performance metrics are systematically analyzed as a substantive bibliometric synthesis, and the field-level impact or development patterns are interpreted without a network.

**Negative examples**
- A bar chart shows the number of included papers per year.

### `revmeta:usesSynthesisMethod.MetaNarrativeSynthesis` — Meta-narrative synthesis

**Depth:** `CORE_FACET`  
**Definition:** A synthesis method that compares and integrates the narratives, paradigms, or trajectories of distinct research traditions.

**CODE WHEN**
- Gate 1 — identifiable meta-narrative procedure: METHODS_TEXT/analysis explicitly reports `meta-narrative synthesis`, **OR** unequivocally describes a methodological synthesis that reconstructs and compares the **distinct traditions'** theoretical assumptions, development trajectories and research storylines. Ordinary historical narrative or an interdisciplinary corpus is insufficient.
- Gate 2 — cross-tradition integration: OWN_REVIEW actually reconstructs and compares the narratives/paradigms/trajectories of **at least two distinguishable research traditions** and integrates their complementary or conflicting explanations. A self-labeled meta-narrative **design** without this synthesis, or a general narrative prose report, is insufficient.

**DO NOT CODE WHEN**
- Do not equate with generic narrative synthesis.

**Boundary notes**
- Requires synthesis across research traditions/narratives.
- Distinguish from MetaNarrativeReviewDesign.

**Positive examples**
- The synthesis traces the storyline of each of four research traditions and then compares and integrates them.

**Negative examples**
- 'Narrative synthesis' is reported in a review that does not distinguish research traditions; evaluate NarrativeSynthesis.

### `revmeta:usesSynthesisMethod.QualitativeContentAnalysis` — Qualitative content analysis

**Depth:** `CORE_FACET`  
**Definition:** A synthesis method using explicit qualitative content-analysis procedures to code and interpret textual material across the evidence corpus.

**CODE WHEN**
- Gate 1 — explicit content-analysis procedure: METHODS_TEXT or analysis identifies `qualitative content analysis`, or a clearly equivalent systematically specified **qualitative coding/category procedure**, as the OWN_REVIEW's cross-document synthesis/analysis, not merely the vague phrase `we analyzed the content`.
- Gate 2 — realized cross-source coding/interpretation: A systematic qualitative coding scheme, emergent categories or other identifiable content-analysis procedure is applied to textual material **across multiple included evidence sources** and the resulting categories/content are substantively interpreted. Generic counts, unstructured reading and source-specific thematic methods are not automatic substitutes.

**DO NOT CODE WHEN**
- Do not silently map content analysis to ThematicSynthesis.

**Boundary notes**
- Require explicit systematic content coding/analysis across sources.
- Do not automatically co-code ThematicSynthesis unless theme-generation criteria are independently met.

**Positive examples**
- The methods report qualitative content analysis with a coding frame applied to all 40 included documents, and category results are reported.

**Negative examples**
- The authors say they 'analysed the content' of the papers, with no stated content-analysis procedure.

---

## revmeta:hasExecutionMode — execution mode

**Tier:** `CORE_FACET`  
**Definition:** Relates the review investigation to an explicit accelerated execution mode intended to shorten the review process through a recognized rapid-review approach.

**Boundary:** Rapid execution can coexist with a separately coded review design. Unit of analysis: the OWN_REVIEW.

### `revmeta:hasExecutionMode.RapidExecutionMode` — Rapid execution mode

**Depth:** `CORE_FACET`  
**Definition:** A process modifier indicating that the review deliberately uses an accelerated or rapid review approach.

**CODE WHEN**
- Gate 1 — deliberate rapid-review framing: CENTRAL_TEXT or METHODS_TEXT EXPLICITLY identifies the OWN_REVIEW as a rapid review/rapid evidence synthesis **OR** explicitly describes a deliberate accelerated-review execution strategy. A short timeline, urgent research topic or quick publication alone does not establish this gate.
- Gate 2 — realized acceleration: METHODS_TEXT or the reported methodological account positively demonstrates that OWN_REVIEW actually **implemented** deliberate expedited review procedures, such as a purposefully narrowed search/eligibility scope, expedited verified screening/extraction, targeted reuse of existing reviews, parallelized work, task automation or another stated rapid-review process. **No one specific shortcut, number of reviewers, database count, exact duration or omission of appraisal is necessary.** Self-label alone without interpretably described realization is not enough.

**DO NOT CODE WHEN**
- Do not infer merely from a short publication timeline.
- If the own-review rapid modifier is not positively supported, **do not assert `RapidExecutionMode`**; an ordinary review is **not** an alternative coded value. Do not silently impose the separately unapproved `NOT_ESTABLISHED`/`NEGATIVE_VERIFIED` or `CLOSED_ZONE` annotation-status algorithms.

**Boundary notes**
- Short duration alone is insufficient; rapid execution must be intentional, positively evidenced and materially **implemented** by OWN_REVIEW.
- `RapidExecutionMode` is an execution/process modifier, not an independent review design, publication function, synthesis method or source document type. It may coexist with a separately evidenced `SystematicReviewDesign`, `ScopingReviewDesign` or `UmbrellaReviewDesign`.
- The `SystematizedReviewDesign` meaning concerns intentionally selected/limited systematic methods, **not necessarily acceleration**. Neither value automatically entails the other.
- A prospective `ProtocolFunction` for a future rapid review does not prove that OWN_REVIEW has **already executed** the planned rapid methods. Included source articles that are themselves rapid reviews do not establish OWN_REVIEW's execution.

**Positive examples**
- Schematic: the OWN_REVIEW explicitly calls its approach a rapid evidence synthesis and reports which review procedures it streamlined to shorten the evidence-production process.
- Source example, not an adjudicated label: *Bone mineral density changes during use of progestin-only contraceptives: a rapid review of recent evidence* (2025), [PMC12213273](https://pmc.ncbi.nlm.nih.gov/articles/PMC12213273), Methods: authors explicitly describe the rapid intent and their accelerated workflow, including reduced databases, verified screening/extraction and limited grey-literature searching.

**Negative examples**
- A review is completed quickly because it has a small corpus or additional reviewers, but no deliberate rapid-review approach is claimed or described.
- The review includes earlier rapid reviews as evidence; that describes its included corpus rather than OWN_REVIEW's execution mode.
- A review protocol proposes rapid methods for a future study but does not report their actual execution.
- A poorly reported systematic review uses a single screener or narrow search with no positive evidence of deliberate rapid execution; a critical outsider's quality assessment is not rapid-mode proof.

---

## revmeta:hasUpdateMode — update mode

**Tier:** `CORE_FACET`  
**Definition:** Relates the review investigation to an explicit living/continuous update mode in which the evidence synthesis is intended to be updated as new evidence becomes available.

**Boundary:** Living update mode is orthogonal to review design and publication function. Unit of analysis: the OWN_REVIEW.

### `revmeta:hasUpdateMode.LivingUpdateMode` — Living update mode

**Depth:** `CORE_FACET`  
**Definition:** A process modifier indicating an intentionally ongoing review that is planned to be updated as new evidence becomes available.

**CODE WHEN**
- Gate 1 — continuing-review commitment: CENTRAL_TEXT or METHODS_TEXT explicitly identifies the OWN_REVIEW as a **living review / living evidence synthesis** with continuing updating intent, **OR** explicitly commits to recurrently maintaining/updating the same review as new evidence arrives, without needing the literal word `living`. A one-time update, generic hope to revisit the topic or static database title is insufficient.
- Gate 2 — identifiable ongoing update pathway: The review describes a **credible prospective recurring mechanism** for finding, assessing and conditionally incorporating future eligible evidence into the same synthesis, such as periodic search/surveillance and follow-up synthesis cycles **or** evidence/impact-triggered surveillance and updating decisions. A repeatable plan for the initial/base living version suffices: **no completed second version, exact calendar cadence or demonstrated prior update is mandatory**. A GitHub repository or rerunnable pipeline alone is not a living-review maintenance plan.

**DO NOT CODE WHEN**
- A **one-off update** of an earlier review is insufficient unless the updated review also explicitly enters a continuing living mode with a credible ongoing update pathway.
- A rerunnable repository, regularly refreshed dataset/dashboard or open source-code release alone does not imply that the **evidence synthesis** is maintained and updated.
- An existing review's completed new edition does not by itself mean it remains living; actual living continuation must be signalled for the version under examination.
- A separate protocol describing a **future** living review, or another review including living reviews as its subjects, is not a completed OWN_REVIEW living-update mode.
- Do not import the still-unapproved `NOT_ESTABLISHED`/`NEGATIVE_VERIFIED` status algorithm merely because evidence of living update mode is missing.

**Boundary notes**
- A one-off updated review is not living; a **standing commitment plus a recognizable recurring/triggered evidence-surveillance and synthesis-update pathway** is required.
- The **first/base version** of a living review may qualify **before** its first subsequent update; this term describes the explicitly **planned ongoing mode**, not a count of past versions. Search/screen cycles need not produce an updated publication when no consequential new evidence emerges.
- A living review can later be explicitly retired. Do not confuse historical living status with evidence that maintenance remains active on a later publication date; assess the version's own claim, not an assumed live website state.
- A living modifier is independent of `SystematicReviewDesign`, `RapidExecutionMode`, `ProtocolFunction` and output artifacts. Periodic review updates are not automatically rapid, nor is rapid execution automatically living.
- Cochrane and PRISMA-LSR suggest context-specific surveillance intervals and reporting; **do not** import a mandatory monthly/quarterly search, platform, version history or adherence to a checklist into RevMeta's definition.

**Positive examples**
- Schematic: a newly published completed review explicitly identifies itself as a **living review** and specifies periodic surveillance of new studies plus a method for incorporating qualifying evidence when relevant; no previous version is yet available.
- Schematic: a review explicitly commits to continuing updates whenever prospectively specified evidence/impact triggers arise and explains how the synthesized findings will be revised, even without the exact self-label `living`.
- Methodological illustration: Cochrane Handbook 2026, Chapter 21, describes both initial and existing reviews transitioning into living mode, with recurring surveillance distinct from the timing of published updated syntheses.

**Negative examples**
- A one-time update of a 2022 systematic review identifies new studies but offers **no standing ongoing commitment or repeated evidence-surveillance pathway**.
- A public repository has reproducible scripts and a periodically refreshed results file, but the authors do not commit to updating the review's evidence synthesis.
- A protocol announces a future living review, but the document itself only describes prospective methods and contains no completed living evidence synthesis.
- A retired living review version explicitly states continuous updates have ceased; do not treat prior living status as proof of currently ongoing activity.

---

## revmeta:hasRegistrationStatus — registration status

**Tier:** `OPTIONAL_DETAIL`  
**Definition:** Classifies whether the review is explicitly registered in a formal review registry/comparable registration system or explicitly states that it was not registered.

**Boundary:** Registration status is an **optional detail about OWN_REVIEW**, not the included primary studies. `Registered` and `ExplicitlyNotRegistered` are mutually exclusive **for the same review/version and timepoint**. **Prospective/retrospective timing is a qualifier**, not an extra status value. A published protocol, an editable project, a draft application or silence about registration establishes neither status. Registration authority/record identity must be distinguished from a protocol DOI or a registration number belonging to included trials; the still-unapproved global negative-state algorithm is not imported.

### `revmeta:hasRegistrationStatus.Registered` — Registered

**Depth:** `OPTIONAL_DETAIL`  
**Definition:** The review investigation is explicitly registered in a review registry or comparable formal registration system.

**CODE WHEN**
- Gate 1 — explicit completed formal registration: CENTRAL_TEXT or METHODS_TEXT explicitly states that **OWN_REVIEW has been registered** in a formal review registry or comparable formal registration system, evidenced by an identifiable registration record/URL/unique number **OR** an unambiguous author assertion of completed registration in a named formal registry. A mere intention, saved draft, pending submission, protocol-publication DOI or editable research project is not completed formal registration.
- Gate 2 — correct review-level attribution: The reported registration **belongs to the review investigation under analysis**, not to a primary study/trial, an earlier or unrelated review, or a registration mentioned in an included paper. The record's identity and review-level context are sufficiently clear. A printed number is **not a separate universal gate** when the author unequivocally states completed formal registration in a named appropriate registry; absent independent registry lookup, record verification remains **unconfirmed**, not silently claimed.

**DO NOT CODE WHEN**
- A published protocol (journal article, ordinary DOI or repository document) alone is **not** equivalent to completed registration in a formal registry. An editable OSF project, unpublished registration draft, unapproved/pending submission or merely planned registration is also insufficient.
- Do not infer **prospective timing, completed review status or methodological quality** from a registration number alone. A retrospectively registered review can still be `Registered` where registration was actually completed.
- Do not code OWN_REVIEW from `ClinicalTrials.gov` or other trial registration numbers that identify **included source studies** rather than the review itself.

**Boundary notes**
- PRISMA 2020 **Item 24a** separately addresses review registration; **24b** addresses the protocol. A published protocol, OSF editable project or PRISMA-compliant reporting is not evidence of a completed registry record.
- Registration **status** does not assert when it happened: registration may be prospective or retrospective depending on the registry and dates; do not turn timing into a third status.
- Author statement of completed registration in a **named formal registry** can be positive without a printed ID; do not fabricate an ID or claim independent record validation. The record/author statement must unequivocally refer to the current review.
- `Registered` and `ExplicitlyNotRegistered` are mutually exclusive for the same review version/timepoint; if reports contradict or registry status changes, preserve chronology and identify the analyzed version.

**Positive examples**
- Schematic: the methods state **OWN_REVIEW was registered with PROSPERO and give its CRD registration ID**, clearly identifying the current review.
- Schematic: the authors unequivocally report that their own review **was registered** in a named formal OSF Registry or INPLASY, with an identifiable record even if the article omits its number. This is author-reported status; externally verified registry matching is a separate evidence task.
- A review's **retrospective registration**, clearly declared as completed in a formal registry, satisfies `Registered` regardless of the timing qualifier.

**Negative examples**
- A peer-reviewed **review protocol article** is published and cited but no formal registry registration of the OWN_REVIEW is stated.
- The paper lists `ClinicalTrials.gov` identifiers of **included trials**, not any registration of OWN_REVIEW.
- The authors say **a PROSPERO registration was submitted and is awaiting confirmation**, so only a pending application is documented.
- A paper gives an OSF **project** link, but no time-stamped submitted OSF **registration** record is identified.

### `revmeta:hasRegistrationStatus.ExplicitlyNotRegistered` — Explicitly not registered

**Depth:** `OPTIONAL_DETAIL`  
**Definition:** The publication explicitly states that the review was not registered.

**CODE WHEN**
- Gate 1 — explicit review-level non-registration: CENTRAL_TEXT or METHODS_TEXT **affirmatively and unambiguously states that OWN_REVIEW was not registered in a formal review registry or comparable registration system**, e.g. `This review was not registered`. Silence, a missing registration identifier, missing PROSPERO record, only a negative **prospective** timing statement or merely an unpublished protocol are insufficient.

**DO NOT CODE WHEN**
- Absence of a registration statement or number **does not** establish `ExplicitlyNotRegistered`; no automatic `NOT_ESTABLISHED` or `NEGATIVE_VERIFIED` annotation procedure is approved here.
- Statements `not preregistered`, `not in PROSPERO` or `no protocol was published` **do not unambiguously mean no registration**: retrospective/other-registry registration may exist.
- An application `planned` or `pending` does not itself satisfy either status; do not infer categorical non-registration when the authors did not say the review was not registered.

**Boundary notes**
- Silence is not explicit non-registration. `ExplicitlyNotRegistered` is a **positive author-declared negative**, not failure to discover a number or record.
- A categorical statement `our review was not registered` suffices even without searching every registry; **it is an author declaration**, not an independent certification that no registry record exists.
- Timing and version identity matter: `not preregistered` does not rule out retrospective registration, and a later actual registration can supersede an earlier status in a different version; do not co-code both values for the same review version/timepoint.

**Positive examples**
- Schematic: a completed review explicitly reports in its own Methods or registration section, **`This systematic review was not registered.`**
- Schematic: authors unambiguously state that they performed **no formal registry registration of their review**, rather than simply lacking a PROSPERO ID.

**Negative examples**
- The manuscript says nothing about review registration; silence cannot be turned into an explicit negative.
- The publication states `No protocol was published`; a protocol-publication statement does **not** establish non-registration.
- The paper says `We did not preregister`; it might have a **retrospective formal registration**.
- The authors report `We could not register in PROSPERO` without excluding registration in other appropriate formal registries.

---

## revmeta:hasAgentConfiguration — agent configuration

**Tier:** `OPTIONAL_DETAIL`  
**Definition:** Relates specified review workflow stages to the human, automated, or integrated human-machine configuration that performs substantive work at those stages.

**Boundary:** The primary distinction is `AutomatedAgent` (substantive software execution **without concurrent human judgment within that execution step**) versus `HybridHumanMachine` (functionally interdependent human/AI contributions **within one task/stage**, including iterative feedback over time). `SingleHumanReviewer` and `MultipleHumanReviewers` can coexist **at a broad stage only when their distinct subtasks/substages are explicitly evidenced and qualified**; do not label one indivisible two-human task 'single human only'. **Unit:** a specified OWN_REVIEW workflow stage/substage; **every assertion must carry its identified stage qualifier** and a term may recur across stages. The exact list of controlled stage identifiers in the unapproved global `conventions.md` is **not adopted** here.

### `revmeta:hasAgentConfiguration.SingleHumanReviewer` — Single human reviewer

**Depth:** `OPTIONAL_DETAIL`  
**Definition:** A workflow stage is performed by one human reviewer/analyst.

**CODE WHEN**
- Gate 1 — specifically qualified own-review stage: The publication identifies a specific **OWN_REVIEW** workflow stage or clearly separable substage and this is recorded as the assertion's stage qualifier. A paper-level team size, authorship count, tool name or generic `we` statement is not a stage-qualified allocation of review work.
- Gate 2 — substantive single-human execution: METHODS_TEXT/analysis explicitly reports that **one human reviewer performed substantive work** at the **qualified stage/substage**. If a second person checks or reconciles that same indivisible task, qualify the first-pass single-person substage separately rather than using `SingleHumanReviewer` as the only configuration for the wider verification-inclusive stage.

**DO NOT CODE WHEN**
- Do not infer the number of substantive reviewers from paper authorship, an acknowledgements list, or the word `we`.
- A configuration assertion **without a documented OWN_REVIEW workflow stage/substage qualifier** is unsupported; do not infer stage from author names alone.

**Boundary notes**
- Can coexist with `MultipleHumanReviewers` at a **broader** stage when **distinct substages** are explicitly described: e.g., an independent single-person first pass followed by two-person verification. Do not assert one-person-only execution for the entire inseparable two-human task.

**Positive examples**
- Schematic: 'Data extraction was performed by one reviewer.' Record `SingleHumanReviewer` **only for the explicitly identified data-extraction subtask** and retain its stage qualifier; if separately verified by another human, document the verification-inclusive task independently.

**Negative examples**
- The paper has a single author but no information about who performed study selection.
- The methods report 'one reviewer screened and a second independently checked exclusions': this is not exclusively single-human screening at the **verification-inclusive** stage, though an isolated first-pass substage may be identified.

### `revmeta:hasAgentConfiguration.MultipleHumanReviewers` — Multiple human reviewers

**Depth:** `OPTIONAL_DETAIL`  
**Definition:** A workflow stage is performed, checked, duplicated, or resolved by multiple human reviewers/analysts.

**CODE WHEN**
- Gate 1 — specifically qualified own-review stage: The publication identifies a specific **OWN_REVIEW** workflow stage or clearly separable substage and this is recorded as the assertion's stage qualifier. A paper-level team size, authorship count, tool name or generic `we` statement is not a stage-qualified allocation of review work.
- Gate 2 — substantive multiple-human execution or verification: METHODS_TEXT/analysis explicitly describes **two or more human reviewers performing, checking, independently duplicating, resolving or collaborating on substantive work** for the qualified stage. Full duplicate screening/independence is **not necessary**: one screener plus second-human verification can qualify at that verification-inclusive stage.

**DO NOT CODE WHEN**
- Do not infer multiple substantive human reviewers from a multi-author publication or the presence of human collaborators outside OWN_REVIEW's stage.
- A configuration assertion **without a documented OWN_REVIEW workflow stage/substage qualifier** is unsupported; do not infer stage from author names alone.

**Boundary notes**
- Independent duplicate work, consensus, collaborative work, and **single screener + independent second-human verification** each support the multiple-human value at an appropriately qualified stage. Do not impose duplicate/independent assessment as a mandatory count criterion.

**Positive examples**
- Schematic: two people independently screen titles/abstracts; a third resolves disagreements, with the specific screening stage recorded.
- Schematic: one person screens all records and **a second human verifies exclusions**; the verification-inclusive screening stage has `MultipleHumanReviewers`, despite lack of full duplicate screening.

**Negative examples**
- Five authors appear on the paper and Methods says `we screened`, without identifying substantive reviewer allocations.
- The screening study uses an AI classifier, but the source does not show that more than one human reviewer made or checked screening decisions.

### `revmeta:hasAgentConfiguration.AutomatedAgent` — Automated agent

**Depth:** `OPTIONAL_DETAIL`  
**Definition:** A stage-qualified configuration in which software or an algorithm executes a substantive review task without concurrent substantive human judgment in that execution step, although humans may configure, supervise, or review outputs before/afterward.

**CODE WHEN**
- Gate 1 — specifically qualified own-review stage: The publication identifies a specific **OWN_REVIEW** workflow stage or clearly separable substage and this is recorded as the assertion's stage qualifier. A paper-level team size, authorship count, tool name or generic `we` statement is not a stage-qualified allocation of review work.
- Gate 2 — algorithmically executed substantive review decision: METHODS_TEXT/analysis positively reports that software/algorithm **performed a substantive review task or decision at the qualified stage** without **concurrent substantive human judgment in that specific execution step** (e.g., autonomous eligibility exclusion or rule-based classification). Human parameter setting, training before the step, or a genuinely **separate later quality check** need not change the configuration of the automated execution; **mere software name, storage, search interface, deduplication display or static sorting is insufficient**.

**DO NOT CODE WHEN**
- Do not code passive bibliographic software, database interfaces, static sorting or citation storage as an `AutomatedAgent` solely because they are computer-operated.
- Do not use `AutomatedAgent` **for an indivisible same-task iterative human-machine decision loop** that has substantive interdependence; evaluate `HybridHumanMachine` for that task. Machine-only decisions may be separately qualified when actually evidenced.

**Boundary notes**
- Passive tool use is insufficient. A substantive algorithmic decision is a positive, unlike record display, storage, static citation management or passive background tools.
- **Before/after human involvement** does not defeat the machine-only configuration of a well-defined autonomous execution step; same-task human–machine feedback should instead be assessed under `HybridHumanMachine`.
- Distinguish from `HybridHumanMachine` by whether **human judgment substantively contributes to the same execution step/task**. Mere chronological proximity or a later independent manual stage is not same-task interdependence.

**Positive examples**
- Schematic: 'The classifier automatically excluded records below the relevance threshold **without human decisions on those exclusions**'; qualify `AutomatedAgent` to this automatic exclusion task rather than the entire review.
- Schematic: an algorithm classifies records in a separately identified step; human reviewers later conduct an independent audit of the machine-generated output, not an integrated same-step decision loop.

**Negative examples**
- Records are stored in a reference manager and retrieved through a database interface; no automated substantive review decision is documented.
- An active-learning model iteratively adapts its record ranking based on human reviewer decisions in the **same screening task**; that feedback loop is better examined as `HybridHumanMachine` rather than autonomous record exclusion.

### `revmeta:hasAgentConfiguration.HybridHumanMachine` — Hybrid human-machine

**Depth:** `OPTIONAL_DETAIL`  
**Definition:** A stage-qualified configuration in which human and automated/AI agents make substantively interdependent contributions within the same review task or stage, rather than merely using software as a passive tool.

**CODE WHEN**
- Gate 1 — specifically qualified own-review stage: The publication identifies a specific **OWN_REVIEW** workflow stage or clearly separable substage and this is recorded as the assertion's stage qualifier. A paper-level team size, authorship count, tool name or generic `we` statement is not a stage-qualified allocation of review work.
- Gate 2 — functionally interdependent same-task decisions: METHODS_TEXT/analysis positively describes humans and software/AI **jointly contributing substantive judgments, rankings, classifications or feedback to the same review task/stage**, so one contribution affects or is accepted/rejected by the other. **Iterative human labels that update a model and alter which records are subsequently reviewed** qualify even though actions occur at different clock times. Unconnected automation and later human work in **different tasks/stages** are not forced into a Hybrid assertion.

**DO NOT CODE WHEN**
- Do not code passive reference management, software interfaces, tabulation, ordinary search or merely naming an AI platform as `HybridHumanMachine` absent substantive human–algorithm interdependence in OWN_REVIEW's task.
- Do not collapse **independently executed** human-only and algorithm-only tasks, even if sequential within a broad review workflow, into a single `HybridHumanMachine` label without positive evidence that decisions in the **same** substantive task are interdependent.

**Boundary notes**
- Separate human and automated substantive **tasks/stages** must be represented separately rather than forced into hybrid; if the whole task has an active human–machine feedback loop, hybrid may be justified even with alternating rather than simultaneous actions.
- Require **substantive interdependence**, e.g. human review decisions update algorithmic prioritization or human acceptance/correction of suggestions shapes an integrated decision. Static passive software is insufficient; an output copied into a separate unrelated later task is not automatically hybrid.

**Positive examples**
- Schematic: 'The active-learning model updated its ranking after each human screening decision, and reviewers decided eligibility in that evolving order'; qualify `HybridHumanMachine` to the **iterative screening** task.
- Schematic: reviewers explicitly adjudicate/correct AI-generated extraction suggestions **within each source-level extraction task**, producing jointly determined fields. Do not infer Hybrid merely from LLM use elsewhere.

**Negative examples**
- A language model independently extracts evidence at one recorded stage and humans separately appraise risk of bias at another; record stage-specific automation and human configurations **without automatically merging them into Hybrid**.
- A static citation manager displays records for human screening; there is no substantive interdependent AI decision process.

---

## revmeta:claimsContributionType — claimed contribution type

**Tier:** `OPTIONAL_DETAIL`  
**Definition:** Relates the review publication to types of scholarly contribution that the authors explicitly present as principal value added by the work and materially realize.

**Boundary:** Assertions describe **the publication's explicit, author-reported principal scholarly value added and its substantive realization**, not merely what the review does, contains, cites or produces. Substantive type-fit overrides labels: a classification called a `framework` can be a taxonomy rather than an organizing framework. A review's **publication function**, **synthesis method**, **analytical object** and **output artifact** are independent of its own explicitly claimed principal contribution. Different contribution types may coexist only with distinct substantive author claims. No global text-zone, paragraph-count or negative-state rule is approved by this facet.

### `revmeta:claimsContributionType.TaxonomyContribution` — Taxonomy contribution

**Depth:** `OPTIONAL_DETAIL`  
**Definition:** A principal explicitly claimed contribution that introduces, substantially revises, or consolidates a structured classification scheme whose categories and organizing distinctions classify phenomena in the reviewed domain.

**CODE WHEN**
- Gate 1 — principal claim: the authors EXPLICITLY claim in prominent contribution-bearing text (abstract, introduction, a clearly marked contribution statement or conclusion) presents a classification/categorization scheme (even if labelled a 'classification framework') as a principal contribution/value added by the publication.
- Gate 2 — classification type fit: A **new, consolidated or substantially revised** scheme uses explicit domain categories, distinctions, dimensions or assignment rules to classify phenomena. Merely grouping reviewed papers in a descriptive table or using the word `framework` is insufficient.
- Gate 3 — substantive realization: The **specific claimed contribution** is meaningfully developed, grounded, explained or instantiated through appropriate reasoning, distinctions, relations, procedures, specifications, evidence or resources; it is **not** merely promised, named, displayed or suggested. No mandatory number of paragraphs, figure, section or external repository deposit is required as a universal scientific Gate.

**DO NOT CODE WHEN**
- Do not infer a contribution claim solely from the existence of a corresponding artifact, method, section, or recommendation.
- Generic usefulness, ordinary synthesis, incidental outputs, and routine implications are insufficient.
- If authors do not explicitly identify **this type** of principal scholarly contribution, do not infer a positive solely from a related method, section, output or artifact; do not import an unapproved absence-to-negative annotation-state rule.

**Boundary notes**
- Type-fit overrides label: a “classification framework” can be TaxonomyContribution when its substantive function is classification.

**Positive examples**
- The contribution list states '(1) we propose a taxonomy of X along three dimensions', and a section defines the categories and assigns the literature to them.

**Negative examples**
- A classification table appears in Section 4, but the abstract and contribution statements claim only 'a comprehensive review'.

### `revmeta:claimsContributionType.FrameworkContribution` — Framework contribution

**Depth:** `OPTIONAL_DETAIL`  
**Definition:** A principal explicitly claimed contribution that introduces, substantially revises, or consolidates an organizing structure of concepts, components, relations, stages, or rules intended to guide analysis, design, evaluation, or understanding.

**CODE WHEN**
- Gate 1 — principal claim: the authors EXPLICITLY claim in prominent contribution-bearing text (abstract, introduction, a clearly marked contribution statement or conclusion) presents a framework as a principal contribution/value added by the publication.
- Gate 2 — framework type fit: The claimed framework substantively connects components, concepts, stages, relations or decision rules to guide analysis, design, evaluation or understanding **beyond a simple partition into classes**. A name such as `classification framework` is not decisive.
- Gate 3 — substantive realization: The **specific claimed contribution** is meaningfully developed, grounded, explained or instantiated through appropriate reasoning, distinctions, relations, procedures, specifications, evidence or resources; it is **not** merely promised, named, displayed or suggested. No mandatory number of paragraphs, figure, section or external repository deposit is required as a universal scientific Gate.

**DO NOT CODE WHEN**
- Do not code solely because authors call a classification scheme a framework; if it only partitions phenomena into categories/dimensions, assess TaxonomyContribution.
- Do not infer from FrameworkArtifact presence alone.

**Boundary notes**
- FrameworkContribution requires organizing components/relations/stages/rules beyond classification alone; lexical “framework” is insufficient.

**Positive examples**
- 'Our main contribution is a framework linking stages, actors, and decision rules for X', and a section develops it.

**Negative examples**
- The authors claim a 'classification framework' that only partitions approaches into categories; evaluate TaxonomyContribution.

### `revmeta:claimsContributionType.ConceptualContribution` — Conceptual contribution

**Depth:** `OPTIONAL_DETAIL`  
**Definition:** A principal explicitly claimed contribution consisting of conceptual clarification, synthesis, integration, reframing, or a conceptual model where no more specific controlled contribution type adequately captures the claimed value.

**CODE WHEN**
- Gate 1 — principal claim: the authors EXPLICITLY claim in prominent contribution-bearing text (abstract, introduction, a clearly marked contribution statement or conclusion) presents conceptual clarification, integration, reframing, or a conceptual model as a principal contribution/value added by the publication.
- Gate 2 — distinct conceptual value fit: The authors principally claim substantive conceptual clarification, integration, reframing or modeling **that is not already adequately captured by a more specific contribution category**. Do not automatically co-code a taxonomy or framework as `ConceptualContribution` merely because its ideas are conceptual.
- Gate 3 — substantive realization: The **specific claimed contribution** is meaningfully developed, grounded, explained or instantiated through appropriate reasoning, distinctions, relations, procedures, specifications, evidence or resources; it is **not** merely promised, named, displayed or suggested. No mandatory number of paragraphs, figure, section or external repository deposit is required as a universal scientific Gate.

**DO NOT CODE WHEN**
- Do not infer a contribution claim solely from the existence of a corresponding artifact, method, section, or recommendation.
- Generic usefulness, ordinary synthesis, incidental outputs, and routine implications are insufficient.
- If authors do not explicitly identify **this type** of principal scholarly contribution, do not infer a positive solely from a related method, section, output or artifact; do not import an unapproved absence-to-negative annotation-state rule.

**Boundary notes**
- Use as the broader conceptual category only when a more specific taxonomy/framework contribution does not better capture the principal claim.

**Positive examples**
- 'We contribute a conceptual clarification distinguishing X from Y and a reframing of Z', and a section develops the distinctions.

**Negative examples**
- The claimed contribution is a taxonomy; do not add ConceptualContribution as a broader label for the same claim.

### `revmeta:claimsContributionType.MethodologicalContribution` — Methodological contribution

**Depth:** `OPTIONAL_DETAIL`  
**Definition:** A principal explicitly claimed contribution that introduces, adapts, systematizes, or critically develops a method, procedure, protocol, or methodological approach as scholarly value added by the review.

**CODE WHEN**
- Gate 1 — principal claim: the authors EXPLICITLY claim in prominent contribution-bearing text (abstract, introduction, a clearly marked contribution statement or conclusion) presents a method, procedure, guideline, checklist, protocol, or methodological workflow as a principal contribution/value added by the publication.
- Gate 2 — methodological value fit: The contribution **introduces, adapts, systematizes or critically develops** how research, evaluation or reviews should be performed, rather than merely applying or accurately describing an existing method or reporting checklist.
- Gate 3 — substantive realization: The **specific claimed contribution** is meaningfully developed, grounded, explained or instantiated through appropriate reasoning, distinctions, relations, procedures, specifications, evidence or resources; it is **not** merely promised, named, displayed or suggested. No mandatory number of paragraphs, figure, section or external repository deposit is required as a universal scientific Gate.

**DO NOT CODE WHEN**
- Do not infer a contribution claim solely from the existence of a corresponding artifact, method, section, or recommendation.
- Generic usefulness, ordinary synthesis, incidental outputs, and routine implications are insufficient.
- If authors do not explicitly identify **this type** of principal scholarly contribution, do not infer a positive solely from a related method, section, output or artifact; do not import an unapproved absence-to-negative annotation-state rule.

**Boundary notes**
- A structured checklist/guideline for conducting future research/evaluation can qualify as methodological contribution even if not labeled “methodology”.

**Positive examples**
- 'We contribute a checklist for reporting X experiments', and the checklist is given with a rationale for each item.

**Negative examples**
- The review follows an established methodology rigorously and describes it in detail, without claiming a new or adapted method.

### `revmeta:claimsContributionType.DesignArtifactContribution` — Design artifact contribution

**Depth:** `OPTIONAL_DETAIL`  
**Definition:** A principal explicitly claimed contribution that proposes or develops an engineered/design solution—such as an architecture, prototype, reference design, or design specification—as scholarly value added by the review.

**CODE WHEN**
- Gate 1 — principal claim: the authors EXPLICITLY claim in prominent contribution-bearing text (abstract, introduction, a clearly marked contribution statement or conclusion) presents an engineered/design solution as a principal contribution/value added by the publication.
- Gate 2 — design solution fit: The review principally proposes or substantively develops an engineered architecture, prototype, reference design, design specification or comparable solution, with its functions/components/relations described. A runnable implementation is **not** necessary where a substantial design specification is realized.
- Gate 3 — substantive realization: The **specific claimed contribution** is meaningfully developed, grounded, explained or instantiated through appropriate reasoning, distinctions, relations, procedures, specifications, evidence or resources; it is **not** merely promised, named, displayed or suggested. No mandatory number of paragraphs, figure, section or external repository deposit is required as a universal scientific Gate.

**DO NOT CODE WHEN**
- Do not infer a contribution claim solely from the existence of a corresponding artifact, method, section, or recommendation.
- Generic usefulness, ordinary synthesis, incidental outputs, and routine implications are insufficient.
- If authors do not explicitly identify **this type** of principal scholarly contribution, do not infer a positive solely from a related method, section, output or artifact; do not import an unapproved absence-to-negative annotation-state rule.

**Boundary notes**
- Distinguish claimed design contribution from a DesignArtifact object/output.

**Positive examples**
- 'We propose a reference architecture for X derived from the review', and its components and interfaces are specified.

**Negative examples**
- A figure sketches a generic pipeline of prior approaches, and no design is claimed as a contribution.

### `revmeta:claimsContributionType.BenchmarkContribution` — Benchmark contribution

**Depth:** `OPTIONAL_DETAIL`  
**Definition:** A principal explicitly claimed contribution that introduces or substantially develops a benchmark, benchmarking protocol, evaluation suite, or comparable standardized resource for comparative evaluation.

**CODE WHEN**
- Gate 1 — principal claim: the authors EXPLICITLY claim in prominent contribution-bearing text (abstract, introduction, a clearly marked contribution statement or conclusion) presents a benchmark, benchmarking protocol, or evaluation suite as a principal contribution/value added by the publication.
- Gate 2 — benchmark contribution fit: The review principally creates or substantially develops a standardized comparative-evaluation resource, task suite or benchmark protocol. Tabulating evaluations on **pre-existing** benchmarks does not count as the authors' new benchmark.
- Gate 3 — substantive realization: The **specific claimed contribution** is meaningfully developed, grounded, explained or instantiated through appropriate reasoning, distinctions, relations, procedures, specifications, evidence or resources; it is **not** merely promised, named, displayed or suggested. No mandatory number of paragraphs, figure, section or external repository deposit is required as a universal scientific Gate.

**DO NOT CODE WHEN**
- Do not infer a contribution claim solely from the existence of a corresponding artifact, method, section, or recommendation.
- Generic usefulness, ordinary synthesis, incidental outputs, and routine implications are insufficient.
- If authors do not explicitly identify **this type** of principal scholarly contribution, do not infer a positive solely from a related method, section, output or artifact; do not import an unapproved absence-to-negative annotation-state rule.

**Boundary notes**
- Distinguish claimed contribution from BenchmarkArtifact output and Benchmark analytical object.

**Positive examples**
- 'We introduce a benchmark suite and re-evaluate 20 methods under one protocol', and the tasks, data, and protocol are specified.

**Negative examples**
- The survey tabulates results reported by the original papers and claims 'a comparative overview'.

### `revmeta:claimsContributionType.ResourceContribution` — Resource contribution

**Depth:** `OPTIONAL_DETAIL`  
**Definition:** A principal explicitly claimed contribution that provides a reusable research asset—such as a curated dataset, repository, codebase, tool, registry, or structured reference collection—beyond ordinary supplementary material.

**CODE WHEN**
- Gate 1 — principal claim: the authors EXPLICITLY claim in prominent contribution-bearing text (abstract, introduction, a clearly marked contribution statement or conclusion) presents a curated/reusable collection, repository, dataset, codebase, tool, registry, or structured reference collection as a principal contribution/value added by the publication.
- Gate 2 — reusable resource fit: The authors substantially provide a reusable and identifiable curated dataset, repository, codebase, tool, registry or structured reference collection **beyond routine supplemental search strings, tables or raw extraction files**. A substantively realized collection **embedded in the paper** may qualify; a URL, DOI, public license or separate deposit is not universally mandatory.
- Gate 3 — substantive realization: The **specific claimed contribution** is meaningfully developed, grounded, explained or instantiated through appropriate reasoning, distinctions, relations, procedures, specifications, evidence or resources; it is **not** merely promised, named, displayed or suggested. No mandatory number of paragraphs, figure, section or external repository deposit is required as a universal scientific Gate.

**DO NOT CODE WHEN**
- Do not infer a contribution claim solely from the existence of a corresponding artifact, method, section, or recommendation.
- Generic usefulness, ordinary synthesis, incidental outputs, and routine implications are insufficient.
- If authors do not explicitly identify **this type** of principal scholarly contribution, do not infer a positive solely from a related method, section, output or artifact; do not import an unapproved absence-to-negative annotation-state rule.

**Boundary notes**
- A principal explicitly claimed and developed **reusable structured collection** can qualify even if it is **embedded in the paper** rather than externally deposited. No universal public repository, DOI or open-license requirement follows from the frozen definition.

**Positive examples**
- 'We release a curated, continuously updated repository of 500 papers with code links', with the address given in the abstract.

**Negative examples**
- Supplementary file S1 contains the search strings, and no resource is claimed.

### `revmeta:claimsContributionType.ArgumentativeContribution` — Argumentative contribution

**Depth:** `OPTIONAL_DETAIL`  
**Definition:** A principal explicitly claimed contribution that advances a structured thesis, critique, position, or reasoned argument derived from the review synthesis rather than merely reporting evidence.

**CODE WHEN**
- Gate 1 — principal claim: the authors EXPLICITLY claim in prominent contribution-bearing text (abstract, introduction, a clearly marked contribution statement or conclusion) presents a structured thesis, critique, position, or argument as a principal contribution/value added by the publication.
- Gate 2 — reasoned argumentative value fit: The review develops a **principal, logically connected thesis, critique or defended position grounded in its synthesis**, beyond routine discussion, isolated limitations or ordinary interpretive results.
- Gate 3 — substantive realization: The **specific claimed contribution** is meaningfully developed, grounded, explained or instantiated through appropriate reasoning, distinctions, relations, procedures, specifications, evidence or resources; it is **not** merely promised, named, displayed or suggested. No mandatory number of paragraphs, figure, section or external repository deposit is required as a universal scientific Gate.

**DO NOT CODE WHEN**
- Do not infer a contribution claim solely from the existence of a corresponding artifact, method, section, or recommendation.
- Generic usefulness, ordinary synthesis, incidental outputs, and routine implications are insufficient.
- If authors do not explicitly identify **this type** of principal scholarly contribution, do not infer a positive solely from a related method, section, output or artifact; do not import an unapproved absence-to-negative annotation-state rule.

**Boundary notes**
- Routine interpretation, a risk-of-bias section or general critique is insufficient unless a **structured position derived from synthesis** is explicitly principal contribution. May coexist with `PositionFunction` when its independent publication-role evidence is present, not by entailment.

**Positive examples**
- 'We argue, based on the synthesis, that current evaluation practice is invalid for X' is listed as a contribution and argued across a section.

**Negative examples**
- The discussion interprets the findings and notes limitations of the literature.

### `revmeta:claimsContributionType.ResearchAgendaContribution` — Research agenda contribution

**Depth:** `OPTIONAL_DETAIL`  
**Definition:** A principal explicitly claimed contribution that formulates and organizes multiple future research problems, questions, directions, or priorities into a coherent agenda.

**CODE WHEN**
- Gate 1 — principal claim: the authors EXPLICITLY claim in prominent contribution-bearing text (abstract, introduction, a clearly marked contribution statement or conclusion) presents multiple future research directions, problems, opportunities, or priorities as a principal contribution/value added by the publication.
- Gate 2 — coherent agenda fit: The authors organize **at least two distinct, substantive and synthesis-grounded future research problems, questions or priorities** into a meaningfully linked agenda, roadmap or program, with a rationale for how they relate. `Two` is the ordinary minimum of `multiple` in the unchanged definition, **not a sufficient criterion**: a disconnected list of three or more future suggestions does not qualify.
- Gate 3 — substantive realization: The **specific claimed contribution** is meaningfully developed, grounded, explained or instantiated through appropriate reasoning, distinctions, relations, procedures, specifications, evidence or resources; it is **not** merely promised, named, displayed or suggested. No mandatory number of paragraphs, figure, section or external repository deposit is required as a universal scientific Gate.

**DO NOT CODE WHEN**
- A Future Directions section, even containing three or more suggestions, does not satisfy this term unless the authors **principally claim and substantively develop a coherent agenda grounded in the review's synthesis**.
- Generic future work is insufficient.

**Boundary notes**
- A principal author claim about multiple coherent and substantively elaborated, synthesis-grounded future research problems can qualify with **two or more distinct directions**; the article's overall `AgendaSettingFunction` remains an independent publication-function assertion requiring its own evidence.

**Positive examples**
- Schematic: the authors explicitly claim that their central contribution is an agenda integrating two distinct unresolved research problems grounded in their synthesis, and develop each together with the conceptual or practical relationship between them.

**Negative examples**
- A `Future Directions` list offers five disconnected possibilities without any principal author claim or coherent synthesis-grounded agenda; do not infer `ResearchAgendaContribution` or `AgendaSettingFunction` automatically.

---

## revmeta:producesOutputArtifact — output artifact

**Tier:** `CORE_FACET`  
**Definition:** Relates the review to discrete, identifiable, reusable or independently referable scholarly artifacts generated as outputs of the review synthesis.

**Boundary:** Each assertion concerns **one identifiable scholarly product generated/released by OWN_REVIEW**, not a source object merely reviewed, a method performed or a manuscript's principal contribution claim. **Discreteness is functional**, not file-, figure-, title-, DOI- or platform-based: a bounded output may be **embedded** in article/appendix or separately deposited, provided its scope and reuse/independent referability are demonstrable. A filename, caption or software link alone is not enough; a formal name is not universally necessary. **Type fit overrides labels**, and multi-typing requires independent substantive structural/functional evidence for every asserted type; evidence that the review produced an `EvidenceMap` is not automatically evidence of an independent `FrameworkArtifact`. The unapproved global `DISCRETE_ARTIFACT` test and negative-state algorithm are not adopted.

### `revmeta:producesOutputArtifact.TaxonomyArtifact` — Taxonomy artifact

**Depth:** `CORE_FACET`  
**Definition:** A discrete classification scheme produced by the review that organizes domain entities or concepts into named categories using explicit distinctions, dimensions, or assignment principles.

**CODE WHEN**
- Gate 1 — OWN_REVIEW production: The identifiable product is **created, substantially assembled or substantively revised by the current review as its own scholarly output**, rather than merely copied, described or analyzed from prior literature; a separately cited source artifact does not qualify.
- Gate 2 — functional discrete identity: The output has **discernible boundaries, structure/content and scholarly-purpose identity** so that it can be independently referred to or reused as a product, **including when embedded in a figure, section, table or appendix**. A meaningful description, named section/figure, directly identified supplementary asset or explicit release can substantiate identity; **no particular name, single location, DOI, separate file, link or author principal-claim wording is universally mandatory**.
- Gate 3 — genuine domain classification: The product **classifies domain entities or concepts** using clear categories and meaningful distinctions, dimensions or assignment principles. A purely descriptive table of included papers, informal headings or a study-selection diagram is not a discrete taxonomy merely because it groups items.

**DO NOT CODE WHEN**
- Ordinary result tables, figures, lists, analysis steps, generic recommendations, or supplementary files without independent scholarly-product identity are insufficient.
- Do not infer a claimsContributionType value automatically from artifact presence.
- Do not multi-type the same product unless it independently satisfies every asserted artifact definition.

**Boundary notes**
- A **classification-only** structure is `TaxonomyArtifact` even if captioned `framework`. Multi-type `FrameworkArtifact` only if independent additional guiding components/stages/relations/rules are substantively present, not because classification has headings.

**Positive examples**
- Schematic: a bounded, independently referable review-authored taxonomy defines domain categories and assignment distinctions and is materially explained in a table/section; a named figure is helpful but not mandatory.

**Negative examples**
- Schematic: three informal headings group reviewed studies without explicit classification distinctions or independent scholarly-product identity.

### `revmeta:producesOutputArtifact.FrameworkArtifact` — Framework artifact

**Depth:** `CORE_FACET`  
**Definition:** A discrete, identifiable organizing or analytical framework produced by the review, with defined components/relations/rules that can be independently referred to or reused beyond an ordinary summary table.

**CODE WHEN**
- Gate 1 — OWN_REVIEW production: The identifiable product is **created, substantially assembled or substantively revised by the current review as its own scholarly output**, rather than merely copied, described or analyzed from prior literature; a separately cited source artifact does not qualify.
- Gate 2 — functional discrete identity: The output has **discernible boundaries, structure/content and scholarly-purpose identity** so that it can be independently referred to or reused as a product, **including when embedded in a figure, section, table or appendix**. A meaningful description, named section/figure, directly identified supplementary asset or explicit release can substantiate identity; **no particular name, single location, DOI, separate file, link or author principal-claim wording is universally mandatory**.
- Gate 3 — functional organizing framework: The product defines meaningful organizing concepts, components, stages, relations **or guiding rules** to inform future analysis/design/evaluation/implementation/understanding, **beyond only sorting phenomena into taxonomic bins**. A structured checklist/template can qualify when its **coherent guiding structure** is evident; an unstructured suggestion list or a map's row/column axes alone do not automatically create a second independent FrameworkArtifact.

**DO NOT CODE WHEN**
- Do not code a classification-only scheme that lacks framework structure beyond categories; use TaxonomyArtifact.
- Do not code an unstructured recommendation list.

**Boundary notes**
- A checklist/template can qualify if it is an **independently identifiable, coherent guiding structure** with organized elements and meaningful rules/use. A map's routine categorization axes, ordinary extraction form or unstructured list does not automatically create a separate framework artifact.

**Positive examples**
- The review presents 'the X evaluation framework', with four stages and decision rules, in a dedicated figure and section.

**Negative examples**
- A bulleted list of recommendations has no organizing structure.

### `revmeta:producesOutputArtifact.ConceptualModelArtifact` — Conceptual model artifact

**Depth:** `CORE_FACET`  
**Definition:** A discrete conceptual model produced by the review that represents concepts/entities and meaningful relationships among them; a simple list or category table is insufficient.

**CODE WHEN**
- Gate 1 — OWN_REVIEW production: The identifiable product is **created, substantially assembled or substantively revised by the current review as its own scholarly output**, rather than merely copied, described or analyzed from prior literature; a separately cited source artifact does not qualify.
- Gate 2 — functional discrete identity: The output has **discernible boundaries, structure/content and scholarly-purpose identity** so that it can be independently referred to or reused as a product, **including when embedded in a figure, section, table or appendix**. A meaningful description, named section/figure, directly identified supplementary asset or explicit release can substantiate identity; **no particular name, single location, DOI, separate file, link or author principal-claim wording is universally mandatory**.
- Gate 3 — relational conceptual model: The review-produced product **models concepts/entities/stages and substantive relationships among them** (e.g. causal, explanatory, process or conceptual links), not simply a list of variables, a source-summary table or the standard workflow of reviewing/screening papers. Its coherent model must be identifiable as the review's output, not an ornamental illustration.

**DO NOT CODE WHEN**
- Ordinary result tables, figures, lists, analysis steps, generic recommendations, or supplementary files without independent scholarly-product identity are insufficient.
- Do not infer a claimsContributionType value automatically from artifact presence.
- Do not multi-type the same product unless it independently satisfies every asserted artifact definition.

**Boundary notes**
- A generalized review-produced conceptual/process explanation of **domain phenomena** may qualify; a PRISMA **source-selection flowchart** or an illustration of the review's own conduct does not. `DesignArtifact` further requires an independently realized engineered solution.

**Positive examples**
- Figure 5, 'Conceptual model of X adoption', relates antecedents, mediators, and outcomes derived from the synthesis.

**Negative examples**
- A flowchart shows the review's own selection process.

### `revmeta:producesOutputArtifact.DesignArtifact` — Design artifact

**Depth:** `CORE_FACET`  
**Definition:** A discrete engineered or design-oriented output produced by the review, such as an architecture, prototype, reference design, design specification, or comparable solution with identity beyond descriptive analysis.

**CODE WHEN**
- Gate 1 — OWN_REVIEW production: The identifiable product is **created, substantially assembled or substantively revised by the current review as its own scholarly output**, rather than merely copied, described or analyzed from prior literature; a separately cited source artifact does not qualify.
- Gate 2 — functional discrete identity: The output has **discernible boundaries, structure/content and scholarly-purpose identity** so that it can be independently referred to or reused as a product, **including when embedded in a figure, section, table or appendix**. A meaningful description, named section/figure, directly identified supplementary asset or explicit release can substantiate identity; **no particular name, single location, DOI, separate file, link or author principal-claim wording is universally mandatory**.
- Gate 3 — engineered design solution: The product is a **review-authored proposed solution** (architecture, reference design, prototype, design specification, method/system process) with defined **solution components, interfaces, operations or constraints** rather than an abstract explanatory model or summary of earlier designs. A sufficiently developed reference design/specification may qualify without runnable software or physical implementation.

**DO NOT CODE WHEN**
- Do not code a schematic that merely illustrates prior approaches or generic possibilities without a review-authored proposed design.

**Boundary notes**
- A review-authored **engineering/reference solution** with components, operations, interfaces or feedback cycle can qualify as a design **specification** even if no executable system is released. A merely interesting `promising approach` or a drawing of prior designs is insufficient.

**Positive examples**
- The review proposes a reference architecture with named components and data flows, presented as its own design.

**Negative examples**
- A schematic illustrates how prior systems are typically built.

### `revmeta:producesOutputArtifact.BenchmarkArtifact` — Benchmark artifact

**Depth:** `CORE_FACET`  
**Definition:** A discrete reusable benchmark, evaluation suite, benchmarking protocol, or reference resource produced by the review to support standardized comparison or evaluation.

**CODE WHEN**
- Gate 1 — OWN_REVIEW production: The identifiable product is **created, substantially assembled or substantively revised by the current review as its own scholarly output**, rather than merely copied, described or analyzed from prior literature; a separately cited source artifact does not qualify.
- Gate 2 — functional discrete identity: The output has **discernible boundaries, structure/content and scholarly-purpose identity** so that it can be independently referred to or reused as a product, **including when embedded in a figure, section, table or appendix**. A meaningful description, named section/figure, directly identified supplementary asset or explicit release can substantiate identity; **no particular name, single location, DOI, separate file, link or author principal-claim wording is universally mandatory**.
- Gate 3 — standardized comparative evaluation: The review produces a **reusable, sufficiently specified benchmark, evaluation suite or protocol/reference evaluation resource** that standardizes comparative tasks, metrics, conditions, datasets or scoring/decision procedures. A table of results from **existing** benchmarks, incidental comparison of papers, or a single unrepeatable ranking is not a new BenchmarkArtifact.

**DO NOT CODE WHEN**
- Ordinary result tables, figures, lists, analysis steps, generic recommendations, or supplementary files without independent scholarly-product identity are insufficient.
- Do not infer a claimsContributionType value automatically from artifact presence.
- Do not multi-type the same product unless it independently satisfies every asserted artifact definition.

**Boundary notes**
- A benchmark **analyzed, compared or cited** as a source object is not a **new review-produced benchmark**. A sufficiently specified reusable benchmarking **protocol** may qualify without a hosted evaluation suite; a principal `BenchmarkContribution` claim is a separate facet.

**Positive examples**
- Schematic: OWN_REVIEW produces a reusable comparison suite with defined tasks, evaluation datasets and a transparent scoring procedure, not merely comparisons from prior benchmark papers.

**Negative examples**
- Schematic: OWN_REVIEW reviews earlier benchmarks and compares reported scores but does **not produce a new standardized evaluation resource**; assess analyzed benchmark objects independently.

### `revmeta:producesOutputArtifact.ResearchResource` — Research resource

**Depth:** `CORE_FACET`  
**Definition:** A discrete reusable research asset produced or released with the review, such as a curated dataset, codebase, repository, tool, registry, or structured reference collection that has identity beyond ordinary supplementary material.

**CODE WHEN**
- Gate 1 — own-review research asset: The review **produces or releases** a reusable research resource of its own (including a meaningfully curated structured reference collection), rather than merely citing or using a resource created by others.
- Gate 2 — independently identifiable reusable resource: The scholarly asset has **recognizable identity and content/scope** as a research product, embedded in the article or separately released. A **named public repository linked to the review** is sufficient evidence of *identity* where contents/attribution are clear, **but not automatically of substantial reuse value** (Gate 3). A DOI, public license, external deposit or complete in-paper inventory is not a necessary condition.
- Gate 3 — substantive reusable research resource: The product supplies a **meaningfully curated/reusable dataset, repository, codebase, tool, registry or structured reference collection** beyond ordinary bibliography, reproducibility search strings, ad hoc extraction tables or generic supporting files. A bounded **embedded** structured reference resource can qualify; external hosting and a separately asserted `ResourceContribution` are not mandatory.

**DO NOT CODE WHEN**
- Do not require exhaustive in-paper inventory of every repository file once release and identity are explicit.
- Ordinary supplementary files without reusable research-resource identity remain insufficient.

**Boundary notes**
- Ordinary supplements, source search logs, bibliography and extraction records are insufficient **unless** the review presents a genuinely distinct reusable/curated research resource. No mandatory DOI, separately deposited ZIP, public software license or author claim of **principal contribution**.

**Positive examples**
- Schematic: OWN_REVIEW releases a **distinctly identifiable curated and reusable** collection of reviewed publications with structured data and documented usage, embedded or in a clearly attributed named repository.

**Negative examples**
- Schematic: a supplementary appendix contains routine search strings and additional results tables only, without distinct reusable research-resource identity.

### `revmeta:producesOutputArtifact.ResearchAgenda` — Research agenda

**Depth:** `CORE_FACET`  
**Definition:** A discrete structured output that organizes multiple future research questions, problems, directions, or priorities into an identifiable agenda rather than a generic future-work paragraph.

**CODE WHEN**
- Gate 1 — OWN_REVIEW production: The identifiable product is **created, substantially assembled or substantively revised by the current review as its own scholarly output**, rather than merely copied, described or analyzed from prior literature; a separately cited source artifact does not qualify.
- Gate 2 — functional discrete identity: The output has **discernible boundaries, structure/content and scholarly-purpose identity** so that it can be independently referred to or reused as a product, **including when embedded in a figure, section, table or appendix**. A meaningful description, named section/figure, directly identified supplementary asset or explicit release can substantiate identity; **no particular name, single location, DOI, separate file, link or author principal-claim wording is universally mandatory**.
- Gate 3 — coherent plural research agenda: The product organizes **at least two distinct substantive future research questions, priorities or directions** into a coherent, independently identifiable **agenda, challenges/opportunities structure or roadmap**, grounded in the synthesized evidence and with meaningful organization/rationale. No fixed **three-item threshold** or compulsory dedicated table/figure is implied by the frozen `multiple` definition. Two unstructured suggestions or five disconnected bullets do **not** suffice.

**DO NOT CODE WHEN**
- **Generic future-work prose, even with numerous disconnected suggestions, is insufficient**. Two substantial linked questions can support a discrete ResearchAgenda when its output identity, organization and coherence are evidenced; a `Future Directions` section title alone does not establish the artifact.

**Boundary notes**
- An independently identifiable, substantively developed agenda can be embedded in a dedicated section/table **or coherently delimited prose**, without a separately hosted document or a literal `Research Agenda` heading. **Two** connected substantive priorities can suffice; an ordinary future-work heading or arbitrary list of three+ suggestions cannot.
- `ResearchAgenda` as **output artifact** does **not** require the separately accepted `ResearchAgendaContribution` Gate 1 of an author-explicit **principal** scholarly contribution. Likewise the publication function `AgendaSettingFunction` is independent.

**Positive examples**
- Schematic: a review-generated, independently referred research roadmap develops **two distinct yet connected priorities** derived from review evidence, with a reusable agenda structure in prose/table. A larger roadmap may likewise qualify without minimum three.

**Negative examples**
- Schematic: a conclusion lists five unrelated speculative topics without a coherent agenda or independently identifiable structured output; its item count alone does not establish ResearchAgenda.

### `revmeta:producesOutputArtifact.EvidenceMap` — Evidence map

**Depth:** `CORE_FACET`  
**Definition:** A discrete structured representation of the distribution of evidence across defined dimensions or questions, intended to show coverage, concentration, and/or gaps; an ordinary results table is insufficient.

**CODE WHEN**
- Gate 1 — OWN_REVIEW production: The identifiable product is **created, substantially assembled or substantively revised by the current review as its own scholarly output**, rather than merely copied, described or analyzed from prior literature; a separately cited source artifact does not qualify.
- Gate 2 — functional discrete identity: The output has **discernible boundaries, structure/content and scholarly-purpose identity** so that it can be independently referred to or reused as a product, **including when embedded in a figure, section, table or appendix**. A meaningful description, named section/figure, directly identified supplementary asset or explicit release can substantiate identity; **no particular name, single location, DOI, separate file, link or author principal-claim wording is universally mandatory**.
- Gate 3 — substantive evidence-distribution map: The product **systematically represents evidence availability, coverage, concentration and/or gaps across explicit substantive dimensions or questions**, with an identifiable mapping structure and scope. It may be a matrix, bubble chart, interactive map or another bounded representation; **interactive software, a two-axis grid, or a particular Campbell reporting format is not mandatory**. A routine study-characteristics table or PRISMA selection flowchart is not a produced EvidenceMap.

**DO NOT CODE WHEN**
- Ordinary result tables, figures, lists, analysis steps, generic recommendations, or supplementary files without independent scholarly-product identity are insufficient.
- Do not infer a claimsContributionType value automatically from artifact presence.
- Do not multi-type the same product unless it independently satisfies every asserted artifact definition.

**Boundary notes**
- An ordinary result matrix/table is insufficient unless it demonstrably operates as an **independently referable evidence-distribution product** across defined domain dimensions/questions. In Campbell guidance the **map framework** names mapping axes; that does not automatically entail a separate `FrameworkArtifact` output. A method `DescriptiveMappingSynthesis` alone is likewise insufficient.

**Positive examples**
- Schematic: the review produces an **independently referable evidence map** locating included studies across intervention and outcome categories and highlighting distributional concentrations and gaps; the map may be a static matrix, bubble plot or alternate bounded representation.

**Negative examples**
- Schematic: an ordinary paper-specific data-extraction table lists interventions and outcomes study by study, with no separate distribution/coverage mapping product. A PRISMA flow diagram is likewise not an evidence map of domain questions.

---

## revmeta:hasOrganizingLens — organizing lens

**Tier:** `REVIEW`  
**Definition:** Relates the review to an explicit organizing perspective through which relationships among subject-matter levels or layers are synthesized.

**Boundary:** Current singleton vocabulary is domain-sensitive and showed a zero pooled Jaccard in confirmatory evaluation; extension-module treatment is preferable unless revalidated.

### `revmeta:hasOrganizingLens.CrossLayerLens` — Cross-layer lens

**Depth:** `REVIEW`  
**Definition:** An organizing lens in which the review explicitly defines at least two distinct layers/levels of a system or phenomenon and materially synthesizes relationships between them—such as dependencies, interfaces, propagation, feedback, trade-offs, or co-design—rather than merely covering multiple components, axes, or phases.

**CODE WHEN**
- Research-only Gate 1 — the review explicitly defines or operationally distinguishes at least two levels/layers that differ in scope, function, or abstraction and are treated as levels rather than merely categories.
- Research-only Gate 2 — relations between those layers (e.g. dependency, interface, propagation, feedback, trade-off, co-design) are themselves material synthesis targets.
- Both gates must be supported; borderline cases remain ambiguous in FULL_SEMANTIC_AUDIT.

**DO NOT CODE WHEN**
- Do not code mere coverage of multiple axes, components, perspectives, phases, modules, or taxonomy dimensions.
- Do not code when the paper discusses several levels but does not synthesize relationships between them.
- Do not use in CORE_ONLY or CORE_PLUS_OPTIONAL production annotation.

**Boundary notes**
- Require at least two defensibly distinct layers and an explicit relation between them as an object of synthesis.
- Multiple taxonomy axes, train/test phases, components, or perspectives alone are insufficient.
- Because “layer” remains under-specified across domains, retain REVIEW status pending revalidation.

**Positive examples**
- The synthesis explicitly links architecture-level, evaluation-level, and governance-level phenomena and analyzes dependencies/trade-offs among those defined layers.

**Negative examples**
- A taxonomy has two axes or a method has train/test phases, but relationships between distinct layers are not themselves synthesized.

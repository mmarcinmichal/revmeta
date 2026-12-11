"""Offline W3ID .htaccess in the registered form; no registration or HTTP.

The text below equals ``ids/revmeta/.htaccess`` on the default branch of
perma-id/w3id.org. Its patterns are generic, so this module only checks that
every RevMeta IRI in the verified graphs matches one of them. A graph IRI
outside the patterns, or any change to the text, needs a W3ID pull request.
"""
from __future__ import annotations

import re

from rdflib import Graph, RDF, URIRef
from rdflib.namespace import SKOS

BASE = "https://w3id.org/revmeta/"
PAGES_BASE = "https://mmarcinmichal.github.io/revmeta/"

REGISTERED_HTACCESS = rf"""# RevMeta vocabulary identifiers: {BASE}
# Maintainer: @mmarcinmichal (https://github.com/mmarcinmichal)
# Documentation: {PAGES_BASE}
# Published RDF describes the currently defined terms and guidance items.
RewriteEngine on

# Published representation files: retain direct document URLs.
RewriteRule ^(vocabulary\.(?:ttl|jsonld)|decision-states\.ttl|mappings\.sssom\.(?:ttl|tsv)|alignments\.ttl)$ {PAGES_BASE}$1 [R=303,L]

# The mapping set and the decision-state identifiers use separate RDF graphs.
RewriteRule ^mappings$ {PAGES_BASE}mappings.sssom.ttl [R=303,L]
RewriteRule ^(decisionStates|state/[A-Z_]+)$ {PAGES_BASE}decision-states.ttl [R=303,L]

# The vocabulary graph handles ontology IRIs (including guidance and sources).
# Membership/validity of a term is determined by the published RDF, not by w3id.
RewriteCond %{{HTTP_ACCEPT}} text/turtle [NC]
RewriteRule ^(.*)$ {PAGES_BASE}vocabulary.ttl [R=303,L]
RewriteCond %{{HTTP_ACCEPT}} application/ld\+json [NC]
RewriteRule ^(.*)$ {PAGES_BASE}vocabulary.jsonld [R=303,L]

# Human-readable anchors exist for concepts and facets only.
RewriteRule ^$ {PAGES_BASE}index.html [R=303,L]
RewriteRule ^facet/([A-Za-z][A-Za-z0-9_-]*)$ {PAGES_BASE}index.html#facet-$1 [R=303,L,NE]
RewriteRule ^([A-Za-z][A-Za-z0-9_-]*\.[A-Za-z][A-Za-z0-9_-]*)$ {PAGES_BASE}index.html#concept-$1 [R=303,L,NE]
RewriteRule ^scheme$ {PAGES_BASE}index.html [R=303,L]

# Guidance, source metadata and properties have no HTML fragment targets.
RewriteRule ^(.+)$ {PAGES_BASE}vocabulary.ttl [R=303,L]
"""

CONCEPT = re.compile(r"[A-Za-z][A-Za-z0-9_-]*\.[A-Za-z][A-Za-z0-9_-]*")
FACET = re.compile(r"[A-Za-z][A-Za-z0-9_-]*")
STATE = re.compile(r"[A-Z_]+")


def _local(nodes) -> set[str]:
    return {str(node)[len(BASE):] for node in nodes
            if isinstance(node, URIRef) and str(node).startswith(BASE)}


def _local_iris(graph: Graph) -> set[str]:
    """All RevMeta URIRefs used anywhere in the RDF graph, including predicates."""
    return _local(node for triple in graph for node in triple)


def render_w3id_draft(vocabulary: Graph, states: Graph, mappings: Graph) -> str:
    """Return the registered .htaccess after checking the graphs fit its patterns.

    Concepts and facets need HTML anchors (checked by the Pages preview), so
    their names must match the anchor rules. Decision states and the mapping
    set have separate Turtle documents with fixed identifiers. Any other
    vocabulary IRI is served by the vocabulary catch-all rules.
    """
    concepts = _local(vocabulary.subjects(RDF.type, SKOS.Concept))
    facets = {p[len("facet/"):] for p in _local(vocabulary.subjects(RDF.type, SKOS.Collection))
              if p.startswith("facet/")}
    schemes = _local(vocabulary.subjects(RDF.type, SKOS.ConceptScheme))
    if not concepts or schemes != {"scheme"}:
        raise ValueError("Missing concepts or vocabulary scheme")
    if any(not CONCEPT.fullmatch(name) for name in concepts):
        raise ValueError("Concept IRI outside the registered W3ID pattern")
    if any(not FACET.fullmatch(name) for name in facets):
        raise ValueError("Facet IRI outside the registered W3ID pattern")

    state_names = {p[len("state/"):] for p in _local(states.subjects(RDF.type, SKOS.Concept))
                   if p.startswith("state/")}
    state_schemes = _local(states.subjects(RDF.type, SKOS.ConceptScheme))
    if (state_schemes != {"decisionStates"} or not state_names
            or any(not STATE.fullmatch(name) for name in state_names)
            or _local_iris(states) != state_schemes | {"state/" + n for n in state_names}):
        raise ValueError("Unexpected decision-state IRIs")
    mapping_sets = _local(mappings.subjects(RDF.type, URIRef("https://w3id.org/sssom/MappingSet")))
    if mapping_sets != {"mappings"} or not _local_iris(mappings) <= concepts | mapping_sets:
        raise ValueError("Unexpected mapping-set IRIs")
    return REGISTERED_HTACCESS

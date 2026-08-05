---
title: "Fully Geometric Multi-Hop Reasoning on Knowledge Graphs with Transitive Relations"
tldr: 'Multi-hop reasoning where logical operations are genuine geometric transformations rather than learned neural components, with a loss that preserves transitivity.'
collection: publications
permalink: /publication/geometre
authors:  Fernando Zhapa-Camacho, Robert Hoehndorf
venue: 'ESWC 2026'
venueurl: https://2026.eswc-conferences.org/program/accepted-papers/
date: 'Mar 2026'
sortdate: '2026-03'
theme: embeddings
arxiv: 'https://arxiv.org/abs/2505.12369'
codeurl: 'https://github.com/bio-ontology-research-group/GeometrE'
pubicon: 'geometre'
citation: 'geometre'
---

Geometric embedding methods have shown to be useful for multi-hop
reasoning on knowledge graphs by mapping entities and logical
operations to geometric regions and geometric transformations,
respectively. Geometric embeddings provide direct interpretability
framework for queries. However, current methods have only leveraged
the geometric construction of entities, failing to map logical
operations to geometric transformations and, instead, using neural
components to learn these operations. We introduce GeometrE, a
geometric embedding method for multi-hop reasoning, which does not
require learning the logical operations and enables full geometric
interpretability. Additionally, unlike previous methods, we introduce
a transitive loss function and show that it can preserve the logical
rule $\forall a,b,c : r(a,b) \land r(b,c) \to r(a,c)$ . Our
experiments show that GeometrE outperforms current state-of-the-art
methods on standard benchmark datasets.

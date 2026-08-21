---
title: "Neuro-symbolic learning over OWL 2 DL via consequence-based compilation to differentiable circuits"
tldr: 'Compiles a full SROIQ ontology into a differentiable circuit so a perception network can be trained against OWL 2 DL entailment, and shows how to characterize and mitigate reasoning shortcuts in a non-Horn description logic.'
collection: publications
permalink: /publication/baobab
authors: 'Olga Mashkova, Asaad Mohammedsaleh, Fernando Zhapa-Camacho, Robert Hoehndorf'
date: 'Sep 2026'
sortdate: '2026-09'
theme: embeddings
venue: 'NeSy 2026'
venueurl: 'https://2026.nesyconf.org/'
arxiv: 'https://arxiv.org/abs/2608.17741'
codeurl: 'https://github.com/bio-ontology-research-group/baobab'
citation: 'baobab'
---

OWL 2 DL ontologies, grounded in the description logic SROIQ, express large
knowledge bases in biomedicine and the Semantic Web. Neuro-symbolic (NeSy)
learners over description logics either embed the ontology in a continuous
space, abandoning classical entailment, or restrict to the Horn fragment EL++,
which has a single canonical model. We present Baobab, which compiles a SROIQ
ontology with a finite ABox into a Sentential Decision Diagram (SDD): it
saturates a propositional core under a consequence-based calculus and
instantiates the remaining SROIQ features (nominals, number restrictions, and
the role axioms) over the active domain. The SDD's evidence-conditioned weighted
model count then trains a perception network to recognize real images under
partial ABox supervision: on an ontology that exercises every distinctive SROIQ
feature, a CNN learns to read MNIST digits coupled by a successor relation and
recovers latent ontology concepts that an independent perception leaves at
chance. When the supervision admits several ontology-consistent completions, an
independent perception collapses onto one, a reasoning shortcut: we show that a
mixture indexed by the query's justifications can represent the calibrated
posterior no independent perception can, and that seeding it from the circuit's
enumerated completions attains the Bayes-optimal posterior on a real-image MNIST
task where single-WMC and learned mixtures (the BEARS-ensemble hypothesis class)
do not: to our knowledge the first to characterize and mitigate reasoning
shortcuts in a non-Horn description logic. Soundness of the compiler and the
representation result are machine-checked in Lean 4.

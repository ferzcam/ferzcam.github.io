---
title: "Successive Adaptive Linear Neural Modeling for Equidistant Real Roots Finding"
tldr: 'Finds equidistant real roots with a self-organising map that localises each root, followed by Adaline regression within each region.'
collection: publications
permalink: /publication/roots
authors: 'Joseph R. González, Fernando Zhapa-Camacho, Oscar V. Guarnizo, Francisco Ortega-Zamorano'
date: 'Oct 2018'
sortdate: '2018-10'
theme: other
venue: 'ETCM 2018'
venueurl: 'https://attend.ieee.org/etcm-2018/'
paperurl: 'https://doi.org/10.1109/ETCM.2018.8580280'
citation: 'roots'
---

 
The main objective of this work has been to implement a model to find
equidistant real roots using a Successive Adaptive Linear Neural
Modeling which uses two approaches: a Self Organized Map (SOM) and an
Adaptative Linear Neuron (Adaline). A SOM model has been used with a
new neighborhood function Λ, and a physical distance β with which the
task is divided in sub-processes reducing the complexity of the task
because the SOM model can delimited the areas where a single root
exist. Then, through a successive approach, it is applied an
Feed-forward neural model with a learning process base on Adaline
neuron with pocket in each pair of regions for finding the real root
values with a reduced precision. Finally, several experiments were
done consider CPU time, relative error, distance between the roots and
polynomial degrees. The results show that the time complexity grows in
a linear or logarithmic way. Also, the error does not increase in a
higher rate than the degree of polynomial or the root distance.

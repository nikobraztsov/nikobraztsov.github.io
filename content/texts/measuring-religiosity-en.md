---
title: "How Is Religiosity Measured in Scientific Research?"
date: "2026-12-02"
slug: "measuring-religiosity"
translationKey: "measuring-religiosity"
description: "A preliminary study of 36,515 OpenAlex records: semantic regions, clustering limitations and the measurement of religiosity."
tags: ["religious studies", "computational social science", "research"]
draft: false
cover:
  image: "/images/texts-dec2026/religiosity-cover.webp"
  alt: "A preliminary study of 36,515 OpenAlex records: semantic regions, clustering limitations and the measurement of religiosity."
  relative: false
  caption: "Decorative illustration, not an empirical data visualisation."
cardSource: "RRS Congress · 2026"
cardSummary: "Preliminary results of a bibliometric and semantic study of 36,515 OpenAlex records on religiosity."
---

*Adapted from a presentation at the Ninth Congress of the Russian Religious Studies Society (Moscow, 15 October 2026). This article describes the preliminary results presented in October; the project is ongoing.* [Congress website](https://rro.org.ru/kongress-2026/).

“How do you define religiosity?” is one of the more uncomfortable questions a scholar of religion can be asked, particularly by someone who reasonably expects a two-sentence answer. We have been debating the definition of religion for decades, and the situation with religiosity is hardly better. Yet religiosity appears routinely in empirical studies. Psychologists study its relationship with well-being, medical researchers with health, and economists with consumer behaviour. Sometimes it is included in a regression model almost by default. I wanted to know what these studies actually measure.

## Can we dispense with the concept of religiosity?

My starting point was a 2015 article by the Russian sociologist of religion Mikhail Smirnov, “Is It Possible to Dispense with the Concept of Religiosity in the Study of Religion?” Smirnov argued that individual scientific characterisations of religiosity may capture something real, while none exhausts the range of experiences and states covered by the concept. He suggested focusing on particular manifestations of religiosity and treating the broader concept as a framework.

I wanted to approach this problem computationally. My initial hypothesis was that conceptualisations and operationalisations differ substantially across research contexts. Perhaps several quite different research traditions happen to use the same word. I divided the project into two stages: mapping the contexts in which the term occurs, then examining how individual studies measure it. As it turned out, even the first stage was a substantial undertaking.

## Constructing the corpus

I used [OpenAlex](https://openalex.org/), restricting the corpus to publications from 2010 to 2026 containing the English word *religiosity* in their title or abstract. This deliberately excludes studies using *religiousness*, *piety*, *faith*, or other related terms. A broader search produces a considerably larger and more heterogeneous corpus, but I wanted a clearly bounded starting point.

The October extraction contained 36,515 unique records. After preprocessing, 29,386 documents remained available for textual analysis. I removed duplicates, missing and excessively short abstracts, and filtered texts by language. OpenAlex's language metadata did not always match the abstracts, so I also checked their linguistic composition. Some records with English abstracts had Indonesian titles, an important consideration when interpreting the clustering results.

![Original and cleaned corpus](/images/texts-dec2026/corpus-en.webp)

*Fig. 1. Records in the October extraction and documents available for textual analysis. Source: [my October presentation and report](/news/news-rro-congress-en/).*

The annual number of records increased from 843 in 2010 to approximately 4,000 in 2025, a compound annual growth rate of around 10.9%. This should not be read as a direct estimate of growing scientific interest in religion. The coverage of OpenAlex and the popularity of the particular search term also matter. The 2026 data cover only part of the year. I find changes in the composition of the corpus more interesting than the aggregate count.

## Eight regions of the literature

I began by examining words appearing in the same sentences as *religiosity*. These included *spirituality*, *well-being*, *intention*, and *variable*. The terms already suggest quite different research questions: religiosity may be discussed alongside spirituality and coping, or treated as a variable explaining intentions to purchase particular goods. Co-occurrence alone, of course, tells us nothing about causality.

For a more systematic analysis, I represented titles and abstracts using TF-IDF, reduced their dimensionality to 100 components with truncated SVD, and applied k-means. I examined solutions with four to twenty clusters and selected eight interpretable regions. The silhouette coefficients were low (0.046–0.058), so these should not be understood as eight sharply separated disciplines. They are a useful map of overlapping areas of the literature.

![Document counts across eight regions](/images/texts-dec2026/clusters-en.webp)

*Fig. 2. Eight regions of the textual corpus (N = 29,386). Colours indicate four broader areas. Counts from the October presentation; chart redrawn for this article.*

Psychological and medical surveys formed the largest individual region. Clinical research, spirituality and coping, and studies of political and social attitudes constituted related areas. Other regions concerned religion and identity, historical and humanities research, Islamic economics, halal consumption, and education.

Indonesian publications were particularly prominent in the latter groups. The share of research on halal consumption, quantitative studies of influence, and Islamic education increased, while the share of psychological and medical surveys fell despite a roughly 2.4-fold increase in their absolute number. One region, however, was partly characterised by the language of titles. I would hesitate to interpret a possible artefact of textual representation as a distinct field of knowledge.

Repeated clustering on a random 80% subsample yielded an adjusted Rand index of about 0.95 relative to the main solution. Using abstracts alone gave 0.84, and relaxing the language filter gave 0.57. The last result is especially important: stability under subsampling does not imply robustness to preprocessing decisions.

## What are we actually measuring?

So far, the analysis has concerned the semantics of scientific texts. The most interesting question remains open. If two clusters use different vocabularies, do they necessarily use different measures of religiosity? Psychologists and economists might use the same index. Conversely, two studies of the same subject might measure religiosity quite differently.

A researcher could ask about religious affiliation, service attendance, the importance of religion in a person's life, or use a multidimensional instrument such as the Duke University Religion Index (DUREL). What happens when these different indicators receive the same label? Neither a word cloud nor a cluster of abstracts can answer this question. The next step is manual coding of indicators, scales, and measurement procedures, supplemented by examination of full texts where necessary.

Several outcomes are possible. Semantic differences might correspond to systematic differences in measurement. Alternatively, a relatively small set of similar instruments might dominate across diverse research contexts. Or the relationship between cluster membership and operationalisation might be weak. Any of these results would inform the methodological debate from which the project began.

## Do we need a unified definition at all?

At the congress, someone asked an excellent question: why assume that religiosity must be defined identically in all studies? If a scale is adequate for a specific research question, why not use it? My background in religious studies probably explains why I am reluctant to leave this question entirely to individual disciplines. I would like scholars of religion to participate in discussions of what is being measured under the label of religiosity, particularly outside our own field. Unification may ultimately prove unnecessary or impossible; that would be a perfectly legitimate finding.

For now, the evidence concerns the diversity of contexts in which *religiosity* appears and changes in the corpus's composition. The measurement question remains to be tested. Computational methods can help turn a long-standing theoretical debate into an empirically tractable research question.

## Further reading and materials

- Smirnov, M. Y. (2015). Is It Possible to Dispense with the Concept of Religiosity in the Study of Religion? [In Russian.] *Vestnik Russkoi Khristianskoi Gumanitarnoi Akademii*, 16(2), 145–153.
- Koenig, H. G., & Büssing, A. (2010). [The Duke University Religion Index (DUREL): A Five-Item Measure for Use in Epidemiological Studies](https://doi.org/10.3390/rel1010078). *Religions*.
- [OpenAlex documentation](https://docs.openalex.org/).
- [October presentation and conference report](/news/news-rro-congress-en/).
- [From Description to Explanation: Analytical Sociology and the Study of Religion](/texts/analytical-sociology-religion/).

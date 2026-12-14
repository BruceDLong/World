# World history: development stages

## Current objective

Build the basic physical-world and history structure first, then grow factual coverage and later domains in the order below. The eventual breadth is that of a well-informed high-school student, with extra detail where organisms, people, and civilization histories need it.

The common temporal anchor is **astronomical year 0**, as already chosen by the user. This is a coordinate origin, not Earth's formation or the beginning of the Universe. Histories can extend before and after it. Preserve source date conventions when adding factual ages; do not introduce a different origin for each subject.

## Stage order

| Stage | Work | What is deferred |
| --- | --- | --- |
| 1 — now | Basic temporal and physical-world structure: celestial individuals, their relationships, continuing histories, and geographic structure. Add physical Earth facts progressively. | Biological taxonomy, person/civilization models, and a research/provenance ontology are not prerequisites. |
| 2 | Life: kingdoms and other useful biological groups, organisms, populations, habitats, histories, humans, and the person model. | Civilization histories. |
| 3 | Civilizations: occupation, settlements, cities, nations, governments, and changing social and territorial relationships. | Academic and research institutions as a full domain. |
| 4 | Academic fields, institutions, researchers, experiments, and papers; connect earlier knowledge to this work and give credit. | Complete bibliographic or personal records remain open where information is missing. |

These boundaries express implementation priorities. They do not assert that the subjects are independent or require every fact in one domain to be complete before the next begins.

## Physical Earth scope

Develop Earth's formation; its relation to Sun and Moon; rotation and local day/night; orbital and tidal relationships; major physical changes; atmosphere, oceans, and ice; changing land connections and continental configurations; and the modern land/ocean setting. The later life stage, including humans and persons, attaches its histories to these same individuals, places, and spans.

Use ordinary existing Proteus constructs. Introduce detail because a domain question needs it, rather than creating unused generic assertion records or a large set of empty future types. Keep identity distinct from changing descriptions. A named geological period contains many changes; it is not one unchanging Earth state.

There is no obligation to preserve earlier model shapes. Keep useful meanings and names, and remove obsolete constructions.

Catalogs may have presentation order for storage and indexing. That order asserts neither chronology nor causation. A catalog is not a T-history; dates, spans, and explicit relationships carry temporal meaning.

## Retire the orientation probe

The two arbitrary Earth orientations were a traversal probe from the Universe to a state. The user reports that it passed and was then forgotten. It was not an intended Earth-history model or a requirement to have two states.

Remove its values and dependent expectations. Do not preserve it as a current failing requirement or mandatory diagnostic, and do not describe the new structure as a better Earth model replacing it. Historical failure notes are not a current validation run. Test the actual new structure with relevant cases and report their observed results.

## Research now; credit later

[The research ledger](history-research-ledger.md) retains the 25 scientific sources gathered for the wider history scope. It is temporary development bookkeeping. Its source IDs, papers, authors, and institutions are not runtime facts imported by the initial model.

Keep those records so stage 4 can identify academic fields, institutions, researchers, experiments, and publications and connect them to knowledge already modeled. Missing bibliographic details remain explicitly incomplete until checked. A publication date is distinct from the ancient interval it describes.

## Validation

Validate the implemented structure, including the agreed anchor, continuing identities, meaningful celestial relationships, temporal scope, and the ability to refine geography. Separate structure checks, parser checks, and runtime results. Add biological, human, civilization, and source-attribution queries when their corresponding stages exist.

Engine changes are outside this step. A current reproducible limitation, if one appears, should be described separately from the intended domain structure.

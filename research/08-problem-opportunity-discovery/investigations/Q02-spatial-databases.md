# Q02 — Spatial databases

## Research objectives

Determine whether proximity queries, conversion between frames or synchronization dominate work when retrieving objects for a room.

## Research date

13 December 2026

## Search methodology

Public desk review. Compared the reported outcome with documentation and looked for successful alternatives. The searches below are reproducible starting points. No runtime tests or interviews were conducted.

- `site:gis.stackexchange.com PostGIS 3D query ST_3ddwithin 3D index wrong altitude coordinates meters`
- `site:postgis.net indexing 3D gist_geometry_ops_nd Z coordinates projection`
- `site:gis.stackexchange.com "meters" ST_3DDWithin degrees altitude Z coordinates PostGIS wrong results`
- `site:neo4j.com docs spatial point 3d distance cartesian same crs index graph`

## Current technology landscape

A scene graph answers which objects inherit a parent transform. A graph database can store links between assets, owners and rooms. Spatial predicates answer a different question, such as which objects lie within reach of a point.

## Existing infrastructure

PostGIS supports 3D distance and bounding filters (C24, RB02). Neo4j supports Cartesian 3D points and same-CRS distance (RB03). PostgreSQL row policies can scope access, with owner bypass an important caveat for tenant tests (C25).

## Developer workflow

For a room query, select tenant and map revision first. Compose parent transforms into one metric frame, then filter candidates and verify exact distance. Keep source coordinates, units, axis convention, transform revision and object ID so a migration can be checked. Recompute dependent positions when a parent changes.

## Documented developer problems

P021 · A particle query used a 3D bounding operator against an unsuitable index. Its author reported a full scan and hours to rebuild the index. The author confirmed the replacement worked on 4 June 2015 (RB01).

## Existing alternatives

Use PostGIS with n-D GiST for selective volume queries, or graph traversal with point predicates for relationship-heavy reads. For a small room, a direct scan of already authorized objects is a useful baseline.

## Recurring technical requirements

Separate candidate selection from exact inclusion. A 2D footprint can select the floor above. A shared numeric coordinate reference label alone cannot establish that two independently scanned rooms have a common origin.

## Root cause analysis

The observed failure was an operator mismatch. In contrast, stale materialized positions after a scene edit would be a synchronization error. Converting longitude, latitude and height as though all three were metres would be a modeling error. Neither latter error was established in RB01.

## Potential infrastructure opportunities

A frame and query-plan review could flag mixed units, missing map versions and mismatched operator classes before a migration. Its value depends on errors left after routine database review.

## Evidence and confidence

One independent developer confirmed the remedy. PostGIS documents the pairing. Confidence is high in capability and low in how often contemporary XR teams encounter this.

## Counterevidence

The native n-D index solved the only confirmed slow-query case here. The evidence gives no reason to build a database engine.

## Research limitations

No representative multi-tenant traces, conversion timings or schema migration costs were available. The particle workload is adjacent to room-scale AR.

## Relevant NexUP implications

Treat query costs and frame correctness as separate questions in Q03 and Q05. Check application roles during migration so privileged tests do not conceal tenant errors.

## Proposed future experiments

Later compare a two-floor scene before and after a parent edit. Record wrong-floor and cross-tenant inclusions, conversion time, query time, rows scanned and index maintenance time for direct scan and indexed variants. Drop the tooling hypothesis if standard plans and metadata checks suffice.

## Key findings

Existing engines cover demonstrated query needs. Which part dominates a real spatial workload remains unknown.

## References

- [RB01 · postgresql - Postgis query on 3D cube does not use index - Geographic Information Systems Stack Exchange](https://gis.stackexchange.com/questions/149744/postgis-query-on-3d-cube-does-not-use-index)
- [RB02 · 28. 3-D — Introduction to PostGIS](https://postgis.net/workshops/postgis-intro/3d.html)
- [RB03 · Spatial functions - Cypher Manual](https://neo4j.com/docs/cypher-manual/current/functions/spatial/)
- [C24 · ST_3DDWithin](https://www.postgis.net/docs/manual-3.3/ST_3DDWithin.html)
- [C25 · PostgreSQL: Documentation: 19: 5.10. Row Security Policies](https://www.postgresql.org/docs/current/ddl-rowsecurity.html)

[Discovery index](../README.md) · [Coverage and queries](../../03-datasets/research-coverage-matrix.csv)

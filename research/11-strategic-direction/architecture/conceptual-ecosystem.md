# How an independent application could use NexUP

A developer should be able to adopt one check locally. Optional later services have separate contracts and failure paths. This is a decision diagram, with no required service deployment.

    External applications       NexWorld         NexHousing
            |                      |                  |
            +---------- selected local or service interfaces --------+
                       |                                            |
            NexEngine observation or rule proposal          NexNodes authority
                       |                                  state / sync / compute
                       +---- optional authorized change ----------->|
                       |                                            |
         Host engine, OS, XR runtime, mobile or headset       DB / network / cloud
                       |                                            |
             Existing formats and standards             Identity and policy issuer

The first experiment would use only the left-hand observation path on the desktop. A future rule change must cross an independent permission check before shared publication. A later housing client can remain local with no dependency on a world account. Device pose stays on the host, with application-level references withheld when stale.

[Responsibility boundaries](component-boundaries.md) · [Proposed contracts](proposed-data-contracts.md)

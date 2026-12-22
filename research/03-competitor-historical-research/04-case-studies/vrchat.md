# VRChat — what follows a visitor home

**Tier 1 · VRChat Inc. · social worlds and avatar creation.** The useful technical precedent is a precise limit on what a world can remember about each visitor.

## A–D · From early VR gatherings to authoring

Kent Bye traces his conversations with the team back to 2014. His September 2019 interview with cofounders Jesse Joudrey and Graham Gaylor followed a reported US$10 million Series C. The founders were pursuing user-created avatars and worlds, with visual scripting intended to make interaction design accessible. Bye dates Udon's release to April 1, 2020. These are milestones in tooling, with no verified initial team budget, incorporation details or seed terms here. W19

The company subsequently announced availability on Android and iOS. Mobile entry broadens the possible audience for an event. Whether a specific avatar, gesture or venue interaction works on a phone requires its own compatibility test. W42

## E–F · A precise persistence boundary

Consider a returning visitor who has finished a tutorial and earned an in-world object. The creator can store player information on VRChat servers and restore it in a later session. The published limits are 100 KB of PlayerData and a separate 100 KB of PlayerObject data for each player within each world. Compression affects how much source data fits. W05

The key is the combination of player and world. Saving tutorial progress says little about a transaction involving two users or the ownership of an object across independently authored worlds. A creator moving to another host needs to reconstruct both the interactive behaviour and the state model. The evidence here supplies no portable transaction protocol.

## G–K · What a subscription can support

A VRChat executive reported more than 18,000 concurrent users on one weekend in the interview coverage. That is an anecdotal simultaneous count with no cohort or payment denominator. The Series C was financing. Neither signal measures recurring operating income. W19

VRChat's paid subscription beta explicitly targeted communities including performers, musicians and roleplayers. A performer could plausibly sell repeat access around an event series. The beta announcement alone cannot establish renewal, take-home income after costs, audience ownership or cancellation experience. W06

## L–M · Persistence is also a privacy decision

A remembered preference makes a return visit easier. A retained interaction history can expose sensitive behaviour. Test whether a visitor can inspect and clear old preferences after a creator leaves. The published storage quota and mobile announcement provide high confidence on interfaces and limited evidence on governance outcomes, device parity and cost.

## N · NexUP decision

In NexWorld, run a two-session workshop across desktop and phone. Give NexEngine authors a versioned progress record with an explicit reset. Keep the NexHousing host permission separate. Have NexNodes restore a compressed record after a failed update and after consent withdrawal. Measure resume success, failed resets and repeat attendance before funding cross-world state.

## Evidence

- [W19 · Voices of VR — #905: VRChat: Empowering the Creativity of User-Generated Virtual Worlds & Avatars - Voices of VR Podcast](https://voicesofvr.com/905-vrchat-empowering-the-creativity-of-user-generated-virtual-worlds-avatars/)
- [W42 · VRChat — VRChat is Now Available on iOS and Android! — VRChat](https://hello.vrchat.com/blog/vrchat-mobile-release)
- [W05 · VRChat — Persistence | VRChat Creation](https://creators.vrchat.com/worlds/udon/persistence/)
- [W06 · VRChat — Paid Subscriptions: Now in Open Beta! — VRChat](https://hello.vrchat.com/blog/paid-subscriptions-beta)

[Source metadata and verification limits](sources-worlds.csv)

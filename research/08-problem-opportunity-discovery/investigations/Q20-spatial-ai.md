# Q20 · Spatial AI

## Research date

13 December 2026 · P201

## Research objective

Who reviews uncertainty before a semantic label affects work?

## Key findings

One viewpoint comparison cannot distinguish preprocessing errors from model limitations.

## Technology landscape

A pixel class, mesh class, object score and language-model answer have different meanings. ARCore documents outdoor semantics. ARKit can return no classification. VSI-Bench evaluates reasoning on video and does not certify an agent for real-world actions. The forum case concerns mobile object detection alone.

## Existing infrastructure

RE14 and RE15 expose provider-specific semantics. RE21 concerns benchmark reasoning, while RE24 describes a mobile detector.

## Developer workflow

Capture authorized frames and poses with timestamps. Keep device, transform, class vocabulary and model version attached through preprocessing. Compare on-device inference with remote processing only after assessing latency, bandwidth and exposure. Fuse speech with scene context cautiously. Ask the user before acting on ambiguous references or stale object state.

## P201 · Object detection scores depend on viewpoint in one mobile test

The reporter measured mean phone scores of 0.6055 front and 0.2003 rear on Android. Scores are neither recall nor accuracy. The response proposes isolating preprocessing and testing held-out scenes. An action gated by a fixed cutoff may be missed. Severity judgment — moderate, task dependent.

## Root cause analysis

Unknown. View coverage, rotation, preprocessing or model sensitivity are competing explanations.

## Existing alternatives

Evaluate by view with reference inputs. Request user confirmation when uncertain. No fix verified. Lower thresholds can increase false positives.

## Recurring technical requirements

Bind predictions to a known pose, timestamp and calibration set before reusing them in a changed scene.

## Evidence and confidence

No independent reproduction on headsets. Scores might change with the image pipeline. Benchmark difficulty does not show that teams lack a model host or inference SDK. Medium case, low generalization. One independent public developer case counted for this record.

## Research limitations

Empirical studies and capability descriptions are recorded separately. Population incidence and financial impact unknown.

## Counterevidence

Existing model evaluation may isolate this case without XR-specific tooling.

## Potential infrastructure opportunity

Keep view and device strata in evaluation. Check held-out precision and recall by viewpoint.

## NexUP implications

Defer a general agent runtime.

## Proposed future experiment

A possible evaluation would compare fixed tensors with end-to-end capture across held-out viewpoints. Track error by view, abstentions and elapsed time separately. Do not pool cloud and local model variants.

## Search and selection

Retained public technical cases, provider boundaries and relevant comparative evidence. Excluded speculative harms and duplicate replies. Adjacent mobile and web evidence requires separate XR replication. No live testing.

- `site:openaccess.thecvf.com VSI-Bench spatial intelligence video spatial reasoning limitations`
- `site:developers.google.com ARCore scene semantics outdoor only confidence supported devices`
- `site:developer.apple.com ARKit mesh classification none surfaces semantics`
- `site:ai.google.dev edge mediapipe object detector model metadata input latency Android`

## References

- RE24 · [EfficientDet-Lite0: low “cell phone” detection confidence for rear-facing smartphones on Android - General Discussion - Google AI Developers Forum](https://discuss.ai.google.dev/t/efficientdet-lite0-low-cell-phone-detection-confidence-for-rear-facing-smartphones-on-android/198443)
- RE14 · [Understand the user's environment with the Scene Semantics API  |  ARCore  |  Google for Developers](https://developers.google.com/ar/develop/scene-semantics)
- RE15 · [classification | Apple Developer Documentation](https://developer.apple.com/documentation/arkit/armeshgeometry/classification)
- RE21 · [Thinking in Space: How Multimodal Large Language Models See, Remember, and Recall Spaces](https://openaccess.thecvf.com/content/CVPR2025/papers/Yang_Thinking_in_Space_How_Multimodal_Large_Language_Models_See_Remember_CVPR_2025_paper.pdf)

[Discovery index](../README.md) · [Verification register](../../03-datasets/source-verification-register.csv)

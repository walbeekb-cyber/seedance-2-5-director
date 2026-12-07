# Maintainer release checklist

1. Review the change diff and run all checks in INSTALL.md.
2. Run the manual agent evaluations described in tests/EVALUATION.md. Record client, model, date, outputs and failures. Do not claim unrun tests passed.
3. Verify current provider capabilities and tool pricing before any paid test; get approval for the test budget. Run optional integrations only with authorized assets.
4. Review the two generated ZIP manifests, checksum file, MIT notice, and content for secrets, unrelated personal information, and third-party rights.
5. Verify the Agensi ZIP contains only the intended runtime package; upload it via Creator Studio, select optional tools explicitly, check listing metadata, and wait for platform review. The platform scan is independent.
6. After release approval, merge reviewed changes, tag v3.0.0 and attach the generated ZIPs and checksum file to the GitHub release. Do not upload a source-tree ZIP with developer scripts to Agensi.
7. Test the live listing in Director Mode and, if enabled and separately authorized, Production Mode. Publish actual limitations and keep an earlier reviewed release available.

This is an independent EVRYNTH-maintained MIT skill. Do not replace the existing license or imply official vendor endorsement.

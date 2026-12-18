# Week 01: Data collection and alignment
Project: Intelligent Traffic Management, Vehicle Tracking and Accident Prediction System

## Acquisition status (from current local files)
- Video files found: 2; readable: 2.
- UCI historical volume: Present.
- Chicago incident records: Present.

## Metadata and data quality
See video_inventory.csv, table_inventory.csv and missing_values.csv for camera/source,
recording timestamps (unknown if not documented), FPS, duration, rows and label completeness.
For clips, frame-relative seconds are NOT real-world timestamps. Never infer a camera's
location or accident label from its name. UA-DETRAC boxes/IDs are not accident labels.

## Alignment conclusion
The video/XML pair may align by sequence ID and frame index after verification.
UCI observations align within the same sensor dataset. The three independent sources cannot
be fused into a real-world accident risk model without shared site/time and pre-event data.
See alignment.csv for the full matrix.

## Next steps
Acquire missing files; complete data/video_metadata.csv from source evidence and rerun.
Reserve separate complete sequences for development and held-out evaluation.
Use the historical volume data for chronological forecasting and crash labels for descriptive
incident analysis, not future accident prediction.

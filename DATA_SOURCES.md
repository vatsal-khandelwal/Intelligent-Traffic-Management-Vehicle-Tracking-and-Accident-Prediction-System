# Data sources and reuse

Acquired 17 December 2026, for an educational traffic analytics prototype.

## Historical traffic data (included)
John Hogue (2019), *Metro Interstate Traffic Volume* [Dataset], UCI Machine Learning Repository. DOI https://doi.org/10.24432/C5X60B.
Source: https://archive.ics.uci.edu/dataset/492/metro+interstate+traffic+volume
License: CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/).
The original compressed CSV is included unchanged; derived hourly counts and forecast outputs are transformed by this project's code.

## Incident records (included)
City of Chicago, *Traffic Crashes – Crashes*, Chicago Data Portal.
https://data.cityofchicago.org/Transportation/Traffic-Crashes-Crashes/85ca-t3if/about_data
A January 2018 subset of public records, selected through the Socrata CSV API. See download_csvs.py for exact columns, date filter, sort order and cap. Data are as reported and can be revised; no endorsement by the City is implied. See portal terms and notes before redistribution. Accident type, weather and lighting are report-time labels, not pre-incident prediction inputs.

## Demo video clips (included, adapted)
- `cologne_night.mp4`: Maximilian Schönherr, *Cars Passing by at Night*, Wikimedia Commons, https://commons.wikimedia.org/wiki/File:Cars_Passing_by_at_Night.webm
- `toronto_crossing.mp4`: Qviri, *Roncesvalles Ave crossing at Galley Ave, PXO Type A lights flashing, July 2026*, Wikimedia Commons, https://commons.wikimedia.org/wiki/File:Roncesvalles_Ave_crossing_at_Galley_Ave,_PXO_Type_A_lights_flashing,_July_2026.webm

Both originals are CC BY-SA 4.0, https://creativecommons.org/licenses/by-sa/4.0/.
Changes: reduced width to 960 pixels, transcoded to H.264 MP4, stripped audio. These adapted media files and annotated video derivatives must be attributed and shared under CC BY-SA 4.0. These are unlabelled development demo clips only, NOT evaluation or accident-label datasets. Dates/sites are from source pages, not estimated from content.

## Recommended evaluation benchmark (NOT included)
Wen, L., Du, D., Cai, Z., Lei, Z., Chang, M.-C., Qi, H., Lim, J., Yang, M.-H., & Lyu, S. (2020). UA-DETRAC: A New Benchmark and Protocol for Multi-Object Detection and Tracking. *Computer Vision and Image Understanding*, 193, 102907. https://doi.org/10.1016/j.cviu.2020.102907.
Author page: https://sites.google.com/view/daweidu/projects/ua-detrac
Get authorized images and matching XML yourself. Review source license/terms, especially for internship and redistribution. Select a few labeled sequences; do not publish the benchmark media without permission. The simplified evaluation program is not the official benchmark protocol.

## Model
YOLO11n pretrained COCO weights, loaded via Ultralytics, and ByteTrack.
https://docs.ultralytics.com/modes/track/
Ultralytics is available under AGPL-3.0 or an applicable commercial license; check terms before commercial use or distribution. This prototype is for controlled, non-operational research.

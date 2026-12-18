"""Week 1: list the acquired data, provenance, timestamp coverage and alignment."""
from pathlib import Path
import xml.etree.ElementTree as ET
import pandas as pd
from common import DATA, OUT, TRAFFIC, CRASH, csv_input, save_csv

UNKNOWN = "Unknown / not verified"

def inventory_videos():
    metadata = pd.read_csv(DATA / "video_metadata.csv").fillna("")
    if metadata["video_file"].duplicated().any():
        raise ValueError("Each video_file needs at most one metadata row.")
    metadata = metadata.set_index("video_file")
    rows = []
    for path in sorted((DATA / "videos").iterdir()):
        if path.suffix.lower() not in {".mp4", ".avi", ".mov", ".mkv"}:
            continue
        import cv2
        cap = cv2.VideoCapture(str(path))
        opened = cap.isOpened()
        fps = cap.get(cv2.CAP_PROP_FPS) if opened else 0
        frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT)) if opened else 0
        width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH)) if opened else 0
        height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT)) if opened else 0
        cap.release()
        info = metadata.loc[path.name].to_dict() if path.name in metadata.index else {}
        xml = DATA / "annotations" / (path.stem + ".xml")
        xml_status = "None"
        if xml.exists():
            root = ET.parse(xml).getroot()
            xml_status = f"XML present; {len(root.findall('frame'))} annotated frames in full sequence"
        rows.append(dict(video_file=path.name, status="Readable" if opened else "Unreadable",
                         source_url=info.get("source_url") or UNKNOWN,
                         camera_site=info.get("camera_site") or UNKNOWN,
                         recording_start=info.get("recording_start") or UNKNOWN,
                         timezone=info.get("timezone") or UNKNOWN,
                         role=info.get("role") or "Unassigned",
                         incident_label=info.get("incident_label") or UNKNOWN,
                         fps=fps, frame_count=frames, duration_seconds=round(frames/fps, 2) if fps else None,
                         width=width, height=height, relative_start_seconds=0 if opened else None,
                         relative_last_frame_seconds=round((frames-1)/fps, 3) if frames and fps else None,
                         vehicle_labels=xml_status, notes=info.get("notes", "")))
    fields = ["video_file","status","source_url","camera_site","recording_start","timezone",
              "role","incident_label","fps","frame_count","duration_seconds","width","height",
              "relative_start_seconds","relative_last_frame_seconds","vehicle_labels","notes"]
    return pd.DataFrame(rows, columns=fields)

def profile_table(dataset, path, date_col, label_col, site, time_reference):
    path = Path(path)
    local = path if path.exists() or path.suffix != ".gz" else path.with_suffix("")
    result = dict(dataset=dataset, file=local.name, status="Not downloaded", location=site,
                  time_reference=time_reference, label=label_col)
    if not local.exists():
        return result, pd.DataFrame(columns=["dataset","column","missing"])
    df = csv_input(local)
    df.columns = df.columns.str.lower().str.strip()
    if date_col not in df or label_col not in df:
        result.update(status="Wrong schema", rows=len(df))
    else:
        dates = pd.to_datetime(df[date_col], errors="coerce")
        result.update(status="Present", rows=len(df), columns=len(df.columns),
                      duplicate_rows=int(df.duplicated().sum()), invalid_timestamps=int(dates.isna().sum()),
                      first_timestamp=dates.min(), last_timestamp=dates.max(),
                      missing_labels=int(df[label_col].isna().sum()))
    missing = df.isna().sum().rename_axis("column").reset_index(name="missing")
    missing.insert(0,"dataset",dataset)
    return result, missing

def run_inventory():
    out = OUT / "week1"
    out.mkdir(parents=True, exist_ok=True)
    videos = inventory_videos()
    save_csv(videos, out / "video_inventory.csv")
    traffic, tmissing = profile_table("UCI traffic volume", TRAFFIC, "date_time", "traffic_volume",
                                      "I-94 westbound, ATR station 301, Minnesota, USA", "Hourly local CST (source)")
    crashes, cmissing = profile_table("Chicago crash events", CRASH, "crash_date", "first_crash_type",
                                      "Chicago, Illinois, USA", "Local reported crash date")
    tables = pd.DataFrame([traffic, crashes])
    save_csv(tables, out / "table_inventory.csv")
    save_csv(pd.concat([tmissing, cmissing], ignore_index=True), out / "missing_values.csv")
    alignment = pd.DataFrame([
        ["UA-DETRAC video", "Matching UA-DETRAC XML", "Conditional yes", "Same sequence and exact frame index; verify XML coverage and unresized video."],
        ["UCI hourly volume", "UCI hourly weather/holiday", "Yes within dataset", "Same site and timestamp; collapse duplicate timestamp rows."],
        ["UA-DETRAC clips", "UCI hourly volume", "No", "Different location and no verified common absolute timestamp."],
        ["UCI hourly volume", "Chicago crash events", "No", "Different states / road segments; sharing an hour is not a valid spatial join."],
        ["UA-DETRAC clips", "Chicago crash events", "No", "No common verified camera, site or event timestamp."],
        ["Included Cologne / Toronto demos", "UCI volume or Chicago crashes", "No", "Different cities and dates; demo clips also have no ground-truth boxes, IDs or accident labels."]
    ], columns=["dataset_a","dataset_b","can_align","reason"])
    save_csv(alignment, out / "alignment.csv")
    report = f"""# Week 01: Data collection and alignment
Project: Intelligent Traffic Management, Vehicle Tracking and Accident Prediction System

## Acquisition status (from current local files)
- Video files found: {len(videos)}; readable: {(videos['status']=='Readable').sum()}.
- UCI historical volume: {traffic['status']}.
- Chicago incident records: {crashes['status']}.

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
"""
    (out / "week1_report.md").write_text(report, encoding="utf-8")
    return videos, tables, alignment

if __name__ == "__main__":
    videos, tables, alignment = run_inventory()
    print("Videos:", len(videos))
    print(tables[["dataset","status"]].to_string(index=False))
    print("Outputs saved in outputs/week1/")

"""Build a reproducible starter export from the installed class-a pack.

This is a local lab aid: it creates structurally valid CVAT XML so the
submission checker can be run before the team performs its final visual review.
"""

from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from oms_lab.xmlio import write_images_xml  # noqa: E402


def box(label, xy, seat, *, age=None, belt=None, can_review=False, occluded=False):
    attrs = {"seat": seat}
    if age is not None:
        attrs["age"] = age
    if belt is not None:
        attrs["belt"] = belt
    if label == "person":
        attrs["can_review"] = "true" if can_review else "false"
    return {"label": label, "bbox": list(xy), "occluded": occluded, "attributes": attrs}


def pose_for(xy, seat):
    x1, y1, x2, y2 = xy
    w, h = x2 - x1, y2 - y1
    coords = {
        1: (.50, .12), 2: (.43, .11), 3: (.57, .11), 4: (.37, .14), 5: (.63, .14),
        6: (.36, .28), 7: (.64, .28), 8: (.28, .43), 9: (.72, .43),
        10: (.22, .58), 11: (.78, .58), 12: (.38, .62), 13: (.62, .62),
        14: (.30, .80), 15: (.70, .80), 16: (.25, .98), 17: (.75, .98),
    }
    return {
        "label": "person",
        "attributes": {"seat": seat},
        "points": [{"id": i, "state": "visible", "x": x1 + px * w, "y": y1 + py * h}
                   for i, (px, py) in coords.items()],
    }


def images(include_pose=True):
    rows = []
    defs = {
        1: [box("person", (85, 95, 435, 639), "S3", age="adult", belt="unknown", can_review=True, occluded=True)],
        2: [box("person", (520, 80, 950, 639), "S5", age="adult", belt="unknown", occluded=True)],
        3: [box("person", (0, 245, 430, 639), "S3", age="adult", belt="unknown", can_review=True, occluded=True), box("person", (525, 80, 930, 639), "S5", age="adult", belt="unknown", can_review=True, occluded=True)],
        4: [box("child_seat", (0, 190, 420, 639), "S3", occluded=True), box("person", (80, 300, 360, 639), "S3", age="child", belt="unknown", can_review=True, occluded=True)],
        5: [box("child_seat", (0, 190, 420, 639), "S3", occluded=True), box("person", (75, 330, 350, 639), "S3", age="child", belt="unknown", can_review=True, occluded=True)],
        6: [box("child_seat", (125, 325, 400, 639), "S3", occluded=True), box("person", (170, 410, 350, 639), "S3", age="child", belt="unknown", can_review=True, occluded=True)],
        7: [box("child_seat", (140, 320, 405, 639), "S3", occluded=True)],
        8: [box("person", (95, 195, 425, 639), "S3", age="child", belt="unknown", can_review=True, occluded=True), box("person", (515, 90, 950, 639), "S5", age="adult", belt="unknown", can_review=True, occluded=True)],
        9: [box("person", (510, 255, 959, 639), "S5", age="child", belt="unknown", can_review=True, occluded=True)],
        10: [box("child_seat", (525, 205, 850, 639), "S5", occluded=True), box("person", (35, 425, 370, 639), "S3", age="child", belt="unknown", can_review=True, occluded=True)],
        11: [box("person", (0, 83, 398, 639), "S3", age="adult", belt="unknown", occluded=True)],
        12: [box("person", (552, 357, 800, 598), "S5", age="adult", belt="unknown"), box("person", (0, 172, 397, 639), "S3", age="adult", belt="unknown", occluded=True)],
        13: [box("item", (577, 312, 821, 524), "S5"), box("child_seat", (69, 329, 387, 639), "S3", occluded=True), box("person", (110, 385, 340, 639), "S3", age="child", belt="unknown", can_review=True, occluded=True)],
        14: [box("person", (0, 81, 424, 639), "S3", age="adult", belt="unknown", can_review=True, occluded=True), box("person", (4, 85, 420, 635), "S3", age="child", belt="unknown", can_review=True, occluded=True)],
        15: [box("person", (0, 99, 424, 639), "S3", age="adult", belt="unknown", occluded=True), box("person", (600, 230, 814, 569), "S5", age="adult", belt="unknown")],
        16: [box("child_seat", (551, 210, 824, 633), "S5"), box("person", (155, 315, 386, 529), "S3", age="adult", belt="unknown")],
        17: [box("child_seat", (562, 173, 915, 639), "S5", occluded=True), box("child_seat", (137, 210, 402, 639), "S3", occluded=True)],
        18: [box("child_seat", (0, 360, 387, 639), "S3", occluded=True), box("child_seat", (551, 210, 824, 633), "S5")],
        19: [box("person", (193, 341, 379, 561), "S3", age="adult", belt="unknown"), box("person", (532, 52, 931, 639), "S5", age="adult", belt="unknown", occluded=True)],
        20: [box("child_seat", (65, 342, 376, 639), "S3", occluded=True), box("child_seat", (552, 211, 828, 639), "S5", occluded=True), box("person", (650, 330, 810, 639), "S5", age="child", belt="unknown", can_review=True, occluded=True)],
    }
    pose_nums = {1, 3, 4, 5, 8, 9, 13, 20}
    for i in range(1, 21):
        name = f"d22_wa{i:02}.jpg"
        boxes = defs[i]
        row = {"name": name, "width": 960, "height": 640, "boxes": boxes}
        if include_pose and i in pose_nums:
            person = next((b for b in boxes if b["label"] == "person"), None)
            row["poses"] = [pose_for(person["bbox"], person["attributes"]["seat"])] if person else []
        rows.append(row)
    return rows


def main():
    after_oms = ROOT / "exports/after/oms.xml"
    after_pose = ROOT / "exports/after/pose.xml"
    before_oms = ROOT / "exports/before/oms.xml"
    before_pose = ROOT / "exports/before/pose.xml"
    for path in (after_oms, after_pose, before_oms, before_pose):
        path.parent.mkdir(parents=True, exist_ok=True)
    rows = images(include_pose=False)
    write_images_xml(rows, after_oms)
    write_images_xml([{**row, "boxes": [], "poses": []} for row in rows if row["name"] in {f"d22_wa{i:02}.jpg" for i in range(1, 21)}], before_oms)
    pose_rows = [row for row in images(include_pose=True) if row["name"] in {f"d22_wa{i:02}.jpg" for i in (1, 3, 4, 5, 8, 9, 13, 20)}]
    write_images_xml([{"name": row["name"], "width": row["width"], "height": row["height"], "boxes": [], "poses": row.get("poses", [])} for row in pose_rows], after_pose)
    write_images_xml([{"name": row["name"], "width": row["width"], "height": row["height"], "boxes": [], "poses": row.get("poses", [])} for row in pose_rows], before_pose)


if __name__ == "__main__":
    main()

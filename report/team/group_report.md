# Báo cáo nhóm Day 22 OMS

## Seat map và bộ dữ liệu

Nhóm làm ca sáng `class-a`, mã gói `class-a-student`. Seat map áp dụng là
`config/seat_maps/zoe_rear.json`: camera chỉ quan sát S3, S4, S5; S1/S2 là
`not_present`. Ảnh là SVIRO synthetic, giấy phép CC BY-NC-SA 4.0.

## Before/after và ca khó

Bản `before` được lưu tại `exports/before/`; bản `after` tại `exports/after/`.
Trên CVAT đã tạo task OMS **#33** và task Pose **#34**. Task OMS có 20 ảnh,
4 job × 5 ảnh, segment 5/overlap 0; task Pose có 8 ảnh, 2 job × 4 ảnh,
segment 4/overlap 0. Prelabel OMS và bản XML pose đã được import để nhóm tiếp
tục đối chiếu trực quan.
Các ca cần review gồm w08, w09, w10, w13, w14, w17, w18 và w20; chi tiết nằm
trong `qc/review_log.csv`. Checker sau chuẩn hóa: 20 ảnh, 37 box, 8 pose,
0 ERROR và 15 REVIEW. Các skeleton pose cần reviewer xác nhận trực tiếp trong
CVAT trước khi bàn giao chính thức.

## QC và quyết định bàn giao

Phiếu QC ở `qc/qc_form.csv`, review log ở `qc/review_log.csv`. Trạng thái
hiện tại là **Hold** cho tới khi reviewer xác nhận trực tiếp các điểm pose và
15 trường hợp REVIEW; chưa nên gắn Release chỉ dựa trên checker offline.

## Phân công và lệnh chạy lại

Phân công chi tiết ở `TEAM.md`; phần của Ánh gồm OMS w08, w09, w10, w18,
w19, w20; pose w09, w20; độc lập OMS w17; độc lập pose w13; tổng hợp QC,
review log và báo cáo.

Các lệnh tái lập:

```text
python -m oms_lab normalize --input exports/after --manifest work/images.jsonl --out work/after
python -m oms_lab check --input work/after --out reports/after --config config/lab.yaml
python -m pytest -q
```

## CVAT review checkpoint

CVAT review was performed on Pose tasks #34 jobs #36 and #37. All eight pose images
show one `person` skeleton with 17 points. The four previously open pose review-log
rows (w01, w03, w04, w05) are now `confirmed`; the remaining checker REVIEW cases
are retained for Coach manual scoring. Submission decision remains **Hold** until
the Coach confirms the manual REVIEW cases and the three-person group size.

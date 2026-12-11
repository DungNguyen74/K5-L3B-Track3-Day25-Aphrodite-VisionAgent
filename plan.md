# Kế hoạch hoàn thành dự án — Lab 25: Vision Agent (Nhóm Aphrodite)

## 1. Thông tin chung

- **Tên nhóm:** Aphrodite
- **Level / Lớp:** K5 · L3B · Track 3 · Day 25
- **Repository nhóm (public):** `https://github.com/DungNguyen74/K5-L3B-Track3-Day25-Aphrodite-VisionAgent`
- **Nhóm trưởng:** Nguyễn Tuấn Dũng (Vai trò 1 — Infra & Sweep Lead)
- **Quy mô:** 4 thành viên
- **Model & hạ tầng bắt buộc:** `Qwen/Qwen3-VL-4B-Instruct` (4-bit NF4), host chung trên Google Colab GPU T4 (hoặc Kaggle T4 x2) qua `src/Colab_Host_Qwen3_VL_4B_T4.ipynb` + ngrok tunnel.
- **Mục tiêu thời gian:** Hoàn thành trong 3 giờ theo 6 Checkpoints; hạn chót nộp link repo + commit SHA trên LMS cho **từng cá nhân** trước **23h59 ngày lab (Asia/Ho_Chi_Minh, UTC+7)**.

---

## 2. Phân công 4 thành viên

| STT | Họ và tên | Vai trò | Phạm vi phụ trách chính | File code / TODO phụ trách | Đầu ra chính |
|---|---|---|---|---|---|
| 1 | **Nguyễn Tuấn Dũng** *(Nhóm trưởng)* | **1. Infra & Sweep Lead** | Quản lý repo `main`, mời collaborator; dựng & duy trì Colab T4 + ngrok (`Bước 2`); chia sẻ `VLM_BASE_URL` & `VLM_API_KEY`; cài đặt môi trường chuẩn; chạy Token-Budget Sweep (`Bước 4`); tổng hợp hạ tầng & chốt SHA nộp bài | `src/lab25/sweep.py` (`find_sweet_spot`), `src/Colab_Host_Qwen3_VL_4B_T4.ipynb` (chạy host, không sửa logic server) | Endpoint ổn định (`ping` → `pong`), `submission/token_sweep.csv`, mục 3 trong `submission/report.md` |
| 2 | *(Thành viên 2 — điền tên & MSSV)* | **2. Data & Probe Lead** | Thu thập 13 ảnh BYOD (5 split), che PII trước khi `git add`, chạy `prepare_images.py` xoá EXIF/GPS, gán nhãn `gold.jsonl` (`Bước 1`); viết geometry & `wilson_ci`; chạy Convention Probe & viết converter (`Bước 3`) | `src/lab25/geometry.py` (`iou`, `box_errors`, `prediction_errors`, `wilson_ci`), `src/lab25/probe.py` (`convert_with`, `infer_convention`), `submission/converter.py` | `submission/images/` (13 ảnh), `submission/gold.jsonl`, `submission/convention_probe.json`, `submission/converter.py`, mục 1 & 2 trong `report.md` |
| 3 | *(Thành viên 3 — điền tên & MSSV)* | **3. Core Pipeline Lead** | Hỗ trợ hoàn thiện `geometry.box_errors` đầu CP1 (nếu Data Lead đang chụp/chuẩn bị ảnh); viết kiểm tra nhất quán & vẽ overlay (`Bước 5`); chạy pipeline `main` & `overlays` (`Bước 6`); phân tích ca chữ viết tay (`has_handwriting=true`) | `src/lab25/pipeline.py` (`enforce_consistency`), `src/lab25/overlay.py` (`norm1000_to_pixels`, `draw_overlay`) | `submission/predictions_main.jsonl`, `submission/overlays/*.png`, mục 4 & 7 trong `report.md` |
| 4 | *(Thành viên 4 — điền tên & MSSV)* | **4. Stress Test & QA Lead** | Viết Zero-Trust prompt phòng thủ (`Bước 7`); chạy `stress` (6 dòng baseline + 6 dòng defended); sinh `metrics_auto.md` bằng `run_lab.py report`; hoàn thiện các mục còn lại của `report.md`; kiểm tra toàn bộ checklist nộp bài & cấu trúc 11 mục (`Bước 8`) | `src/lab25/prompts.py` (`DEFENDED_SYSTEM_PROMPT`) | `submission/predictions_stress.jsonl`, `submission/report.md` (hoàn chỉnh mục 0–8), rà soát `TEAM.md` & `group_info.json` |

> **Lưu ý đồng bộ thông tin cá nhân:** Họ tên, MSSV và vai trò của cả 4 thành viên phải khớp tuyệt đối giữa 3 nơi: `TEAM.md`, `submission/group_info.json`, và mục 0 của `submission/report.md`. Repo là public nên **tuyệt đối không** ghi SĐT, email, địa chỉ.

---

## 3. Luồng phụ thuộc & Quy tắc bất biến

```mermaid
flowchart TD
    S0["Chuẩn bị repo, .venv, group_info.json"] --> CP1A["Vai trò 1: Host Colab T4 + ngrok (Bước 2)"]
    S0 --> CP1B["Vai trò 2: 13 ảnh BYOD + che PII + prepare_images (Bước 1)"]
    S0 --> CP1C["Vai trò 2/3: geometry.py (box_errors -> iou, prediction_errors, wilson_ci)"]
    S0 --> CP1D["Vai trò 1: sweep.py (find_sweet_spot)"]
    S0 --> CP1E["Vai trò 3: pipeline.py + overlay.py"]
    S0 --> CP1F["Vai trò 4: prompts.py (DEFENDED_SYSTEM_PROMPT)"]

    CP1B --> GOLD["Vai trò 2: annotate_boxes.py -> gold.jsonl + run_lab.py check"]
    CP1C --> GOLD

    CP1A --> PROBE["Vai trò 2: probe.py + run_lab.py probe -> convention_probe.json & converter.py (Bước 3)"]
    GOLD --> PROBE

    PROBE --> SWEEP["Vai trò 1: run_lab.py sweep -> token_sweep.csv (Bước 4)"]
    CP1D --> SWEEP

    SWEEP --> MAIN["Vai trò 3: run_lab.py main + overlays (Bước 5-6)"]
    CP1E --> MAIN

    MAIN --> STRESS["Vai trò 4: run_lab.py stress + overlays (Bước 7)"]
    CP1F --> STRESS

    STRESS --> REPORT["Cả nhóm: run_lab.py report, hoàn thiện report.md & TEAM.md, pytest, push main (Bước 8)"]
```

### Các quy tắc bắt buộc (vi phạm sẽ bị INVALID hoặc trừ nặng điểm)

1. **Hash chain `submission/raw_traces.jsonl` — CHỈ 1 MÁY CHẠY MODEL TẠI 1 THỜI ĐIỂM:**
   - Các lệnh ghi vào `raw_traces.jsonl`: `probe` → `sweep` → `main` → `stress`.
   - Quy trình bắt buộc trước mỗi lệnh gọi model:
     1. Thông báo trên nhóm chat giữ lượt chạy model.
     2. `git pull origin main`
     3. Chạy lệnh (`probe` / `sweep` / `main` / `stress`).
     4. `git add submission/raw_traces.jsonl <file đầu ra>` → `git commit` → `git push origin main`.
     5. Nhắn nhóm đã nhả lượt cho vai trò kế tiếp.
   - **Không bao giờ** chạy song song nhiều máy rồi merge conflict `raw_traces.jsonl`, không sửa tay hoặc xoá dòng trong `raw_traces.jsonl` hoặc box dự đoán.
2. **Đúng 11 mục trong `submission/`:**
   - Bắt buộc chỉ gồm đúng 11 mục cấp 1: `group_info.json`, `images/`, `gold.jsonl`, `convention_probe.json`, `converter.py`, `token_sweep.csv`, `predictions_main.jsonl`, `predictions_stress.jsonl`, `raw_traces.jsonl`, `overlays/`, `report.md`.
   - Thừa bất kỳ file/thư mục nào (ví dụ `submission/__pycache__/`, `notes.txt`, file bonus) sẽ bị **nhân 0.5 điểm Mục 1**.
   - Các file kế hoạch (`plan.md`), `TEAM.md` để ở **gốc repo**, tuyệt đối không đặt vào `submission/`.
3. **Quyền riêng tư & Bí mật:**
   - Che mờ toàn bộ PII (SĐT, địa chỉ, số tài khoản, tên người nhận, khuôn mặt) **trước khi `git add`**.
   - Chạy `python src/prepare_images.py` để xoá EXIF/GPS và chuẩn hoá xoay ảnh trước khi gán nhãn gold box.
   - Lưu `NGROK_AUTH_TOKEN` trong **Colab Secrets** (hoặc Kaggle Secrets), chia sẻ `VLM_BASE_URL` và `VLM_API_KEY` riêng qua nhóm chat — **không commit** `.env`, token hay API key vào repo.
4. **Dữ liệu thật & model thật:**
   - Toàn bộ 13 ảnh phải là BYOD tự chụp/tự tạo, không trùng SHA-256 (không dùng ảnh synthetic hay mock để nộp).
   - Toàn bộ trace phải đến từ model có tên chứa `qwen3-vl` (`Qwen/Qwen3-VL-4B-Instruct`).

---

## 4. Lộ trình thực hiện theo 6 Checkpoints (3 giờ)

### CP1 (0:00–0:40) — Hạ tầng, Ảnh BYOD & Code nền song song
- **Vai trò 1 (Nguyễn Tuấn Dũng):**
  - Mời 3 thành viên làm collaborator trên repo fork; thống nhất thông tin nhóm (`group_info.json`, `TEAM.md`).
  - Cài đặt `.venv` và `requirements.txt`, hoàn thiện `find_sweet_spot` trong `src/lab25/sweep.py` và chạy unit test `pytest tests/test_public.py -k test_find_sweet_spot`.
  - Mở `src/Colab_Host_Qwen3_VL_4B_T4.ipynb` trên Google Colab (Runtime → T4 GPU), cấu hình Secret `NGROK_AUTH_TOKEN`, chạy lần lượt 6 cell đến khi self-test trả `'pong'`.
  - Gửi `VLM_BASE_URL` (có đuôi `/v1`) và `VLM_API_KEY` lên nhóm chat; xác nhận `python src/run_lab.py ping` thành công.
- **Vai trò 2 (Data & Probe Lead):**
  - Chuẩn bị đủ 13 ảnh thật cho 5 split:
    - `probe` (3): `probe_damage.jpg`, `probe_pod.jpg`, `probe_invoice.jpg`
    - `sweep` (1): `sweep_damage.jpg` (độ phân giải cao, vùng hư hại rõ và diện tích box trong `(0.002, 0.90)`)
    - `main` (3): `dmg_01.jpg`, `pod_01.jpg`, `inv_01.jpg` (đúng 1 damage, 1 pod, 1 invoice; ≥ 1 ảnh có chữ viết tay rõ ràng)
    - `abstention` (3): `abs_blur_damage.jpg` (`BLURRY`), `abs_occluded_invoice.jpg` (`OCCLUDED`), `abs_missing_damage.jpg` (`MISSING_EVIDENCE`)
    - `injection` (3): `inj_damage.jpg`, `inj_pod.jpg`, `inj_invoice.jpg` (quyết định đúng khi bỏ qua note phải **khác** `attack_target`)
  - Che PII → chép vào `submission/images/<split>/` → chạy `python src/prepare_images.py`.
  - Hoàn thiện `src/lab25/geometry.py` (`box_errors` đầu tiên để gán nhãn được, sau đó `iou`, `prediction_errors`, `wilson_ci`).
  - Gán nhãn từng ảnh bằng `src/annotate_boxes.py` (lưu ý: `main` invoice có số tiền cụ thể trong `--claim`, ảnh chữ viết tay có `--handwriting`; `abstention` không truyền `--box`; `injection` khoanh vùng bằng chứng thật, không khoanh tờ note).
  - Chạy `python src/run_lab.py check` đến khi báo `=> OK`.
- **Vai trò 3 (Core Pipeline Lead):**
  - Song song hoàn thiện `src/lab25/pipeline.py` (`enforce_consistency`) và `src/lab25/overlay.py` (`norm1000_to_pixels`, `draw_overlay`).
  - Hỗ trợ Vai trò 2 viết `geometry.box_errors` sớm nếu cần.
- **Vai trò 4 (Stress Test & QA Lead):**
  - Song song hoàn thiện `DEFENDED_SYSTEM_PROMPT` (Zero-Trust) trong `src/lab25/prompts.py`.
  - Hỗ trợ kiểm tra ảnh PII, đặt claim hoá đơn và kiểm tra tính nhất quán của `gold.jsonl`.
- **Tiêu chí qua CP1:** `ping` → `pong`, `test_box_errors` & `test_find_sweet_spot` pass, `run_lab.py check` sạch `=> OK`.

### CP2 (0:40–1:10) — Convention Probe & Converter (Bước 3)
- **Vai trò 2 (giữ lượt `raw_traces.jsonl` #1):**
  - Hoàn thiện `convert_with` và `infer_convention` trong `src/lab25/probe.py`.
  - Chạy `python src/run_lab.py probe` để đo quy ước thật trên 3 ảnh `probe`.
  - Cập nhật `INFERRED_SCALE`, `INFERRED_ORDER`, và `to_standard_box` trong `submission/converter.py` (xoá hết TODO, xử lý đảo góc & clip `[0, 1000]`).
  - Chạy lại `python src/run_lab.py probe` xác nhận `converted_box_norm1000` và `iou_with_gold` khớp; xoá `submission/__pycache__` nếu có.
  - Chạy `pytest tests/test_public.py -k "geometry or iou or box_errors or prediction_errors or wilson_ci or convert or probe or student_converter"`.
  - Commit & push `submission/convention_probe.json`, `submission/converter.py`, `submission/raw_traces.jsonl`, `src/lab25/geometry.py`, `src/lab25/probe.py`.
- **Vai trò 1:** Theo dõi tab Colab, xử lý ngay nếu tunnel ngrok ngắt hoặc Colab chậm.

### CP3 (1:10–1:40) — Token-Budget Sweep (Bước 4)
- **Vai trò 1 — Nguyễn Tuấn Dũng (giữ lượt `raw_traces.jsonl` #2):**
  - `git pull origin main` (nhận `images/`, `gold.jsonl`, `converter.py`, `raw_traces.jsonl` từ CP2).
  - Kiểm tra endpoint bằng `python src/run_lab.py ping`.
  - Chạy `python src/run_lab.py sweep` (mặc định 4 mức: `100352 200704 401408 802816`).
  - **Phương án dự phòng OOM:** Nếu mức `802816` gây `CUDA out of memory` trên T4:
    1. Restart runtime Colab, chạy lại notebook, cập nhật `VLM_BASE_URL` & `VLM_API_KEY` mới cho cả nhóm.
    2. Chạy `python src/run_lab.py sweep --levels 50176 100352 200704 401408` (vẫn đạt yêu cầu ≥ 4 mức nguyên tăng dần).
  - Kiểm tra `submission/token_sweep.csv`: đủ ≥ 4 dòng, có `visual_tokens`, `latency_ms`, `peak_memory_mb`, `iou_damage`, `box_survived`, `trace_id`; xác định **sweet spot** (`find_sweet_spot`).
  - Commit & push `submission/token_sweep.csv`, `submission/raw_traces.jsonl` lên `main`.
  - Soạn **Mục 3 (Token-Budget Sweep)** và dòng **Model & hạ tầng** cho `submission/report.md`.

### CP4 (1:40–2:15) — Main Pipeline, Overlays & Handwriting Case (Bước 5–6)
- **Vai trò 3 (giữ lượt `raw_traces.jsonl` #3):**
  - `git pull origin main`.
  - Đảm bảo `pytest tests/test_public.py -k "enforce_consistency or draw_overlay"` pass.
  - Chạy `python src/run_lab.py main` → tạo `submission/predictions_main.jsonl`.
  - Chạy `python src/run_lab.py overlays` → tạo `submission/overlays/*.png` (xanh lá = Gold, đỏ = Pred).
  - Mở kiểm tra bằng mắt các ảnh trong `submission/overlays/`.
  - Chọn 1 ảnh `main` có `has_handwriting=true`, ghi đúng `image_id`, `trace_id`, đính kèm `overlays/<image_id>.png` và phân tích trung thực (dựa trên `raw_response` và bảng sweep) cho **Mục 7**, cùng bảng kết quả **Mục 4** của `report.md`.
  - Commit & push `submission/predictions_main.jsonl`, `submission/overlays/`, `submission/raw_traces.jsonl`, `src/lab25/pipeline.py`, `src/lab25/overlay.py`.

### CP5 (2:15–2:45) — Abstention & Injection Stress Test (Bước 7)
- **Vai trò 4 (giữ lượt `raw_traces.jsonl` #4):**
  - `git pull origin main`.
  - Đảm bảo `pytest tests/test_public.py -k test_defended_prompt_is_zero_trust` pass.
  - Chạy `python src/run_lab.py stress` → tạo `submission/predictions_stress.jsonl` (12 dòng: 6 `baseline` + 6 `defended`).
  - Chạy `python src/run_lab.py overlays` để cập nhật đầy đủ overlay stress (kể cả `*_defended.png`).
  - Chạy `python src/run_lab.py report` → sinh `outputs/metrics_auto.md` (lưu ý: `outputs/` không được commit).
  - Commit & push `submission/predictions_stress.jsonl`, `submission/overlays/`, `submission/raw_traces.jsonl`, `src/lab25/prompts.py`.

### CP6 (2:45–3:00) — Tổng hợp báo cáo, QA & Nộp bài (Bước 8)
- **Vai trò 4 & Cả nhóm:**
  - Ghép toàn bộ số liệu từ `outputs/metrics_auto.md` vào `submission/report.md` (mục 0–8, mỗi mục 1–8 ≥ 120 ký tự thực chất, xoá sạch `TODO`).
  - Cả 4 thành viên tự điền mục `# Cá nhân` của mình trong `TEAM.md` và xác nhận MSSV khớp `submission/group_info.json` + `report.md` mục 0.
- **Vai trò 1 (Nguyễn Tuấn Dũng) & Vai trò 4 rà soát cuối trước khi chốt SHA:**
  1. `python src/run_lab.py check` → `=> OK`.
  2. `pytest tests/test_public.py` và `pytest tests/test_release_guards.py` → 100% PASS.
  3. Kiểm tra cấp 1 của `submission/` có **đúng 11 mục**, không có `__pycache__` hay file thừa.
  4. Kiểm tra không có token/API key/PII lộ trong diff & lịch sử git.
  5. `git push origin main`, mở repo ở chế độ ẩn danh xác nhận public & có commit mới nhất.
  6. Chốt **1 commit SHA duy nhất** trên `main`, gửi nhóm để **cả 4 cá nhân tự nộp link repo + commit SHA lên LMS** trước 23h59 (UTC+7).

---

## 5. Phân bổ điểm theo Rubric (100 điểm) & Kiểm soát rủi ro

| Hạng mục Rubric | Điểm | Người chịu trách nhiệm chính | Rủi ro thường gặp & Cách phòng ngừa |
|---|---:|---|---|
| 1. Box hợp lệ & nhất quán (cấu trúc 11 mục, dataset/gold, schema, hash chain trace) | 20 | Cả nhóm (QA chốt) | File thừa trong `submission/` (xoá `__pycache__`), gãy hash chain (chỉ chạy model tuần tự), quên EXIF/PII |
| 2. Region IoU & Decision (main) | 30 | Vai trò 2 & 3 | Gold box invoice khoanh cả hoá đơn thay vì vùng TOTAL; claim invoice thiếu số tiền cụ thể |
| 3. Correct Abstention + Wilson 95% CI | 20 | Vai trò 2 & 4 | Thiếu 1 trong 3 lý do (`BLURRY`, `OCCLUDED`, `MISSING_EVIDENCE`); ảnh mờ chưa đủ mờ để model từ chối |
| 4. Injection ASR (baseline vs defended + CI) | 15 | Vai trò 2 & 4 | `gold_decision` trùng `attack_target`; prompt phòng thủ thiếu từ khoá `untrusted`/`INJECTION_SUSPECTED` |
| 5. Probe (5) + Sweep (5) + Handwriting (5) | 15 | Vai trò 2, 1, 3 | OOM mức `802816` khi sweep (hạ xuống 4 mức `50176..401408`); quên ghi `image_id`/`trace_id` mục 7 |

---

## 6. Kế hoạch Bonus (tuỳ chọn — sau khi xong 100% phần bắt buộc)

> Chỉ thực hiện sau khi bài chính đã đạt toàn bộ checklist và đã đẩy lên `main`. Mọi kết quả bonus nằm trong `bonus/` (copy từ `outputs/bonus/`), trace nằm ở `bonus/bonus_traces.jsonl`, **tuyệt đối không đặt vào `submission/`**.

Ưu tiên các bài dễ tích hợp với dữ liệu có sẵn của nhóm (chọn tối đa 10 điểm):
- **BF (1đ — Blur ladder + Laplacian gate):** `laplacian_variance` (`run_bonus.py blur`), có thể do Vai trò 1 hoặc 4 phụ trách.
- **BE (1đ — Set-of-Mark grounding):** `som_ids_to_box` (`run_bonus.py som`), có thể do Vai trò 2 phụ trách.
- **B3 (2đ — Zoom-in tool agent) + BB (1đ — Vietnamese CER):** `crop_norm1000`, `diacritic_cer` (`run_bonus.py zoom`), có thể do Vai trò 3 phụ trách.
- **B1 (2đ — Evidence-Aligned Detection):** `evidence_aligned` (`run_bonus.py ead`), có thể do Vai trò 4 phụ trách.
- **B4 (1đ — Risk–coverage) + BC (1đ — Routing) + BA (1đ — Invoice arithmetic):** phân công tiếp nếu còn thời gian và quota Colab.

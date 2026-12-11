# TEAM — Lab 25 Vision Agent

- **Tên nhóm:** Aphrodite
- **Level/lớp:** L3B
- **Link repo nhóm:** https://github.com/DungNguyen74/K5-L3B-Track3-Day25-Aphrodite-VisionAgent

> Thông tin thành viên ở đây phải khớp `submission/group_info.json` và mục 0 của `submission/report.md` (họ tên, MSSV, vai trò).
> Repo là public: chỉ ghi họ tên và MSSV, **không** ghi số điện thoại, email, địa chỉ.

# Thành viên

| STT | Họ và tên | MSSV | Vai trò | Đóng góp chính |
|---|---|---|---|---|
| 1 | Nguyễn Tuấn Dũng | 2A202603859 | Infra & Sweep Lead | Nhóm trưởng; lập `plan.md`, quản lý repo; host Colab T4 + ngrok (Bước 2); cài `find_sweet_spot` & chạy Token-Budget Sweep (Bước 4) |
| 2 | Vũ Xuân Bách | 2A202603803 | Data & Probe Lead | Chuẩn bị 13 ảnh BYOD, che PII, gán nhãn `gold.jsonl` (Bước 1); hoàn thiện `src/lab25/geometry.py` (kể cả `wilson_ci`), `src/lab25/probe.py`; chạy Convention Probe & hoàn thiện `submission/converter.py` (Bước 3); mục 1–2 của `submission/report.md` |
| 3 | Đỗ Triệu Đức Phương | 2A202603843 | Core Pipeline Lead | Viết `enforce_consistency`, `norm1000_to_pixels` và `draw_overlay`; hỗ trợ kiểm tra box; phụ trách chạy `main`, tạo overlay và viết mục 4 (IoU/Decision), mục 7 (ca chữ viết tay) của báo cáo |
| 4 | Nguyễn Duy Mạnh | 2A202603806 | Stress Test & QA Lead | `DEFENDED_SYSTEM_PROMPT`, stress test (abstention + injection), tổng hợp `report.md` và rà soát QA |

Nhóm 3 người: xoá dòng 4 ở đây, trong `submission/group_info.json` và trong mục 0 của `submission/report.md`. Chia phần Stress Test & QA cho 3 người và ghi rõ trong cột đóng góp.

Data & Probe Lead viết `src/lab25/geometry.py` (kể cả `wilson_ci`) và Bước 3. Core Pipeline Lead viết `enforce_consistency`, chạy main/overlay, và soạn mục 7 (ca chữ viết tay) của report. Stress Test & QA Lead viết `DEFENDED_SYSTEM_PROMPT` và các mục còn lại của report.

# Cá nhân

INDIVIDUAL — mỗi thành viên tự khai đóng góp và điều đã học.

Mỗi thành viên sao chép mục mẫu bên dưới, đổi tiêu đề thành họ tên không dấu và MSSV của mình, rồi **tự** điền.

## NguyenTuanDung-2A202603859

- Vai trò: Nhóm trưởng — 1. Infra & Sweep Lead
- Phần đã làm (file / commit): Lập kế hoạch nhóm `plan.md` (`1ee0d89`), cài đặt `find_sweet_spot` trong `src/lab25/sweep.py` và khởi tạo metadata nhóm (`c66cf35`), thiết lập & vận hành host `Qwen/Qwen3-VL-4B-Instruct` 4-bit NF4 trên Google Colab T4 + ngrok (Bước 2), chạy Token-Budget Sweep tạo `submission/token_sweep.csv` + cập nhật `submission/raw_traces.jsonl` và viết mục 3 trong `submission/report.md` (`75aeabe`), rà soát cuối & chốt bản nộp CP6.
- Điều đã hiểu được: Cách triển khai và chia sẻ endpoint OpenAI-compatible của VLM trên Colab T4 qua ngrok với khóa hàng đợi GPU; quan hệ giữa `max_pixels`, `visual_tokens` (lưới 32×32 của Qwen3-VL), độ trễ và VRAM đỉnh; ý nghĩa của sweet spot (`max_pixels = 100352`, IoU = `0.5074`, trong khi `200704` đạt đỉnh IoU `0.6208`) và cách điều phối chạy tuần tự để giữ nguyên vẹn chuỗi hash `submission/raw_traces.jsonl`.
- Khó khăn và cách xử lý: Khi cell cấu hình trên Colab chạy lại, `VLM_API_KEY` thay đổi khiến thành viên chạy sau gặp lỗi xác thực; đã xử lý bằng cách khởi động lại tunnel, kiểm tra `run_lab.py ping`, cập nhật lại file thông tin endpoint chung trên Google Drive và phối hợp nhóm `git pull --rebase` theo lượt để không làm gãy chuỗi hash trace.

## VuXuanBach-2A202603803

- Vai trò: 2. Data & Probe Lead
- Phần đã làm (file / commit): `submission/images/` (7 ảnh `probe`/`sweep`/`main`), `submission/gold.jsonl`, `src/lab25/geometry.py`, `src/lab25/probe.py`, `submission/convention_probe.json`, `submission/converter.py`, mục 1–2 của `submission/report.md`
- Điều đã hiểu được: Cách chuẩn hóa ảnh (EXIF/PII) và gán gold box trước khi gọi model; vì sao phải đo thực tế quy ước tọa độ (`scale × order`) qua Convention Probe thay vì đoán; cách tính IoU, kiểm tra tính nhất quán prediction và khoảng tin cậy Wilson 95% cho mẫu nhỏ.
- Khó khăn và cách xử lý: Gặp conflict ở `TEAM.md` khi rebase từ nhóm và phải đồng bộ lượt ghi chuỗi hash `raw_traces.jsonl`; đã xử lý bằng cách gộp sạch thông tin các thành viên, tách bước đo tọa độ bằng lưới pixel để gold box chính xác (probe đạt `mean_iou = 0.8619`) và xóa `submission/__pycache__` trước khi push.

## DoTrieuDucPhuong-2A202603843

- Vai trò: 3. Core Pipeline Lead
- Phần đã làm (file / commit): `src/lab25/pipeline.py` (`enforce_consistency`), `src/lab25/overlay.py` (`norm1000_to_pixels`, `draw_overlay`), hỗ trợ kiểm tra `box_errors` và chạy thử luồng `main` → `overlays` với model giả. Commit `d4b43e5`.
- Điều đã hiểu được: Cách chuẩn hóa quyết định và chuyển sang `ABSTAIN` khi thiếu box hợp lệ, cách đổi tọa độ 0–1000 sang pixel để đối chiếu box dự đoán với gold, và vì sao cần đánh giá IoU riêng với độ chính xác quyết định.
- Khó khăn và cách xử lý: Gặp conflict ở `geometry.py` vì TV2 và TV3 cùng sửa `box_errors`. Khi rebase, giữ bản của TV2, áp dụng lại phần pipeline và overlay của TV3, rồi chạy lại 6 test liên quan.

## NguyenDuyManh-2A202603806

- Vai trò: 4. Stress Test & QA Lead
- Phần đã làm (file / commit): `src/lab25/prompts.py` (`DEFENDED_SYSTEM_PROMPT`), chuẩn bị 6 ảnh stress test (`abstention` và `injection`), chạy `run_lab.py stress`, `overlays`, `report` (`submission/predictions_stress.jsonl`), viết mục 5, 6, 8 của `submission/report.md`, code trước bonus B1 và BF (`src/lab25/bonus.py`), rà soát QA cấu trúc 11 mục trong `submission/`.
- Điều đã hiểu được: Phân biệt Decision Accuracy với Strict Joint Pass khi model ra đúng quyết định nhưng khoanh vùng bằng chứng quá rộng; cách ghép prompt Zero-Trust, bộ dò injection riêng và `enforce_consistency` để giảm ASR; cách đọc khoảng tin cậy Wilson 95% trên mẫu nhỏ (`N=3`) và giữ chuỗi hash `raw_traces.jsonl` khi chạy model theo lượt.
- Khó khăn và cách xử lý: Gặp lỗi build `matplotlib` và `openai` do `python` mặc định trỏ vào bản MSYS2, sau đó gặp lỗi 404/401 khi Colab khởi động lại đổi `VLM_API_KEY`. Đã xử lý bằng cách chuyển sang CPython 3.11 bản Windows để cài wheel `openai` và cập nhật key mới từ nhóm trưởng trước khi chạy `stress`.

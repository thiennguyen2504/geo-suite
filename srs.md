# GEO SUITE – BACKEND GEO/AEO — TÀI LIỆU ĐẶC TẢ YÊU CẦU PHẦN MỀM

**DTYC – VCCorp**
**Mã dự án:** (chưa có) | [Địa điểm], 10/2026
**Tài liệu Đặc tả yêu cầu phần mềm v1.0**

## BẢNG GHI NHẬN THAY ĐỔI

A – Tạo mới, M – Sửa đổi, D – Xóa bỏ

| Ngày | Vị trí | A/M/D | Nguồn gốc | Bản cũ | Mô tả thay đổi | Bản mới |
|---|---|---|---|---|---|---|
| 06/10/2026 | Toàn bộ | A | SRS_GEO — Tạo mới | | | V1.0 |

## TRANG KÝ

| Vai trò | Họ tên / Chức danh | Ngày |
|---|---|---|
| Người lập (Giải pháp) | [TBD] | [Ngày] |
| Người xem xét | [TBD] | [Ngày] |
| Người xem xét (Quản trị dự án) | [TBD] | [Ngày] |
| Người phê duyệt | [TBD] | [Ngày] |

## MỤC LỤC

- 1 GIỚI THIỆU CHUNG
  - 1.1 Mục đích tài liệu
  - 1.2 Phạm vi hệ thống
  - 1.3 Khái niệm, thuật ngữ
  - 1.4 Tài liệu tham khảo
  - 1.5 Mô tả tài liệu
- 2 MÔ TẢ TỔNG THỂ
  - 2.1 Mô hình tổng thể hệ thống
  - 2.2 Chức năng hệ thống
  - 2.3 Mô hình người dùng hệ thống
  - 2.4 Các ràng buộc, giả định và phụ thuộc
- 3 ĐẶC TẢ YÊU CẦU HỆ THỐNG
  - 3.1 Yêu cầu chức năng của phần mềm
    - 3.1.1 Phân hệ 1 – Fanout Query Generation
    - 3.1.2 Phân hệ 2 – GEO Content Evaluation
    - 3.1.3 Phân hệ 3 – Visibility Score / Citation Score
    - 3.1.4 Phân hệ 4 – GEO Brief Generation
  - 3.2 Yêu cầu giao diện bên ngoài
  - 3.3 Yêu cầu phi chức năng và yêu cầu khác
- 4 THÔNG TIN HỖ TRỢ
  - 4.1 Phân công thành viên
  - 4.2 Kế hoạch thực hiện 4 tuần
  - 4.3 Báo cáo tiến độ
  - 4.4 Sản phẩm bàn giao
  - 4.5 Phụ lục – Danh sách TBD / Open Questions

---

## 1 GIỚI THIỆU CHUNG

### 1.1 Mục đích tài liệu

Mô tả yêu cầu phần mềm của backend GEO/AEO (nội dung tiếng Việt) thuộc GEO Suite. Dành cho nhóm phát triển (hiểu yêu cầu để thiết kế) và nhóm kiểm thử (xây dựng test, system test).

### 1.2 Phạm vi hệ thống

**Trong phạm vi:**

- 4 module backend, mỗi module có API riêng; tích hợp LLM (khuyến nghị Gemini) cho Module 1, 2, 4; thu thập Gemini API model và Google AI Overview (Playwright) cho Module 3.
- Database PostgreSQL + Alembic; unit/integration/API test; logging, error handling, validation; tài liệu methodology.

**Ngoài phạm vi:**

- Frontend/UI; authentication/authorization phức tạp; triển khai production; đa ngôn ngữ ngoài tiếng Việt.

### 1.3 Khái niệm, thuật ngữ

| Thuật ngữ | Định nghĩa |
|---|---|
| GEO / AEO | Generative / Answer Engine Optimization – tối ưu nội dung để được AI trích dẫn, trả lời |
| LLM | Mô hình ngôn ngữ lớn |
| Fanout query | Truy vấn mở rộng sinh từ một chủ đề |
| Visibility / Citation Score | Điểm mức độ xuất hiện / được trích dẫn của brand trên nền tảng AI |
| AIO | Google AI Overview |
| GEO Brief | Dàn ý định hướng nội dung tối ưu GEO/AEO |
| TBD | Chưa xác định, xem Phụ lục (mục 4.5) |

### 1.4 Tài liệu tham khảo

SRS_GEO (bản gốc); mẫu DTYC v1.0; mẫu SRS IEEE; User Stories, Conventions, Methodology

### 1.5 Mô tả tài liệu

Tài liệu gồm bốn phần chính:

- **Phần 1 – Giới thiệu chung:** Trình bày mục đích, phạm vi, thuật ngữ và tài liệu tham khảo.
- **Phần 2 – Mô tả tổng thể:** Mô tả kiến trúc hệ thống, chức năng, người dùng, các ràng buộc, giả định và phụ thuộc.
- **Phần 3 – Đặc tả yêu cầu hệ thống:** Trình bày các yêu cầu chức năng, giao diện, phi chức năng và tiêu chí liên quan.
- **Phần 4 – Thông tin hỗ trợ:** Trình bày phân công thành viên, kế hoạch thực hiện, sản phẩm bàn giao và danh sách vấn đề chưa được xác định.

#### 1.5.1 Quy ước diễn đạt yêu cầu

Các từ khóa quy định mức độ bắt buộc của yêu cầu được hiểu như sau:

| Từ khóa | Ý nghĩa |
|---|---|
| PHẢI (MUST) | Yêu cầu bắt buộc. Hệ thống hoặc thành viên triển khai phải đáp ứng. |
| NÊN (SHOULD) | Yêu cầu được khuyến nghị thực hiện. Nếu không thực hiện, cần có lý do phù hợp. |
| CÓ THỂ (COULD) | Tính năng hoặc phương án tùy chọn, có thể triển khai khi phù hợp với phạm vi và nguồn lực dự án. |

#### 1.5.2 Quy ước mã yêu cầu

Mỗi yêu cầu được gán một mã định danh duy nhất để thuận tiện cho việc tham chiếu, kiểm thử và theo dõi tiến độ. Mã yêu cầu sử dụng tiền tố theo nhóm yêu cầu, kết hợp với số thứ tự hoặc mã phân loại tương ứng.

| Tiền tố | Nhóm yêu cầu |
|---|---|
| FR | Yêu cầu chức năng |
| LR | Quy tắc nghiệp vụ hoặc logic nghiệp vụ |
| PW | Yêu cầu liên quan đến prompt/workflow, nếu được sử dụng trong tài liệu |
| NFR | Yêu cầu phi chức năng |
| TR | Yêu cầu kiểm thử |
| GW | Quy tắc Git workflow |
| SYS-AC | Tiêu chí chấp nhận ở cấp hệ thống |

---

## 2 MÔ TẢ TỔNG THỂ

### 2.1 Mô hình tổng thể hệ thống

> **[Sơ đồ kiến trúc tổng thể – chuyển thể từ hình]**
>
> Luồng từ trên xuống:
>
> 1. **Ứng dụng khách – GEO Suite** → *Yêu cầu và phản hồi HTTP*
> 2. **GEO/AEO Backend**:
>    - **Tầng giao tiếp API — FastAPI**
>    - **Tầng ứng dụng — Điều phối các Use Case**
>    - **Tầng nghiệp vụ**: Module 1 — Sinh truy vấn mở rộng | Module 2 — Đánh giá nội dung GEO | Module 3 — Đo Visibility và Citation | Module 4 — Sinh bản định hướng GEO
>    - **Tầng truy cập dữ liệu và tích hợp**
> 3. Từ Tầng truy cập dữ liệu và tích hợp:
>    - → **PostgreSQL** (Schema quản lý bằng Alembic)
>    - → **Tầng dịch vụ hỗ trợ**: **Agent Service** (Điều phối tác vụ thu thập dữ liệu) → **Gemini API** và **Google AI Overview (Playwright)**

### 2.2 Chức năng hệ thống

- Module 1 – sinh fanout query từ prompt/topic.
- Module 2 – đánh giá bài viết theo tiêu chí GEO.
- Module 3 – đo visibility, citation (theo thứ hạng nguồn) và sentiment của thương hiệu trên Gemini và Google AI Overview, lưu lịch sử đo.
- Module 4 – sinh GEO Brief từ keyword/topic.

### 2.3 Mô hình người dùng hệ thống

Hệ thống ngoài: LLM provider, Gemini API, Google AI Overview.

- Tác nhân trực tiếp gọi hệ thống Backend là Client / GEO Suite thông qua chuẩn REST API (JSON); hệ thống chưa yêu cầu đăng nhập/phân quyền phức tạp.

Các Persona người dùng nghiệp vụ (tương tác qua GEO Suite theo User Stories):

- **Content Strategist / SEO Specialist:** Người lập kế hoạch nội dung, sử dụng Module 1 để mở rộng ý định tìm kiếm (Fanout) và Module 4 để sinh dàn ý (Brief).
- **Content Writer / Editor:** Người trực tiếp viết bài dựa trên Brief, tham chiếu lại câu hỏi đã sinh, và chuyển bài viết sang Module 2 để đánh giá chất lượng GEO.
- **Growth / Marketing Manager:** Người theo dõi hiệu quả hiển thị và trích dẫn thương hiệu (Module 3)
- **Đội ngũ vận hành hệ thống (Backend / DevOps):** Vận hành hạ tầng, theo dõi log và audit tính nhất quán của dữ liệu.

### 2.4 Các ràng buộc, giả định và phụ thuộc

- **Ràng buộc:** Python (FastAPI + Pydantic), PostgreSQL, Alembic, Git (feature branch + PR + review), Docker Compose; AIO PHẢI thu thập bằng Playwright.
- **Giả định:** LLM chính là Gemini nhưng đổi được qua config; chưa có authentication ở phiên bản này.
- **Phụ thuộc:** LLM, Gemini API, Google AI Overview (có thể đổi giao diện/chặn bot); lỗi một nguồn không được làm hỏng toàn luồng.

---

## 3 ĐẶC TẢ YÊU CẦU HỆ THỐNG

### 3.1 Yêu cầu chức năng chung của phần mềm

| Mã | Yêu cầu | Ưu tiên |
|---|---|---|
| FR-CMN-01 | Hệ thống PHẢI cung cấp REST API cho 4 phân hệ dưới tiền tố /api/v1; request và response dùng application/json; charset=utf-8 | Must |
| FR-CMN-02 | Hệ thống PHẢI kiểm tra mọi request theo bảng ràng buộc trường của endpoint trước khi gọi Agent, LLM, nguồn ngoài hoặc ghi CSDL | Must |
| FR-CMN-03 | Nếu request vi phạm ràng buộc, hệ thống PHẢI trả 422 VALIDATION_ERROR, liệt kê mọi trường vi phạm trong error.details, và KHÔNG ĐƯỢC tạo bản ghi. | Must |
| FR-CMN-04 | Output của LLM PHẢI được kiểm tra bằng schema (Pydantic) trước khi lưu hoặc trả về. Hệ thống KHÔNG ĐƯỢC trả văn bản thô khi endpoint quy định output có cấu trúc. | Must |
| FR-CMN-05 | Mọi lỗi PHẢI trả theo định dạng và bảng mã lỗi ở 3.3.1. | Must |
| FR-CMN-06 | Mỗi request POST đã qua bước kiểm tra PHẢI được lưu thành bản ghi có trạng thái, kể cả khi thất bại do nguồn ngoài; raw response đã nhận được PHẢI được lưu kèm. | Must |
| FR-CMN-07 | Mỗi phân hệ PHẢI có GET /{id} trả bản ghi đã lưu. id sai định dạng UUID trả 422; không tồn tại trả 404 NOT_FOUND. | Must |
| FR-CMN-08 | Bản ghi của phân hệ có gọi LLM PHẢI lưu model_used và prompt_version để truy vết kết quả. | Must |

#### Vòng đời trạng thái bản ghi

Mỗi request POST đã qua bước kiểm tra được ghi vào CSDL đúng một lần, sau khi đã xác định trạng thái cuối, nên bản ghi chỉ có ba trạng thái dưới đây. Phân hệ 3 dùng tên cột `collection_status`, các phân hệ còn lại dùng `status`.

| Trạng thái | Ý nghĩa | Phân hệ dùng |
|---|---|---|
| success | Hoàn thành đầy đủ theo quy tắc của phân hệ | Cả 4 |
| partial | Có kết quả dùng được nhưng chưa đủ: M1 còn 1-4 câu sau lượt sinh bù; M3 đúng một nguồn lỗi | M1, M3 |
| failed | Không có kết quả dùng được. Bản ghi vẫn giữ input, raw response và mã lỗi | Cả 4 |

#### Quy ước API chung

| Hạng mục | Quy ước |
|---|---|
| Khóa bản ghi | UUID v4 |
| Thời gian | ISO 8601 theo UTC, ví dụ 2026-10-25T09:15:00Z; cột CSDL kiểu timestamptz |
| Tên trường | snake_case |
| Trường tùy chọn | Không gửi thì lấy giá trị mặc định ghi trong bảng trường của endpoint |
| Chuỗi | Bỏ khoảng trắng hai đầu trước khi kiểm tra; độ dài đếm theo ký tự Unicode |
| X-Request-ID | Client CÓ THỂ gửi; không gửi thì hệ thống tự sinh; luôn trả lại trong header response và trong error.request_id |
| Phân trang | Endpoint trả danh sách dùng limit (mặc định 20, tối đa 100) và offset, kèm total |

---

### 3.1.1 Phân hệ 1 – Fanout Query Generation

**Chức năng:** Sinh fanout query

#### Thông tin chung

| | |
|---|---|
| Mô tả | Sinh tập câu hỏi/truy vấn mở rộng (fanout queries) từ prompt/topic bằng LLM. |
| Tác nhân | Client / GEO Suite |
| Điều kiện trước | Request JSON hợp lệ; LLM đã cấu hình. |
| Điều kiện sau | Kết quả lưu bảng fanout_generations, trả id + status. |
| Ngoại lệ | 422: VALIDATION_ERROR; 502: LLM_INVALID_OUTPUT; 503: LLM_RATE_LIMITED; 504: UPSTREAM_TIMEOUT. |

#### Giao diện

Không có UI; cung cấp qua REST API:

- `POST /api/v1/fanout/generate` – body `{ prompt, topic, optimize_prompt? }`
  - 200: object kết quả | 422: VALIDATION_ERROR (input sai ràng buộc) | 502: LLM_INVALID_OUTPUT hoặc UPSTREAM_ERROR | 503: LLM_RATE_LIMITED (hết quota) | 504: UPSTREAM_TIMEOUT (quá thời gian 12s, xem 3.3.1 & 3.3.2)
- `GET /api/v1/fanout/{id}` – trả kết quả đã lưu; 404 nếu không tồn tại

#### Đặc tả use case: Fanout Query Generation

- **Tên use case:** Gợi ý danh sách câu hỏi tìm kiếm mở rộng (Generate Fanout Queries)
- **Tác nhân chính (Actor):** Người dùng (Phía kiểm thử / Ứng dụng gọi dịch vụ)
- **Tác nhân phụ:** Dịch vụ Trí tuệ nhân tạo (Gemini LLM API)
- **Mô tả sơ lược:** Hệ thống tiếp nhận yêu cầu gồm chủ đề và câu lệnh chỉ dẫn, điều phối dịch vụ trí tuệ nhân tạo sinh chùm câu hỏi mở rộng đa khía cạnh, tự động khử trùng lặp ngữ nghĩa và lưu trữ kết quả.
- **Tiền điều kiện (Precondition):**
  - Phía gọi dịch vụ đã gửi thông tin yêu cầu hợp lệ vào hệ thống.
  - Dịch vụ AI và cơ sở dữ liệu đang kết nối sẵn sàng.
- **Hậu điều kiện (Postcondition):**
  - Danh sách các câu hỏi gợi ý đạt chuẩn được lưu trữ vào cơ sở dữ liệu kèm phiên bản chỉ thị và trạng thái xử lý; Hệ thống phản hồi dữ liệu hoàn chỉnh cho phía gọi dịch vụ.

**Luồng sự kiện chính (Basic flow)**

| Tác nhân (Actor) | Hệ thống (GEO Service) |
|---|---|
| 1. Người dùng gửi yêu cầu tạo danh sách câu hỏi mở rộng, cung cấp chủ đề nghiên cứu và câu lệnh chỉ dẫn ngữ cảnh. | |
| | 2. Hệ thống tiếp nhận và kiểm tra tính hợp lệ của thông tin, đảm bảo chủ đề rõ ràng, không để trống và có độ dài hợp lệ (từ 2 đến 200 ký tự); chỉ dẫn không vượt quá 2000 ký tự. |
| | 3. Hệ thống thiết lập câu lệnh định hướng theo phiên bản chuẩn và gửi tới dịch vụ AI để phân tích tâm lý tìm kiếm của độc giả xoay quanh chủ đề. |
| | 4. Dịch vụ AI phản hồi danh sách các câu hỏi tìm kiếm chi tiết. |
| | 5. Hệ thống tiếp nhận dữ liệu và thực hiện quy trình lọc trùng lặp tự động:<br>- Chuyển đổi câu hỏi thành vector ngữ nghĩa và tính ma trận tương đồng Cosine (ngưỡng 0.85).<br>- Loại bỏ các câu hỏi trùng lặp ý nghĩa mà cùng một câu trả lời có thể giải đáp trọn vẹn.<br>- Bảo toàn các câu hỏi nhắm tới những nhóm đối tượng và khía cạnh khác nhau. |
| | 6. Hệ thống kiểm tra số lượng câu hỏi đảm bảo nằm trong khoảng hợp lý (từ 5 đến 15 câu, khoảng mục tiêu 8 đến 12 câu) phân bổ vào 4 nhóm ý định tìm kiếm. |
| | 7. Hệ thống lưu kết quả hoàn chỉnh vào cơ sở dữ liệu với trạng thái thành công và phản hồi toàn bộ dữ liệu danh sách câu hỏi cho phía gọi dịch vụ. |

**Luồng sự kiện thay thế (Alternate flow)**

| Hệ thống (GEO Service) |
|---|
| 2.1 Nếu thông tin gửi lên bị thiếu hoặc không hợp lệ: Hệ thống từ chối xử lý và phản hồi thông báo chi tiết lỗi dữ liệu đầu vào. |
| 6.1 Nếu số lượng câu hỏi sau khi lọc ít hơn 5 câu: Hệ thống tự động kích hoạt 01 lượt sinh bổ sung từ AI. Trường hợp sau bổ sung vẫn chưa đạt số lượng tối thiểu, hệ thống lưu lại các câu hỏi hiện có, gán trạng thái hoàn thành một phần (partial) và gửi thông báo cảnh báo kèm kết quả. |

**Luồng sự kiện ngoại lệ (Exception Flow)**

| Hệ thống (GEO Service) |
|---|
| 3.a1 Nếu dịch vụ AI bị gián đoạn kết nối hoặc quá thời gian chờ (trên 12 giây): Hệ thống tự động thử lại 1 lần. Nếu vẫn không thành công, hệ thống ghi nhận sự cố, đánh dấu trạng thái thất bại và phản hồi thông báo lỗi quá thời gian xử lý. |
| 4.a1 Nếu nội dung AI trả về không đúng cấu trúc quy định: Hệ thống kích hoạt thử lại 1 lần; nếu vẫn lỗi, ghi nhận phản hồi thô vào nhật ký kiểm toán và phản hồi thông báo lỗi cấu trúc kết quả. |
| 7.a1 Nếu cơ sở dữ liệu bị mất kết nối trong lúc lưu trữ: Hệ thống tự động ghi nhật ký khẩn cấp để đảm bảo không thất thoát dữ liệu và phản hồi thông báo sự cố lưu trữ. |

> **[Sơ đồ hoạt động: Gợi ý danh sách câu hỏi mở rộng]**
>
> 1. Người dùng: Gửi yêu cầu tạo danh sách câu hỏi mở rộng.
> 2. Hệ thống: Tiếp nhận và kiểm tra tính hợp lệ của dữ liệu đầu vào. Dữ liệu đầu vào hợp lệ?
>    - Không hợp lệ → Phản hồi thông báo lỗi dữ liệu không hợp lệ → kết thúc.
>    - Hợp lệ → Thiết lập câu lệnh định hướng theo phiên bản chuẩn → Gửi yêu cầu sinh câu hỏi sang dịch vụ trí tuệ nhân tạo. Dịch vụ AI phản hồi thành công?
>      - Thành công → Trích xuất danh sách câu hỏi từ kết quả AI.
>      - Thất bại → Thực hiện gửi lại yêu cầu (thử lại tối đa 1 lần). Lần thử lại thành công?
>        - Thành công → Trích xuất danh sách câu hỏi từ kết quả AI.
>        - Thất bại → Ghi nhận nhật ký sự cố và lưu trạng thái thất bại → Phản hồi thông báo sự cố gián đoạn dịch vụ AI → kết thúc.
> 3. Có danh sách câu hỏi hợp lệ? (không có dữ liệu → kết thúc)
>    - Chuyển đổi các câu hỏi thành vector ngữ nghĩa → Tính toán ma trận tương đồng ngữ nghĩa giữa các câu hỏi → Loại bỏ các câu hỏi có ngữ nghĩa trùng lặp. Số lượng câu hỏi sau lọc < 5 câu?
>      - Sai → Lưu cơ sở dữ liệu với trạng thái 'success'.
>      - Đúng → Gửi yêu cầu dịch vụ AI sinh bổ sung câu hỏi. Sau khi bổ sung vẫn < 5 câu?
>        - Đúng → Lưu cơ sở dữ liệu với trạng thái 'partial'.
>        - Sai → Lưu cơ sở dữ liệu với trạng thái 'success'.
>    - Phản hồi dữ liệu danh sách câu hỏi hoàn chỉnh cho người dùng → kết thúc.

#### Đặc tả use case: Tra cứu kết quả theo ID

- **Tên use case:** Xem lại danh sách câu hỏi đã tạo (Get Fanout Query by ID)
- **Tác nhân chính (Actor):** Chuyên viên nội dung / Hệ thống ứng dụng (Client)
- **Tác nhân phụ:** Không có
- **Mô tả sơ lược:** Chức năng cho phép người dùng tra cứu và xem lại toàn bộ danh sách các câu hỏi tìm kiếm đã được tạo trong một phiên làm việc trước đó thông qua mã định danh.
- **Tiền điều kiện (Precondition):** Người dùng cung cấp mã định danh phiên làm việc hợp lệ.
- **Hậu điều kiện (Postcondition):** Hệ thống hiển thị chi tiết thông tin chủ đề và danh sách câu hỏi đã lưu.

**Luồng sự kiện chính (Basic flow)**

| Tác nhân (Actor) | Hệ thống (GEO Service) |
|---|---|
| 1. Người dùng chọn phiên làm việc cần xem hoặc cung cấp mã định danh của phiên. | |
| | 2. Hệ thống kiểm tra tính hợp lệ của mã định danh. |
| | 3. Hệ thống tìm kiếm dữ liệu tương ứng trong cơ sở dữ liệu. |
| | 4. Hệ thống tải lại toàn bộ thông tin phiên làm việc gồm chủ đề, chỉ dẫn và danh sách các câu hỏi chi tiết. |
| | 5. Hệ thống hiển thị dữ liệu đầy đủ cho người dùng. |

**Luồng sự kiện thay thế (Alternate flow):** (Không có luồng thay thế trong thao tác xem lại dữ liệu)

**Luồng sự kiện ngoại lệ (Exception Flow):**

| Hệ thống (GEO Service) |
|---|
| 2.a1 Nếu mã định danh sai quy cách: Hệ thống thông báo mã tra cứu không hợp lệ. |
| 3.a1 Nếu không tìm thấy dữ liệu tương ứng trong hệ thống: Hệ thống thông báo phiên làm việc không tồn tại hoặc đã bị xóa. |

> **[Sơ đồ hoạt động: Xem lại danh sách câu hỏi đã tạo]**
>
> Người dùng: Gửi yêu cầu tra cứu câu hỏi theo mã định danh → Hệ thống: Tiếp nhận và kiểm tra tính hợp lệ của mã định danh. Mã định danh đúng chuẩn?
> - Không hợp lệ → Phản hồi thông báo mã tra cứu không hợp lệ → kết thúc.
> - Hợp lệ → Truy vấn cơ sở dữ liệu theo mã định danh. Tìm thấy dữ liệu?
>   - Không tìm thấy → Phản hồi thông báo dữ liệu không tồn tại hoặc đã bị xóa.
>   - Tìm thấy → Tải lại thông tin chủ đề và danh sách câu hỏi chi tiết → Phản hồi dữ liệu kết quả tra cứu cho người dùng.

#### Ghi chú

**Input:** prompt (string, bắt buộc), topic (string, bắt buộc), optimize_prompt (string, tùy chọn).

**Output:** id (UUID), topic, fanout_queries (array of objects {query_id, query_text, intent_category, target_audience, aspect}), prompt_version, model_used, status (success/partial/failed), error_code, generated_at.

**Bảng fanout_generations:** id (UUID PK), prompt (text), topic (varchar), optimize_prompt (text, nullable), raw_llm_response (text, nullable), fanout_queries (jsonb), prompt_version (varchar), model_used (varchar), status (varchar), error_code (varchar, nullable), created_at (timestamp).

**Validation:** prompt/topic không rỗng, có giới hạn độ dài tối đa; số query trong khoảng min/max

- Ngưỡng độ dài trường đầu vào (Input Constraints):
  - topic: Bắt buộc không rỗng, độ dài từ 2 đến 200 ký tự (Đảm bảo là một thực thể hoặc cụm chủ đề có nghĩa, cấm khoảng trắng đơn thuần).
  - prompt: Bắt buộc không rỗng, độ dài từ 10 đến 2000 ký tự (Đảm bảo cung cấp đủ ngữ cảnh yêu cầu, không vượt quá giới hạn token đầu vào).
  - optimize_prompt: Trường tùy chọn, độ dài tối đa 2000 ký tự nếu có cung cấp.
- Ngưỡng số lượng câu hỏi sinh ra (Min/Max Query Thresholds):
  - Số lượng tối thiểu (Min): 5 câu hỏi (Nếu dưới 5 câu sẽ không đủ dữ liệu bao phủ các tầng Search Intent và không đủ dữ liệu để Module 4 dựng dàn ý).
  - Số lượng tối đa (Max): 15 câu hỏi (Nếu vượt quá 15 câu sẽ gây loãng chủ đề - Topic Drift, tốn chi phí token và làm dàn ý Brief bị vụn vặt).
  - Khoảng tối ưu mục tiêu (Target Range): 8 – 12 câu hỏi sau khi đã qua bước lọc trùng lặp.
- Quy tắc kiểm tra tính hợp lệ trước khi gọi AI (Pre-validation):
  - Nếu vi phạm bất kỳ ngưỡng nào ở trên (thiếu trường, chuỗi rỗng, vượt ký tự), hệ thống từ chối ngay lập tức và trả về mã lỗi HTTP 422 Unprocessable Entity kèm mô tả rõ ràng tên trường bị lỗi mà không tốn chi phí gọi LLM.

#### Quy tắc nghiệp vụ

- **BR-FAN-01 – Kiểm tra tính hợp lệ đầu vào:** Mọi dữ liệu đầu vào (topic, prompt, optimize prompt) bắt buộc phải được kiểm tra kiểu dữ liệu và giới hạn độ dài theo quy định tại mục Validation. Bất kỳ vi phạm nào đều bị hệ thống từ chối ngay lập tức với mã lỗi HTTP 422 trước khi gọi LLM.
- **BR-FAN-02 – Phân bổ nhóm ý định tìm kiếm:** Tập câu hỏi trả về sau khi lọc trùng phải nằm trong khoảng từ 5 đến 15 câu hỏi (khoảng mục tiêu: 8 đến 12 câu) và phân bổ cân đối vào 4 nhóm ý định: informational_definition, informational_statistic, comparative_alternative, operational_troubleshooting.
- **BR-FAN-03 – Thứ tự ưu tiên chỉ thị:** Thiết lập ma trận ưu tiên: Quy định an toàn hệ thống và JSON Schema > Chủ đề chính (topic) > Chỉ thị định hướng (optimize_prompt) > Yêu cầu chung (prompt). AI bắt buộc neo chặt vào topic, không bị chệch hướng và không làm sai lệch cấu trúc dữ liệu JSON trả về.
- **BR-FAN-04 – Cơ chế bù trừ và cắt tỉa câu hỏi:** Nếu sau lọc trùng còn dưới 5 câu (N < 5), hệ thống kích hoạt đúng 01 lượt sinh bù. Nếu vẫn thiếu, gán trạng thái status: 'partial' và trả về cảnh báo (khống chế timeout 25s). Nếu sau lọc vượt quá 15 câu, hệ thống tự động cắt tỉa về 12 câu đa dạng nhất.
- **BR-FAN-05 – Phân tách dữ liệu nội bộ và API công khai:** Phản hồi thô của AI (raw_llm_response) chỉ lưu trong cơ sở dữ liệu nội bộ phục vụ kiểm toán, tuyệt đối không trả về trong API công khai; CSDL lưu dạng JSONB, tự động dọn dẹp sau 30 ngày và lưu trữ lạnh sau 90 ngày.

#### Nghiệm thu

| Mã | Tiêu chí |
|---|---|
| AC-1.1 | Với đầu vào hợp lệ (topic, prompt), API trả HTTP 200 OK kèm danh sách câu hỏi khác rỗng, đúng cấu trúc schema và phân bổ đủ 4 nhóm ý định tìm kiếm. |
| AC-1.2 | topic hoặc prompt rỗng, thiếu hoặc vượt quá giới hạn độ dài trả về HTTP 422; dịch vụ AI bên ngoài không được gọi để tránh lãng phí chi phí. |
| AC-1.3 | Kết quả phiên sinh câu hỏi được lưu thành công vào CSDL và có thể truy vấn lại đầy đủ qua endpoint GET /api/v1/fanout/{id}. |
| AC-1.4 | Số lượng câu hỏi hợp lệ trả về nằm trong khoảng từ 5 đến 15 câu (mục tiêu 8–12 câu sau khi lọc trùng); trường hợp sinh bù không đủ vẫn trả về danh sách khả dụng kèm trạng thái partial. |
| AC-1.5 | Có bài kiểm thử tự động chứng minh sự ảnh hưởng của optimize_prompt: khi cung cấp optimize_prompt, kết quả câu hỏi trả về tập trung rõ rệt vào góc nhìn ngách được chỉ định so với khi không cung cấp. |
| AC-1.6 | Khi dịch vụ AI bên ngoài gặp sự cố hoặc timeout, hệ thống không bị crash đột ngột mà trả về mã lỗi HTTP 502 kèm thông báo lỗi có cấu trúc và ghi log đầy đủ; truy vấn với ID không tồn tại trả HTTP 404. |

**Tài liệu tham chiếu:** Cơ sở phân loại 4 nhóm ý định tìm kiếm, thuật toán lọc câu hỏi trùng lặp và phân tích đánh đổi (trade-off) được quy định chi tiết trong tài liệu Methodology.

---

### 3.1.2 Phân hệ 2 – GEO Content Evaluation

**Chức năng:** Đánh giá nội dung GEO

#### Thông tin chung

| | |
|---|---|
| Mô tả | Đánh giá bài viết theo bộ tiêu chí GEO bằng LLM (đóng vai trò Rule-Based Verifier và Semantic Extractor), kết hợp thuật toán tính điểm định lượng ở Backend để trả về overall_score, issues và đề xuất cải thiện. |
| Tác nhân | Client / GEO Suite |
| Điều kiện trước | Request JSON hợp lệ; content không rỗng và trong giới hạn độ dài cho phép; LLM đã cấu hình (JSON Mode / Schema Enforced). |
| Điều kiện sau | Kết quả (rule_results, scores, issues, suggestions) được lưu vào bảng geo_evaluations, trả id + overall_score + status. |
| Ngoại lệ | 422: VALIDATION_ERROR (content rỗng/ngắn/quá dài hoặc trường tùy chọn sai độ dài); 502: LLM_INVALID_OUTPUT hoặc UPSTREAM_ERROR; 503: LLM_RATE_LIMITED; 504: UPSTREAM_TIMEOUT (xem 3.3.1 & 3.3.2). |

#### Giao diện

Không có UI; cung cấp qua REST API:

- `POST /api/v1/geo-evaluation/evaluate` – body `{ content, topic?, keyword?, brand_entity? }`
  - 200 (luôn `status = success`) | 422: VALIDATION_ERROR | 500: INTERNAL_ERROR (lưu CSDL lỗi) | 502: LLM_INVALID_OUTPUT hoặc UPSTREAM_ERROR | 503: LLM_RATE_LIMITED (kèm `Retry-After`) | 504: UPSTREAM_TIMEOUT
- `GET /api/v1/geo-evaluation/{id}` – trả kết quả đã lưu, kể cả bản ghi `failed` (HTTP 200, `status = failed`, các trường điểm và danh sách là `null`); 404 nếu không có; 422 nếu id sai định dạng

#### Đặc tả use case: GEO Content Evaluation

- **Tên use case:** Đánh giá bài viết theo chuẩn GEO (Evaluate GEO Content)
- **Tác nhân chính (Actor):** Chuyên viên nội dung / Hệ thống ứng dụng (Client)
- **Tác nhân phụ:** Dịch vụ Trí tuệ nhân tạo (Gemini LLM API)
- **Mô tả sơ lược:** Chức năng cho phép người dùng gửi nội dung bài viết (kèm chủ đề, từ khóa, thương hiệu cần nhắm tới) để hệ thống tự động rà soát theo bộ quy tắc GEO, chấm điểm định lượng mức độ sẵn sàng được AI Search trích dẫn, đồng thời liệt kê các lỗi còn thiếu và đề xuất chỉnh sửa cụ thể.
- **Tiền điều kiện (Precondition):**
  - Request đánh giá đã được gửi đến hệ thống, tiếp nhận được các trường bắt buộc (content) và trường tùy chọn (topic, keyword, brand_entity).
  - Dịch vụ AI và cơ sở dữ liệu đang kết nối sẵn sàng.
- **Hậu điều kiện (Postcondition):** kết quả đánh giá (overall_score, criteria_scores, issues, suggestions) được lưu vào geo_evaluations với status = success, hệ thống trả HTTP 200 kèm id và các trường kết quả cho Client.

**Luồng sự kiện chính (Basic flow)**

| Tác nhân (Actor) | Hệ thống (GEO Service) |
|---|---|
| 1. Người dùng (qua Client) gửi nội dung bài viết, kèm chủ đề, từ khóa và thương hiệu cần nhắm tới (nếu có). | |
| | 2. Hệ thống kiểm tra dữ liệu đầu vào, đảm bảo content không để trống và trong giới hạn độ dài cho phép. |
| | 3. Hệ thống xác định bộ trọng số đánh giá phù hợp với lĩnh vực của bài viết (ví dụ: sản phẩm/thương mại điện tử, kỹ thuật/nghiên cứu, hoặc mặc định). |
| | 4. Hệ thống gửi nội dung sang dịch vụ AI để phân tích theo từng quy tắc GEO và trích xuất các đoạn bằng chứng liên quan. |
| | 5. Hệ thống nhận và kiểm tra kết quả AI trả về (đúng định dạng JSON theo schema quy định). |
| | 6. Hệ thống tính điểm, tổng hợp danh sách lỗi và đề xuất cải thiện. |
| | 7. Hệ thống lưu kết quả đánh giá vào cơ sở dữ liệu. |
| | 8. Hệ thống trả kết quả đánh giá cho Client, bao gồm mã định danh, điểm tổng thể, điểm theo từng tiêu chí, các vấn đề phát hiện được và đề xuất cải thiện. |

**Luồng sự kiện thay thế (Alternate flow)**

| Hệ thống (GEO Service) |
|---|
| 2.1 Nếu nội dung bị để trống hoặc vượt quá độ dài cho phép: Hệ thống phản hồi thông báo lỗi rõ ràng, không tự ý cắt bớt nội dung. |

**Luồng sự kiện ngoại lệ (Exception Flow)**

| Hệ thống (GEO Service) |
|---|
| 5.a1 Nếu dịch vụ AI bị gián đoạn kết nối, quá thời gian chờ, hoặc trả về kết quả sai cấu trúc (kể cả sai schema chi tiết do Backend kiểm tra): Backend tự thử lại tối đa 2 lần (tổng tối đa 3 lượt gọi; Agent được gọi với max_retries = 0 để không nhân đôi số lần thử) và không vượt ngân sách 90 s của request. Nếu sau các lần thử lại vẫn không nhận được kết quả hợp lệ, hệ thống dừng luồng chính tại đây, ghi nhận raw_llm_response (nếu có), đánh dấu status = failed và chuyển sang phản hồi lỗi (không tiếp tục sang bước tính điểm/lưu kết quả thành công). |
| 5.a3 Nếu dịch vụ AI báo hết quota hoặc 429 (LLM_RATE_LIMITED): hệ thống KHÔNG thử lại, lưu bản ghi status = failed với error_code = LLM_RATE_LIMITED và trả 503 kèm Retry-After. |
| 5.a4 Nếu hết ngân sách thời gian của request: dừng ngay, lưu bản ghi status = failed với error_code = UPSTREAM_TIMEOUT và trả 504. |
| 7.a1 Nếu cơ sở dữ liệu mất kết nối hoặc lưu thất bại tại Bước 7 (lưu kết quả thành công): hệ thống không trả HTTP 200, trả lỗi có cấu trúc cho Client. |
| 5.a2 Nếu LLM đã thất bại và DB cũng không khả dụng khi lưu bản ghi status = failed: hệ thống không đảm bảo lưu được raw_llm_response/trạng thái failed; chỉ ghi nhận lỗi ở mức log và trả lỗi có cấu trúc cho Client — không khẳng định bản ghi đã được lưu trong trường hợp này. |

**Activity flow:**

> **[Sơ đồ: Đánh giá nội dung GEO]**
>
> Client/Người dùng: Nhập nội dung bài viết và thông tin tùy chọn → Hệ thống: Tiếp nhận request → Kiểm tra dữ liệu đầu vào. Dữ liệu hợp lệ?
> - Sai → Trả lỗi 422 – Dữ liệu không hợp lệ → kết thúc.
> - Đúng → Gửi nội dung đến LLM. LLM trả kết quả hợp lệ?
>   - Sai → Thử lại theo cấu hình. Còn lượt thử lại? Có → gửi lại LLM; Không → Ghi nhận lỗi, trả 502/504 → kết thúc.
>   - Đúng → Tính điểm và tổng hợp issues / suggestions → Lưu kết quả vào CSDL. Lưu thành công?
>     - Không → Trả lỗi máy chủ, không trả kết quả thành công → kết thúc.
>     - Có → Trả HTTP 200 và kết quả đánh giá → kết thúc.

#### Đặc tả use case: Tra cứu kết quả đánh giá theo ID

- **Tên use case:** Xem lại kết quả đánh giá đã tạo (Get GEO Evaluation by ID)
- **Tác nhân chính (Actor):** Chuyên viên nội dung / Hệ thống ứng dụng (Client)
- **Tác nhân phụ:** Không có
- **Mô tả sơ lược:** Chức năng cho phép người dùng tra cứu và xem lại toàn bộ kết quả đánh giá GEO của một bài viết đã được đánh giá trước đó thông qua mã định danh.
- **Tiền điều kiện (Precondition):** Client gửi yêu cầu tra cứu kèm mã định danh hợp lệ
- **Hậu điều kiện (Postcondition):** Hệ thống hiển thị đầy đủ điểm số, danh sách lỗi và đề xuất cải thiện đã lưu.

**Luồng sự kiện chính (Basic flow)**

| Tác nhân (Actor) | Hệ thống (GEO Service) |
|---|---|
| 1. Client gửi yêu cầu tra cứu kèm mã định danh kết quả đánh giá. | |
| | 2. Hệ thống kiểm tra tính hợp lệ của mã định danh. |
| | 3. Hệ thống tìm kiếm dữ liệu tương ứng trong cơ sở dữ liệu. |
| | 4. Hệ thống tải lại toàn bộ kết quả đánh giá gồm điểm số, danh sách lỗi và đề xuất. |
| | 5. Hệ thống trả về kết quả đánh giá đã lưu cho Client, bao gồm điểm số, danh sách vấn đề và đề xuất cải thiện. |

**Luồng sự kiện thay thế (Alternate flow):** (Không có luồng thay thế trong thao tác xem lại dữ liệu)

**Luồng sự kiện ngoại lệ (Exception Flow):**

| Hệ thống (GEO Service) |
|---|
| 2.a1 Nếu mã định danh sai định dạng: Hệ thống trả mã lỗi 422 kèm thông báo mã tra cứu không hợp lệ. |
| 3.a1 Nếu mã định danh đúng định dạng nhưng không tìm thấy bản ghi tương ứng: Hệ thống trả mã lỗi 404 Not Found kèm thông báo không tìm thấy kết quả đánh giá tương ứng. |

> **[Sơ đồ: Tra cứu kết quả đánh giá theo ID]**
>
> Client/Người dùng: Nhập ID kết quả đánh giá → Hệ thống: Kiểm tra định dạng ID. ID đúng định dạng?
> - Sai → Trả lỗi 422 – ID không hợp lệ.
> - Đúng → Truy vấn CSDL theo ID. Tìm thấy bản ghi?
>   - Không → Trả lỗi 404 – Không tìm thấy kết quả.
>   - Có → Đọc kết quả đã lưu → Trả HTTP 200 và dữ liệu đánh giá.

#### Ghi chú

**Input:** content (string/HTML/Markdown, bắt buộc), topic, keyword (string hoặc array), brand_entity (đều tùy chọn).

**Output:** id, overall_score, criteria_scores, issues, suggestions, status (success/failed), error_code, evaluated_at, model_used. POST luôn trả `status = success` và `error_code = null` (thất bại trả lỗi HTTP theo 3.3.1, không trả 200 giả). GET bản ghi `failed` trả 200 với `status = failed`, `error_code` có giá trị, và `overall_score`, `criteria_scores`, `issues`, `suggestions` là `null`. `criteria_scores` có đúng 3 khóa `rule_score`, `density_score`, `semantic_score` (thang 0–100; `semantic_score` là `null` khi lớp Semantic bị loại, xem BR-GEO-06). `issues` là mảng `{rule_id, message, severity}`, `suggestions` là mảng `{rule_id, action}`. `evaluated_at` lấy từ `created_at`.

**Bảng geo_evaluations:** id (UUID PK), content, topic, keyword (jsonb), brand_entity, overall_score (numeric), criteria_scores, issues, suggestions (jsonb), model_used, status, raw_llm_response, prompt_version, error_code, created_at.

**Validation:** overall_score nằm trong thang điểm đã định nghĩa (0–100). Ràng buộc trường đầu vào (độ dài đếm theo ký tự Unicode, sau khi bỏ khoảng trắng hai đầu và chuẩn hóa NFC):

| Trường | Ràng buộc | Ghi chú |
|---|---|---|
| content | Bắt buộc; 200 đến 50.000 ký tự | Tính trên bản gốc (kể cả thẻ HTML/Markdown). Ngoài ra bản văn bản thuần sau khi tách thẻ PHẢI không rỗng. Vi phạm trả 422, KHÔNG cắt bớt. |
| topic | Tùy chọn; 2 đến 200 ký tự | Rỗng sau khi bỏ khoảng trắng thì coi như không gửi (`null`); khác rỗng nhưng sai độ dài thì 422. |
| keyword | Tùy chọn; chuỗi hoặc mảng chuỗi | Chuỗi được chuẩn hóa thành mảng một phần tử, KHÔNG tách theo dấu phẩy. Bỏ phần tử rỗng và trùng. Tối đa 10 phần tử, mỗi phần tử 2 đến 100 ký tự. Mảng rỗng hoặc toàn phần tử rỗng thì coi như không gửi. |
| brand_entity | Tùy chọn; 1 đến 100 ký tự | Rỗng sau khi bỏ khoảng trắng thì coi như không gửi. |

Các giá trị giới hạn là tham số cấu hình. Body tối đa 256 KB (NFR-SEC-02) nên một content 50.000 ký tự có dấu có thể bị trả 413 trước khi tới bước kiểm tra này nếu client escape Unicode.

#### Quy tắc nghiệp vụ

- **BR-GEO-01 – Kiểm tra đầu vào:** content là trường bắt buộc. Hệ thống phải kiểm tra kiểu dữ liệu và giới hạn độ dài trước khi gọi LLM. Đầu vào không hợp lệ phải bị từ chối với mã lỗi phù hợp.
- **BR-GEO-02 – Tính điểm:** Điểm tổng thể được tính từ ba thành phần: điểm tuân thủ quy tắc (rule_score), điểm mật độ bằng chứng (density_score) và điểm liên quan ngữ nghĩa (semantic_score). Các thành phần được chuẩn hóa về thang 0–100 trước khi áp dụng bộ trọng số của profile được chọn (Phụ lục M2, mục M2.4; bộ trọng số do nhóm đề xuất và PHẢI được người phê duyệt xác nhận [TBD-04]). Nếu một lớp không áp dụng được thì loại lớp đó và chuẩn hóa lại trọng số các lớp còn lại sao cho tổng bằng 1 (BR-GEO-06). overall_score phải nằm trong khoảng 0–100, làm tròn 2 chữ số thập phân một lần duy nhất trước khi lưu và trả về.
- **BR-GEO-03 – Tính nhất quán:** Các vấn đề và đề xuất cải thiện phải phù hợp với kết quả đánh giá và bộ tiêu chí GEO đã được xác định. Issues và suggestions chỉ được sinh từ các quy tắc có trạng thái Violated, bằng bảng thông điệp chuẩn hóa ở Backend (không do LLM tự viết); mỗi issue và suggestion mang `rule_id` của quy tắc tương ứng.
- **BR-GEO-04 – Phân biệt dữ liệu nội bộ và response:** Các dữ liệu trung gian phục vụ xử lý và kiểm toán, như kết quả xác minh từng quy tắc, phản hồi thô của AI và bộ trọng số được sử dụng, không được đưa vào response công khai của API. `error_code` KHÔNG thuộc nhóm này và được trả trong response (giống M1 và M4).
- **BR-GEO-05 – Backend là bên thẩm định cuối cùng:** LLM chỉ đề xuất. Backend (a) chỉ chấp nhận `evidence_span` có xuất hiện nguyên văn trong content (sau chuẩn hóa NFC và gộp khoảng trắng; không dùng khớp mờ), (b) tự xác định đoạn chứa span, (c) hạ quy tắc cần bằng chứng từ Followed xuống Violated nếu không có ít nhất một span hợp lệ, (d) tự quyết định câu hỏi hoặc quy tắc nào áp dụng hay N/A dựa trên input và profile, không do LLM quyết định.
- **BR-GEO-06 – Quy tắc không áp dụng (N/A) và chuẩn hóa lại trọng số:** Quy tắc N/A bị loại khỏi mẫu số của rule_score. Lớp Semantic bị loại khi không có câu hỏi Boolean nào áp dụng được (ví dụ không có cả topic, keyword lẫn brand_entity); khi đó semantic_score là `null` và overall_score = w1'·rule_score + w2'·density_score với w1' = w1/(w1+w2), w2' = w2/(w1+w2). Lớp Rule và lớp Density luôn áp dụng được.
- **BR-GEO-07 – Chọn weight profile tất định:** Profile (`ecommerce`, `technical`, `default`) được chọn bằng khớp từ khóa theo ranh giới từ (NFC, chữ thường) trên topic và keyword, không dùng LLM. Khi khớp nhiều profile thì ưu tiên theo thứ tự cấu hình (mặc định `ecommerce` rồi `technical`); không khớp hoặc thiếu cả topic lẫn keyword thì dùng `default`. Bộ từ khóa, trọng số và thứ tự ưu tiên là tham số cấu hình (NFR-MNT-02); tổng trọng số mỗi profile PHẢI bằng 1, nếu sai thì ứng dụng không khởi động.
- **BR-GEO-08 – Thông tin trong Output công khai:** `criteria_scores` chỉ gồm 3 điểm lớp; không trả điểm từng quy tắc. `issues` và `suggestions` chỉ gồm `rule_id`, thông điệp, mức độ (`severity`, lấy từ cấu hình của từng quy tắc).

#### Nghiệm thu

| Mã | Tiêu chí |
|---|---|
| AC-2.1 | Với đầu vào hợp lệ, API trả HTTP 200 OK và response đúng schema. |
| AC-2.2 | content rỗng, ngắn hơn 200 hoặc dài hơn 50.000 ký tự trả HTTP 422 (không cắt bớt); topic, keyword, brand_entity sai ràng buộc trả 422; dịch vụ AI không được gọi và không tạo bản ghi. |
| AC-2.3 | Kết quả đánh giá thành công được lưu và có thể truy vấn lại bằng ID. |
| AC-2.4 | Điểm tổng thể nằm trong khoảng 0–100. Chấm lặp lại N = 10 lần cùng một bài, độ lệch max − min của overall_score không vượt dung sai cấu hình (mục tiêu ban đầu 5 điểm trên thang 100; xác nhận ở Phase calibrate). Cần ghi nhận độ nhạy: một câu Boolean hoặc một quy tắc đổi trạng thái có thể làm overall_score lệch khoảng 5–10 điểm. Phép đo này chạy ngoài CI (TR-6). |
| AC-2.5 | Nếu AI tiếp tục lỗi hoặc trả kết quả không hợp lệ sau số lần thử lại đã quy định, hệ thống trả lỗi theo 3.3.1 (502 LLM_INVALID_OUTPUT hoặc UPSTREAM_ERROR; 503 LLM_RATE_LIMITED không thử lại; 504 UPSTREAM_TIMEOUT khi hết ngân sách), lưu bản ghi failed và không trả kết quả thành công giả. |
| AC-2.6 | Truy vấn bằng ID không tồn tại trả HTTP 404; ID sai định dạng trả HTTP 422. GET bản ghi failed trả 200 với status = failed, các trường điểm là null và không lộ rule_results, raw_llm_response, weight_profile_used. |
| AC-2.7 | Mock LLM trả "toàn bộ Followed" kèm span không có trong bài thì Backend hạ các quy tắc cần bằng chứng xuống Violated và overall_score phản ánh điều đó. Khả năng chống prompt injection của LLM thật được đo riêng, ngoài CI (TR-6). |

#### Phụ lục M2 – Quy tắc, công thức và trọng số (phiên bản 1)

**M2.1 Danh mục quy tắc.** Mỗi quy tắc có `rule_id`, loại kiểm tra, điều kiện áp dụng, và mức `severity`. Bảng thông điệp issue/suggestion tiếng Việt nằm trong cấu hình Backend. Danh mục là đề xuất ban đầu, được calibrate ở Phase cuối.

| rule_id | Kiểm tra bởi | Điều kiện Followed (mặc định) | Áp dụng | Cần span | severity |
|---|---|---|---|---|---|
| RULE_HEADING_STRUCTURE | Code (DOM) | Có ít nhất 2 thẻ H2/H3 (hoặc `##`, `###`) | Luôn | Không | medium |
| RULE_LIST_OR_TABLE | Code (DOM) | Có ít nhất 1 danh sách hoặc bảng | Luôn | Không | medium |
| RULE_FRESHNESS_TIMESTAMP | Code (regex) | Có ngày/tháng/năm hợp lệ | Luôn | Không | low |
| RULE_MIN_LENGTH | Code | Số âm tiết (tách theo khoảng trắng trên văn bản thuần) ≥ ngưỡng cấu hình (mặc định 650) | Luôn | Không | medium |
| RULE_STATISTICS_ADDITION | LLM | Có số liệu thống kê định lượng | Luôn | Có | high |
| RULE_CITE_SOURCES | LLM | Có trích dẫn nguồn uy tín | Luôn | Có | high |
| RULE_COMPARISON_CONTENT | LLM | Có nội dung so sánh đối chiếu | Luôn | Có | medium |
| RULE_EXPLICIT_PRICING_SPECS | LLM | Có giá niêm yết và thông số kỹ thuật | Chỉ khi profile = ecommerce | Có | high |
| RULE_NEUTRAL_TONE | LLM | Giọng văn trung lập, khách quan | Chỉ khi profile = technical | Không | low |

`rule_score = (số quy tắc Followed) / (tổng số quy tắc − số quy tắc N/A) × 100`.

**M2.2 Density (mật độ và vị trí bằng chứng).**
- Backend dùng văn bản thuần (đã tách thẻ HTML/Markdown, NFC, gộp khoảng trắng) và đưa chính bản này cho LLM. Văn bản thuần được tách thành các đoạn `p_0 … p_{N−1}`; tiêu đề không tính là đoạn; mỗi mục danh sách và mỗi hàng bảng là một đoạn.
- LLM trả danh sách chuỗi `evidence_spans` (trường riêng, độc lập với span của từng quy tắc) và KHÔNG trả vị trí. Backend giữ span nằm nguyên văn trong một đoạn; span không có trong bài hoặc trải qua nhiều đoạn bị loại. Mỗi đoạn chỉ tính tối đa 1 span.
- `D_raw = Σ_{p có span hợp lệ} exp(−α·p/N)`, `D_max = Σ_{p=0}^{N−1} exp(−α·p/N)`, `density_score = min(100, D_raw / (T·D_max) × 100)`, mặc định α = 1.0, T = 0.5 (cấu hình, calibrate sau). T là ngưỡng bão hòa tính trên khối lượng đã trọng số vị trí, không phải tỷ lệ số đoạn: bằng chứng ở nửa đầu bài dễ đạt 100 hơn nửa sau. Với N = 1, hệ số vị trí là 1.0.

**M2.3 Semantic (rubric Boolean).** LLM trả 4 giá trị Boolean; Backend quyết định câu nào áp dụng và tính điểm: `semantic_score = (số câu True) / (số câu áp dụng) × 100`.

| Câu hỏi | Áp dụng khi |
|---|---|
| is_topic_covered | có topic |
| is_keyword_naturally_integrated | có keyword (nếu nhiều từ khóa: True khi các từ khóa chính được dùng tự nhiên) |
| no_offtopic_content | có topic hoặc keyword |
| is_brand_context_valid | có brand_entity |

Không có câu nào áp dụng thì lớp Semantic bị loại (BR-GEO-06).

**M2.4 Weight profile mặc định (đề xuất, cần phê duyệt, TBD-04).**

| Profile | w1 (Rule) | w2 (Density) | w3 (Semantic) | Từ khóa nhận diện (mặc định, cấu hình được) |
|---|---|---|---|---|
| ecommerce | 0.4 | 0.4 | 0.2 | giá, so sánh, mua, đánh giá sản phẩm, thông số |
| technical | 0.5 | 0.3 | 0.2 | nghiên cứu, phân tích, báo cáo, thuật toán, tin tức |
| default | 0.4 | 0.3 | 0.3 | (không khớp hoặc thiếu topic và keyword) |

Lưu ý rủi ro đã biết: profile quyết định cả trọng số lẫn tập quy tắc áp dụng, nên cùng một bài gửi có và không có topic/keyword có thể được chấm với profile khác nhau.

**M2.5 Nhóm chuẩn hóa văn bản.** `content` là chuỗi, HTML hoặc Markdown. Backend tách hai bản: văn bản thuần (cho tách đoạn, đếm âm tiết, xác minh span, và gửi LLM) và cấu trúc DOM (cho quy tắc kiểm tra thẻ). Ngưỡng độ dài theo âm tiết là tham số cấu hình, calibrate trên bài mẫu tiếng Việt.

**M2.6 Chống thao túng.** Content được đặt trong `context` của lời gọi Agent, tách khỏi chỉ dẫn (NFR-LLM-07). Phạm vi bảo vệ của BR-GEO-05 chỉ áp dụng cho quy tắc cần span; quy tắc không cần span và các câu Semantic vẫn phụ thuộc LLM nên chỉ được giảm thiểu rủi ro chứ không loại bỏ.

**Tài liệu tham chiếu:** Phụ lục M2 ở trên là nguồn chuẩn cho danh mục quy tắc, công thức và trọng số của M2; Methodology (mục 3) trình bày cơ sở và lý do lựa chọn.

---

### 3.1.3 Phân hệ 3 – Visibility Score / Citation Score

**Chức năng:** Đo Visibility / Citation Score

#### Thông tin chung

| | |
|---|---|
| Mô tả | Đo mức độ thương hiệu được nhắc tới (visibility) và website thương hiệu được trích dẫn (citation) trong câu trả lời của Gemini và AIO cho một prompt; có thể kèm sắc thái (sentiment); lưu lịch sử đo. Mỗi lần đo luôn tính đủ 4 điểm; metric_type và with_sentiment chỉ chọn điểm nào được trả làm aggregated_score |
| Tác nhân chính | Client / GEO Suite, thay mặt Growth/Marketing Manager và SEO Specialist |
| Tác nhân phụ | Gemini API (bật Grounding with Google Search); Google Search qua Playwright; Agent service (LLM chấm Sentiment) |
| Điều kiện trước | Request hợp lệ; Gemini API Key, Playwright và Agent service đã cấu hình |
| Điều kiện sau | Có một bản ghi trong score_measurements với collection_status là success, partial hoặc failed, kèm raw response của từng nguồn |
| Ngoại lệ | 422 request sai; 207 đúng một nguồn lỗi; 502 cả hai nguồn lỗi; 404 không tìm thấy id |

#### Giao diện

Không có UI; cung cấp qua REST API:

| Method | Path | Mục đích | Mã trả về |
|---|---|---|---|
| POST | /api/v1/visibility-score/measure | Thực hiện một lần đo | 200, 207, 422, 502 |
| GET | /api/v1/visibility-score/{id} | Xem chi tiết một lần đo | 200, 404, 422 |
| GET | /api/v1/visibility-score/history | Xem lịch sử đo theo thương hiệu và thời gian | 200, 422 |

**Input của POST /measure**

| Trường | Kiểu | Bắt buộc | Ràng buộc | Mặc định |
|---|---|---|---|---|
| prompt | string | Có | 5-1000 ký tự | - |
| brand_entity | string | Có | 1-100 ký tự | - |
| metric_type | enum | Có | visibility hoặc citation | - |
| aliases | array[string] | Không | Tối đa 10 tên gọi khác (ví dụ VCB cho Vietcombank), mỗi tên 1–100 ký tự | [] |
| brand_domains | array[string] | Không | Tối đa 10 tên miền; bắt buộc có ít nhất 1 khi metric_type = citation | [] |
| with_sentiment | boolean | Không | - | true |

Ví dụ request:

```json
{
  "prompt": "Nên mở tài khoản ngân hàng nào cho sinh viên?",
  "brand_entity": "Vietcombank",
  "metric_type": "citation",
  "aliases": ["VCB"],
  "brand_domains": ["vietcombank.com.vn"],
  "with_sentiment": true
}
```

**Output**

| Trường | Kiểu | Ý nghĩa |
|---|---|---|
| id | uuid | Mã lần đo |
| prompt, brand_entity, metric_type, with_sentiment | như request | Giá trị đã dùng |
| aggregated_score | number hoặc null | Một trong 4 điểm của aggregated_scores, chọn theo bảng chế độ đo (BR-M3-03) |
| aggregated_scores | object | Đủ 4 điểm gộp: visibility, visibility_sentiment, citation, citation_sentiment |
| sentiment_applied | boolean | false khi không chấm sentiment hoặc Agent không phản hồi |
| sources_included | array | Các nguồn có điểm: gemini, aio |
| collection_status | enum | success, failed, partial |
| gemini_result, aio_result | object | Trạng thái và điểm của từng nguồn |
| model_used, scoring_version | string | Model Gemini thực tế và phiên bản cách tính điểm |
| measured_at | datetime | Thời điểm đo (UTC) |

GET /{id} trả các trường trên, thêm `gemini_raw_response` và `aio_raw_html` để kiểm tra lại (US-3.5).

#### Đặc tả use case: Đo điểm cho một prompt (UC-M3-01)

**Truy vết:** US-3.1, US-3.2, US-3.4, US-3.5.

**Luồng chính:**

1. Client gửi POST /measure với prompt, brand_entity, metric_type và các trường tùy chọn.
2. Hệ thống kiểm tra request theo bảng Input (FR-CMN-02).
3. Hệ thống thu thập hai nguồn song song và độc lập: Gemini 3 lần, AIO 1 lần (BR-M3-01).
4. Hệ thống xác định trạng thái AIO (BR-M3-02).
5. Hệ thống phát hiện thương hiệu được nhắc và được trích dẫn trong từng câu trả lời
6. Nếu with_sentiment = true, hệ thống gửi các đoạn văn nhắc thương hiệu sang Agent service để chấm sắc thái.
7. Hệ thống tính điểm từng nguồn, gộp hai nguồn và chọn aggregated_score (BR-M3-03, BR-M3-04).
8. Hệ thống xác định collection_status (BR-M3-05), rồi ghi một bản ghi vào score_measurements gồm điểm, chi tiết và raw response của cả hai nguồn.
9. Hệ thống trả 200 nếu success hoặc 207 nếu partial, kèm kết quả.

**Luồng thay thế:**

- **A1 (bước 4)** Trang tải bình thường nhưng không có khối AIO: AIO không có điểm và không nằm trong sources_included; collection_status vẫn là success.
- **A2 (bước 6)** with_sentiment = false: không gọi Agent; các điểm có sentiment là null; sentiment_applied = false.

**Luồng ngoại lệ:**

- **E1 (bước 2)** Request sai: trả 422 VALIDATION_ERROR, không tạo bản ghi.
- **E2 (bước 3)** Gặp CAPTCHA hoặc trang xin đồng ý cookie: AIO là blocked hoặc consent; hệ thống lưu snapshot trang và KHÔNG ĐƯỢC tìm cách vượt CAPTCHA.
- **E3 (bước 3)** Đúng một nguồn lỗi: tiếp tục với nguồn còn lại; collection_status = partial; trả 207.
- **E4 (bước 3)** Cả hai nguồn lỗi: vẫn ghi bản ghi với collection_status = failed, kèm lỗi của từng nguồn; trả 502 UPSTREAM_ERROR.
- **E5 (bước 6)** Agent không phản hồi: các điểm có sentiment là null, aggregated_score dùng điểm không sentiment, sentiment_applied = false; collection_status không đổi.
- **E6 (bước 8)** CSDL lỗi khi ghi: trả 500 INTERNAL_ERROR và ghi log kèm request_id; lần đo này không được lưu.

**Activity diagram**

> **[Sơ đồ hoạt động – UC-M3-01]**
>
> Client: Gửi POST /visibility-score/measure → Hệ thống: Kiểm tra request. Hợp lệ?
> - Không → Trả 422 VALIDATION_ERROR → kết thúc.
> - Có → (song song, fork) **Gọi Gemini 3 lần (grounding)** || **Mở Google Search bằng Playwright → Xác định trạng thái AIO** (join) → Detect mention và citation → with_sentiment?
>   - true → Agent chấm sentiment.
>   - false → bỏ qua.
> → Tính điểm từng nguồn, gộp, chọn aggregated_score → Xác định collection_status → Ghi bản ghi một lần (điểm, detail, raw) → collection_status?
>   - success → Trả 200
>   - partial → Trả 207
>   - failed → Trả 502 UPSTREAM_ERROR
> → kết thúc.

#### Đặc tả use case: Xem một lần đo theo id (UC-M3-02)

1. Client gửi GET /visibility-score/{id}.
2. Hệ thống kiểm tra id đúng định dạng UUID; sai thì trả 422.
3. Hệ thống tìm bản ghi; không có thì trả 404 NOT_FOUND.
4. Hệ thống trả 200 với các trường Output, thêm raw response của hai nguồn.

**Activity diagram**

> **[Sơ đồ: Xem một lần đo theo id]**
>
> Client: Gửi GET /visibility-score/{id} → Hệ thống: Kiểm tra định dạng id. id đúng định dạng UUID?
> - Không → Trả 422 VALIDATION_ERROR → kết thúc.
> - Có → Truy vấn CSDL theo id. Tìm thấy bản ghi?
>   - Không → Trả 404 NOT_FOUND → kết thúc.
>   - Có → Đọc kết quả và raw của hai nguồn → Trả 200 kèm kết quả → kết thúc.

#### Đặc tả use case: Xem lịch sử đo (UC-M3-03)

GET /visibility-score/history trả các lần đo của một thương hiệu, sắp xếp theo measured_at tăng dần.

| Tham số | Bắt buộc | Ràng buộc |
|---|---|---|
| brand_entity | Có | So khớp sau chuẩn hóa (NFC, chữ thường) |
| from, to | Không | ISO 8601; from > to thì trả 422 |
| prompt, metric_type, with_sentiment, scoring_version | Không | Lọc thêm |
| limit, offset | Không | Theo quy ước phân trang ở 3.1 |

Response gồm items và total. Mỗi item có id, prompt, metric_type, with_sentiment, aggregated_score, aggregated_scores, collection_status, measured_at. Không có bản ghi nào thì trả 200 với items rỗng.

**Activity diagram**

> **[Sơ đồ: Xem lịch sử đo]**
>
> Client: Gửi GET /visibility-score/history (brand_entity, from, to, bộ lọc) → Hệ thống: Kiểm tra tham số. Tham số hợp lệ?
> - Không → Trả 422 VALIDATION_ERROR (ghi chú: Thiếu brand_entity, sai định dạng ngày hoặc from > to) → kết thúc.
> - Có → Truy vấn các lần đo theo brand_entity, khoảng thời gian và bộ lọc → Sắp xếp theo measured_at tăng dần, áp dụng limit và offset → Trả 200 với items và total (items rỗng nếu không có bản ghi) → kết thúc.

#### Quy tắc nghiệp vụ

| Mã | Quy tắc |
|---|---|
| BR-M3-01 | Mỗi lần đo gọi Gemini 3 lần có bật Grounding with Google Search, và lấy AIO 1 lần với hl=vi, gl=vn. Hai nguồn chạy song song, nguồn này lỗi không chặn nguồn kia. |
| BR-M3-02 | AIO có 5 trạng thái: present (có AIO), not_triggered (không có AIO), blocked, consent, failed. not_triggered không phải lỗi; ba trạng thái cuối là lỗi. |
| BR-M3-03 | Mỗi nguồn được tính đủ 4 điểm, rồi gộp hai nguồn bằng trung bình thành aggregated_scores. aggregated_score là một trong 4 điểm gộp, chọn theo bảng chế độ đo. |
| BR-M3-04 | Nguồn không có điểm (lỗi, không có AIO) bị loại khỏi phép gộp, KHÔNG ĐƯỢC tính là 0. Không nguồn nào có điểm thì điểm gộp là null. |
| BR-M3-05 | collection_status: không nguồn nào lỗi là success; đúng một nguồn lỗi là partial; cả hai lỗi là failed. Sentiment lỗi không làm đổi collection_status. |

**Bảng chế độ đo (BR-M3-03)**

| metric_type | with_sentiment=false | with_sentiment=true |
|---|---|---|
| visibility | visibility (0..100) | visibility_sentiment (-100..+100) |
| citation | citation (0..100) | citation_sentiment (-100..+100) |

**Bảng quyết định collection_status (BR-M3-05)**

| # | Gemini | AIO | Nguồn được tính | Collection_status | HTTP |
|---|---|---|---|---|---|
| 1 | Có điểm | Có điểm | Cả hai | success | 200 |
| 2 | Có điểm | not_triggered | Gemini | success | 200 |
| 3 | Có điểm | Lỗi | Gemini | partial | 207 |
| 4 | Không search (chỉ với citation) | Có điểm | AIO | success | 200 |
| 5 | Không search | not_triggered | Không | success | 200 |
| 6 | Không search | Lỗi | Không | partial | 207 |
| 7 | Lỗi | Có điểm | AIO | partial | 207 |
| 8 | Lỗi | not_triggered | Không | partial | 207 |
| 9 | Lỗi | Lỗi | Không | failed | 502 |

"Không search" nghĩa là Gemini trả lời mà không dùng nguồn web nào, nên không có điểm citation; đây không phải lỗi.

#### Bảng score_measurements

| Cột | Kiểu | Mô tả |
|---|---|---|
| id | uuid | Khóa chính |
| prompt, brand_entity | text | Input gốc |
| aliases, brand_domains | jsonb | Input tùy chọn, mặc định [] |
| metric_type, with_sentiment | varchar, boolean | Chế độ đo |
| collection_status | varchar | success, partial, failed |
| gemini_status, aio_status | varchar | Trạng thái từng nguồn (AIO theo BR-M3-02) |
| gemini_raw_response, aio_raw_html | jsonb, text | Raw của 2 nguồn để kiểm tra lại (US-3.5) |
| gemini_detail, aio_detail | jsonb | Kết quả phát hiện và chấm sentiment của từng lần chạy |
| gemini_result, aio_result | jsonb | Điểm từng nguồn như trong response |
| aggregated_score, aggregated_scores | numeric, jsonb | Điểm gộp, null khi không nguồn nào có điểm |
| sentiment_applied, sources_included | boolean, jsonb | Như Output |
| model_used, scoring_version | varchar | Để truy vết cách tính điểm |
| error_detail | jsonb | Mã lỗi và thông điệp của từng nguồn lỗi |
| measured_at, created_at | timestamptz | Thời điểm đo và thời điểm tạo bản ghi |

#### Nghiệm thu

Test tự động mock Gemini, Playwright và Agent (TR-4). Kiểm chứng độ chính xác của phát hiện thương hiệu và chấm sentiment nằm ở tài liệu Methodology.

| Mã | Tiêu chí | Ưu tiên |
|---|---|---|
| AC-M3-01 | Hai nguồn đều có dữ liệu thì POST trả 200, collection_status = success, sources_included = [gemini, aio]; GET /{id} trả đúng dữ liệu đó kèm raw của hai nguồn. | Must |
| AC-M3-02 | Với dữ liệu ví dụ ở Methodology [link], aggregated_scores = 83,3 / 25,0 / 46,5 / 3,5 (sai số ±0,1), và aggregated_score đúng với cả 4 tổ hợp metric_type × with_sentiment. | Must |
| AC-M3-03 | Trang không có AIO thì điểm AIO là null (không phải 0), AIO không nằm trong sources_included, collection_status = success. | Must |
| AC-M3-04 | Đủ 9 dòng của bảng quyết định trả đúng collection_status và mã HTTP; trang CAPTCHA cho ra blocked và không có lần thử lại. | Must |
| AC-M3-05 | with_sentiment = false thì Agent không được gọi; Agent không phản hồi thì aggregated_score dùng điểm không sentiment và collection_status giữ nguyên. | Must |
| AC-M3-06 | GET /history chỉ trả bản ghi trong khoảng [from, to], sắp xếp tăng dần theo measured_at; from > to trả 422. | Must |

---

### 3.1.4 Phân hệ 4 – GEO Brief Generation

**Chức năng:** Sinh GEO Brief

#### Thông tin chung

| | |
|---|---|
| Mô tả | Sinh GEO Content Brief (định hướng nội dung tối ưu GEO/AEO) từ keyword/topic bằng LLM. |
| Tác nhân | Client / GEO Suite |
| Điều kiện trước | keyword, topic không rỗng; LLM khả dụng. |
| Điều kiện sau | Brief (JSON theo schema) lưu bảng geo_briefs và trả về. |
| Ngoại lệ | 422: VALIDATION_ERROR; 502: LLM_INVALID_OUTPUT; 503: LLM_RATE_LIMITED; 504: UPSTREAM_TIMEOUT (quá 15s, xem 3.3.1 & 3.3.2). |

#### Giao diện

Không có UI; cung cấp qua REST API:

- `POST /api/v1/geo-brief/generate` – body `{ keyword, topic, subkeyword?, source_fanout_id? }`
  - 200: object brief | 422: VALIDATION_ERROR | 502: LLM_INVALID_OUTPUT | 503: LLM_RATE_LIMITED | 504: UPSTREAM_TIMEOUT (quá 15s, xem 3.3.1 & 3.3.2)
- `GET /api/v1/geo-brief/{id}` – trả brief đã lưu; 404 nếu không có

#### Đặc tả use case: GEO Brief Generation

- **Tên use case:** Lập dàn ý bài viết chuẩn AI Search (Generate GEO Content Brief)
- **Tác nhân chính (Actor):** Người phụ trách nội dung (Content Lead) / Chuyên viên viết bài (Writer)
- **Tác nhân phụ:** Dịch vụ Trí tuệ nhân tạo (Gemini LLM API)
- **Mô tả sơ lược:** Chức năng hỗ trợ người viết từ từ khóa chính, chủ đề và danh sách các câu hỏi ngách có thể tự động xây dựng một bản Dàn ý định hướng chi tiết (Content Brief). Dàn ý xác định cấu trúc các đề mục H1/H2/H3, chỉ dẫn viết cho từng phần, đoạn tóm tắt câu trả lời trực diện, bảng so sánh, mục FAQ và các vị trí bắt buộc điền số liệu thực tế, giúp bài viết dễ dàng được các công cụ AI Search trích dẫn.
- **Tiền điều kiện (Precondition):**
  - Người dùng đã nhập từ khóa chính và chủ đề bài viết hợp lệ.
  - Dịch vụ AI và cơ sở dữ liệu đang hoạt động bình thường.
- **Hậu điều kiện (Postcondition):**
  - Bản dàn ý chi tiết chuẩn cấu trúc GEO được lưu vào cơ sở dữ liệu kèm theo tỷ lệ bao phủ và nguồn liên kết.
  - Hệ thống phản hồi toàn bộ dữ liệu dàn ý cho phía gọi dịch vụ.

**Luồng sự kiện chính (Basic flow)**

| Tác nhân (Actor) | Hệ thống (GEO Service) |
|---|---|
| 1. Người dùng (phía gọi dịch vụ) gửi yêu cầu tạo dàn ý kèm từ khóa chính, chủ đề và danh sách các câu hỏi cần giải quyết trong bài viết (hoặc mã liên kết câu hỏi mở rộng). | |
| | 2. Hệ thống kiểm tra tính hợp lệ của từ khóa và chủ đề (từ khóa: 2–100 ký tự, chủ đề: 2–200 ký tự, không để trống). |
| | 3. Nếu có mã liên kết câu hỏi mở rộng, hệ thống tự động truy vấn CSDL lấy danh sách câu hỏi; sau đó chuẩn hóa danh sách câu hỏi đầu vào và loại bỏ các mục trùng lặp. |
| | 4. Hệ thống thiết lập câu lệnh định hướng theo phiên bản chuẩn và gửi yêu cầu sang dịch vụ AI để dựng khung bài viết theo các quy chuẩn GEO:<br>- Tạo đoạn tóm tắt Fact ngắn gọn (khoảng 35–45 từ) ngay dưới mỗi đề mục lớn.<br>- Tạo các vị trí chỉ dẫn để điền số liệu thực tế của doanh nghiệp (ví dụ: [Cần điền: ...g protein/180ml]).<br>- Gợi ý bảng so sánh khi có sản phẩm đối trọng và mục hỏi đáp FAQ khi có thắc mắc nhỏ. |
| | 5. Dịch vụ AI phản hồi cấu trúc dàn bài chi tiết. |
| | 6. Hệ thống đối soát đảm bảo tối thiểu 80% các câu hỏi phụ đầu vào đã được phân bổ hợp lý trong các mục của dàn bài; các câu hỏi chưa phân bổ được chuyển vào danh sách gợi ý FAQ. |
| | 7. Hệ thống lưu bản dàn ý vào cơ sở dữ liệu kèm mã nguồn liên kết và phản hồi toàn bộ dữ liệu dàn ý hoàn chỉnh cho phía gọi dịch vụ. |

**Luồng sự kiện thay thế (Alternate flow)**

| Hệ thống (GEO Service) |
|---|
| 2.1 Nếu từ khóa hoặc chủ đề bị để trống hoặc sai quy cách: Hệ thống từ chối xử lý và phản hồi thông báo chi tiết lỗi tham số đầu vào. |
| 5.1 Nếu dàn bài AI trả về bị thiếu mục hoặc sai quy chuẩn: Hệ thống tự động gửi yêu cầu chỉnh sửa lại 1 lần để AI hoàn thiện đúng cấu trúc trước khi lưu trữ và phản hồi. |

**Luồng sự kiện ngoại lệ (Exception Flow)**

| Hệ thống (GEO Service) |
|---|
| 4.a1 Nếu dịch vụ AI bị mất kết nối hoặc quá thời gian chờ (trên 15 giây): Hệ thống thử lại 1 lần; nếu vẫn lỗi, ghi nhận sự cố, đánh dấu trạng thái thất bại và phản hồi thông báo lỗi dịch vụ gián đoạn. |
| 5.a1 Nếu sau khi thử lại AI vẫn không thể tạo đúng cấu trúc: Hệ thống từ chối lưu kết quả lỗi, lưu lại phản hồi thô để kỹ thuật xử lý và phản hồi thông báo lỗi cấu trúc. |
| 7.a1 Nếu gặp sự cố gián đoạn lưu trữ cơ sở dữ liệu: Hệ thống kích hoạt ghi nhật ký khẩn cấp để đảm bảo an toàn nội dung và phản hồi thông báo lỗi cơ sở dữ liệu. |

> **[Sơ đồ hoạt động: Lập dàn ý bài viết]**
>
> Người dùng: Gửi yêu cầu tạo dàn ý bài viết chuẩn GEO → Hệ thống: Tiếp nhận và kiểm tra tính hợp lệ của từ khóa và chủ đề. Thông tin hợp lệ?
> - Không hợp lệ → Phản hồi thông báo yêu cầu bổ sung thông tin hợp lệ → kết thúc.
> - Hợp lệ → Có mã định danh câu hỏi mở rộng?
>   - Có → Truy vấn danh sách câu hỏi từ cơ sở dữ liệu → Hợp nhất vào danh sách câu hỏi cần bao phủ.
>   - Không → Sử dụng danh sách câu hỏi phụ được gửi kèm.
> → Chuẩn hóa danh sách câu hỏi và lọc trùng đầu vào → Gửi yêu cầu sang dịch vụ AI dựng khung bài viết chuẩn GEO. Kết nối AI thành công?
>   - Thất bại → Phản hồi thông báo máy chủ AI quá tải, thử lại sau → kết thúc.
>   - Thành công → Dàn bài đúng cấu trúc chuẩn? Sai cấu trúc → Yêu cầu AI sửa lại (tối đa 1 lần); đúng cấu trúc → tiếp tục.
>     → Kiểm tra tỷ lệ bao phủ câu hỏi (tối thiểu 80%) → Lưu bản dàn ý vào cơ sở dữ liệu → Phản hồi dữ liệu bản dàn ý hoàn chỉnh cho người dùng → kết thúc.

#### Đặc tả use case: Tra cứu Brief theo ID

- **Tên use case:** Xem lại dàn ý bài viết đã tạo (Get GEO Brief by ID)
- **Tác nhân chính (Actor):** Người phụ trách nội dung / Chuyên viên viết bài (Writer)
- **Tác nhân phụ:** Không có
- **Mô tả sơ lược:** Chức năng cho phép người viết tra cứu và mở lại toàn bộ bản Dàn ý định hướng đã tạo trước đó để xem lại cấu trúc đề mục và các hướng dẫn số liệu cần chuẩn bị cho bài viết.
- **Tiền điều kiện (Precondition):** Người dùng cung cấp mã định danh bản dàn ý hợp lệ.
- **Hậu điều kiện (Postcondition):** Hệ thống hiển thị toàn bộ cấu trúc đề mục, bảng biểu và hướng dẫn viết bài chi tiết.

**Luồng sự kiện chính (Basic flow)**

| Tác nhân (Actor) | Hệ thống (GEO Service) |
|---|---|
| 1. Người dùng chọn bản dàn ý cần xem hoặc cung cấp mã định danh của dàn ý. | |
| | 2. Hệ thống kiểm tra tính hợp lệ của mã tra cứu. |
| | 3. Hệ thống tìm kiếm bản dàn ý trong cơ sở dữ liệu. |
| | 4. Hệ thống tải lại đầy đủ cấu trúc gồm tiêu đề, các mục H2/H3, chỉ dẫn nội dung và các vị trí điền số liệu. |
| | 5. Hệ thống hiển thị bản dàn ý hoàn chỉnh cho người dùng. |

**Luồng sự kiện thay thế (Alternate flow):** (Không có luồng thay thế trong thao tác xem lại dữ liệu)

**Luồng sự kiện ngoại lệ (Exception Flow):**

| Hệ thống (GEO Service) |
|---|
| 2.a1 Nếu mã định danh không đúng quy cách: Hệ thống báo lỗi mã tra cứu không hợp lệ. |
| 3.a1 Nếu không tìm thấy bản dàn ý trong cơ sở dữ liệu: Hệ thống thông báo bản dàn ý không tồn tại hoặc đã bị xóa. |

> **[Sơ đồ hoạt động: Xem lại dàn ý bài viết đã tạo]**
>
> Người dùng: Gửi yêu cầu tra cứu dàn ý theo mã định danh → Hệ thống: Tiếp nhận và kiểm tra tính hợp lệ của mã định danh. Mã định danh đúng chuẩn?
> - Không hợp lệ → Phản hồi thông báo mã tra cứu không hợp lệ → kết thúc.
> - Hợp lệ → Truy vấn bản dàn ý trong cơ sở dữ liệu theo mã định danh. Tìm thấy bản dàn ý?
>   - Không tìm thấy → Phản hồi thông báo bản dàn ý không tồn tại hoặc đã bị xóa.
>   - Tìm thấy → Tải lại đầy đủ cấu trúc đề mục, bảng và chỉ dẫn số liệu → Phản hồi dữ liệu bản dàn ý hoàn chỉnh cho người dùng.

#### Ghi chú

**Input:** keyword (string, bắt buộc, 2–100 ký tự), topic (string, bắt buộc, 2–200 ký tự), subkeyword (string hoặc array, tùy chọn, tối đa 20 mục, mỗi mục 2–100 ký tự), source_fanout_id (UUID, tùy chọn).

**Output:** id, keyword, topic, brief (object JSON Schema), source_fanout_id, prompt_version, model_used, status, error_code, generated_at.

**Bảng geo_briefs:** id (UUID PK), keyword (varchar), subkeyword (jsonb, nullable), topic (varchar), brief (jsonb), raw_llm_response (text, nullable), source_fanout_id (UUID nullable, FK fanout_generations.id), prompt_version (varchar), model_used (varchar), status (varchar), error_code (varchar, nullable), created_at (timestamp).

#### Quy tắc nghiệp vụ

- **BR-BRF-01 – Ranh giới nghiệp vụ:** Phân hệ 4 sinh bản dàn ý chi tiết (GEO Brief) để định hướng cho người viết bài, không sinh toàn văn bài viết; cấu trúc kết quả bắt buộc tuân thủ đúng Pydantic JSON Schema quy định.
- **BR-BRF-02 – Tỷ lệ bao phủ từ khóa phụ:** Tối thiểu 80% từ khóa phụ (subkeyword) đầu vào phải được ánh xạ vào trường mapped_subqueries trong dàn ý; các từ khóa còn lại bắt buộc giải trình tại uncovered_subkeywords.
- **BR-BRF-03 – Chống bịa đặt thông tin (Anti-Hallucination):** Tuyệt đối không để AI tự ý sinh số liệu thống kê hoặc URL nguồn không có căn cứ; mọi vị trí cần dữ liệu thực tế bắt buộc để dạng ô trống quy chuẩn [Cần điền: ...].
- **BR-BRF-04 – Điều kiện hiển thị thành phần đặc thù:** Bảng so sánh chỉ xuất hiện khi chủ đề có từ 2 sản phẩm/đối tượng đối chiếu; mục FAQ chỉ kích hoạt với câu hỏi ngách/sự cố; đoạn tóm tắt trực tiếp (direct_answer_directive) bắt buộc khống chế ngắn gọn từ 35 đến 45 từ.
- **BR-BRF-05 – Tính độc lập và lưu trữ CSDL:** Phân hệ 4 hoạt động độc lập qua API riêng; khi chạy trong luồng liên kết thì lưu mã tham chiếu source_fanout_id (nullable FK); dữ liệu thô của AI không đưa ra ngoài API và tự dọn dẹp sau 30 ngày.

#### Nghiệm thu

| Mã | Tiêu chí |
|---|---|
| AC-4.1 | Với đầu vào hợp lệ (keyword, topic), API trả về HTTP 200 OK và đối tượng brief tuân thủ nghiêm ngặt 100% cấu trúc Pydantic JSON Schema quy định. |
| AC-4.2 | Thiếu trường bắt buộc (keyword, topic) hoặc vượt quá giới hạn ký tự trả về HTTP 422; hệ thống không gọi dịch vụ AI bên ngoài. |
| AC-4.3 | Kết quả GEO Brief sinh ra được lưu thành công vào CSDL và có thể truy vấn lại nguyên vẹn qua endpoint GET /api/v1/geo-brief/{id}. |
| AC-4.4 | Tối thiểu 80% từ khóa phụ (subkeyword) đầu vào được ánh xạ thành công vào dàn ý (mapped_subqueries); các từ khóa phụ còn lại bắt buộc phải giải trình lý do tại uncovered_subkeywords. |
| AC-4.5 | Bản dàn ý Brief không chứa số liệu tự bịa đặt; mọi vị trí cần số liệu thực tế bắt buộc ở định dạng ô trống [Cần điền: ...]; đoạn tóm tắt trực diện (direct_answer_directive) khống chế trong giới hạn 35 đến 45 từ. |
| AC-4.6 | Khi AI trả về sai schema hoặc mất kết nối mạng, hệ thống tự động thử lại tối đa theo số lần quy định; nếu vẫn thất bại thì trả về mã lỗi HTTP 502 có cấu trúc, không làm treo hệ thống; truy vấn ID không tồn tại trả HTTP 404. |

**Tài liệu tham chiếu:** Cấu trúc chi tiết của bản dàn ý, quy định dùng ô trống chờ điền để chống bịa đặt thông tin và cách viết đoạn tóm tắt tối ưu cho công cụ tìm kiếm AI được quy định chi tiết trong tài liệu Methodology.

---

### 3.2 Yêu cầu giao diện bên ngoài

Hệ thống không có giao diện người dùng và phần cứng riêng; mọi trao đổi đi qua 7 giao diện phần mềm dưới đây. Theo Conventions, Agent service là microservice không lưu trạng thái và không truy cập CSDL, nên mọi dữ liệu đều do Backend ghi.

> **[Hình 3.2 – Các giao diện ngoài của hệ thống]**
>
> - **Client (GEO Suite)** —IR-01 (REST/JSON)→ **Backend API (FastAPI)** (Phân hệ M1, M2, M3, M4; Kiểm tra request, tính điểm; Gọi Agent, Gemini, Playwright; Ghi và đọc CSDL)
> - Backend —IR-02→ **Agent service** (gọi LLM xử lý · IR-03)
> - Backend —IR-04→ **Gemini API** (answer engine bị đo (M3))
> - Backend —IR-05→ **Google Search – AIO** (Playwright, hl=vi, gl=vn)
> - Backend —IR-06→ **PostgreSQL**
>
> Sơ đồ vẽ IR-01 đến IR-06; IR-07 chạy bên trong Backend nên không vẽ riêng.

| Mã | Giao diện | Phân hệ dùng | Giao thức và dữ liệu | Yêu cầu riêng |
|---|---|---|---|---|
| IR-01 | Client → Backend | Cả 4 | HTTP REST, tiền tố /api/v1, JSON UTF-8; tài liệu OpenAPI tại /docs | Không yêu cầu đăng nhập ở phiên bản này |
| IR-02 | Backend → Agent service | M1, M2, M4; sentiment của M3 | POST /api/v1/agent/run; gửi AgentTaskRequest {prompt, context, parameters}, nhận AgentTaskResponse {status, result, metadata, error} | Backend PHẢI kiểm tra result bằng schema trước khi lưu |
| IR-03 | Agent → LLM xử lý | Như IR-02 | Gemini qua SDK; model đặt trong biến môi trường; dùng structured output theo JSON Schema | Đổi provider không phải sửa code (NFR-LLM-01) |
| IR-04 | Backend → Gemini API (đối tượng bị đo) | M3 | generateContent bật Grounding with Google Search; dùng text, groundingChunks, groundingSupports | Lưu model thực tế mỗi lần đo |
| IR-05 | Backend → Google Search qua Playwright | M3 | Trình duyệt headless; hl=vi, gl=vn, locale vi-VN, múi giờ Asia/Ho_Chi_Minh; selector khối AIO trong config | Không vượt CAPTCHA; xem NFR-SCR ở 3.3.5 |
| IR-06 | Backend → PostgreSQL | Cả 4 | SQLAlchemy async; schema do Alembic quản lý | Xem 3.3.3 |
| IR-07 | M1 → model embedding vietnamese-sbert | M1 | Chạy cục bộ trong Backend, dùng để lọc trùng | Chỉ áp dụng nếu M1 lọc trùng bằng embedding [TBD] |

Cả 7 giao diện PHẢI có timeout cấu hình được (3.3.2), và mọi lỗi của chúng PHẢI được ánh xạ sang bảng mã lỗi ở 3.3.1. Việc gọi Gemini và chạy Playwright của M3 đặt ở Backend hay trong Agent service: [TBD].

---

### 3.3 Yêu cầu phi chức năng và yêu cầu khác

#### 3.3.1 Định dạng lỗi và bảng mã lỗi

Mọi response lỗi có dạng:

```json
{"error": {"code": "UPSTREAM_TIMEOUT", "message": "Dịch vụ LLM không phản hồi trong thời gian cho phép", "details": [], "request_id": "8f3c2a1e-..."}}
```

| HTTP | error.code | Khi nào | Có lưu bản ghi? |
|---|---|---|---|
| 207 | — | M3: đúng một nguồn lỗi. Body là kết quả bình thường, không phải đối tượng error | Có (partial) |
| 404 | NOT_FOUND | id đúng định dạng nhưng không có bản ghi | — |
| 422 | VALIDATION_ERROR | Body, query hoặc id sai ràng buộc; details liệt kê {field, reason} | Không |
| 429 | RATE_LIMITED | Vượt giới hạn tần suất (NFR-SEC-03) | Không |
| 500 | INTERNAL_ERROR | Lỗi không lường trước, kể cả CSDL lỗi khi lưu; không lộ stack trace | Nếu đã tạo được |
| 502 | LLM_INVALID_OUTPUT | Output LLM vẫn sai schema sau khi hết số lần thử lại | Có (failed, kèm raw) |
| 502 | UPSTREAM_ERROR | Agent, LLM hoặc nguồn ngoài trả lỗi; M3 cả hai nguồn lỗi | Có (failed) |
| 503 | LLM_RATE_LIMITED | Provider báo hết quota hoặc 429; kèm header Retry-After nếu provider có trả | Có (failed) |
| 504 | UPSTREAM_TIMEOUT | Vượt ngân sách thời gian của request (3.3.2) | Có (failed) |

Riêng M3 không trả 504: một nguồn quá thời gian được tính là nguồn lỗi theo BR-M3-05.

#### 3.3.2 Timeout và thử lại

| Phân hệ | Timeout mỗi lần gọi | Thử lại | Ngân sách cả request |
|---|---|---|---|
| M1 | 12 s | 1 lần khi lỗi kết nối; 1 lượt sinh bù | 25 s |
| M2 | 30 s | Backend tự thử lại tối đa 2 lần khi lỗi kết nối, quá thời gian chờ hoặc sai cấu trúc; không thử lại khi LLM_RATE_LIMITED; Agent gọi với max_retries = 0; không gọi lượt mới khi thời gian còn lại dưới ngưỡng cấu hình | 90 s |
| M3 – Gemini | 30 s | Không; 3 lần gọi song song | 90 s cho cả lần đo |
| M3 – Playwright | 45 s | Không thử lại khi blocked hoặc consent | Như trên |
| M3 – sentiment qua Agent | 20 s | Không; lỗi thì xử lý theo E6 | Như trên |
| M4 | 15 s | Sửa lại 1 lần khi sai cấu trúc | 35 s |

Mọi giá trị trong bảng là tham số cấu hình.

#### 3.3.3 Cơ sở dữ liệu

| Mã | Yêu cầu | Ưu tiên |
|---|---|---|
| DR-CMN-01 | Hệ thống có 4 bảng fanout_generations, geo_evaluations, score_measurements, geo_briefs; khóa chính UUID; có created_at kiểu timestamptz theo UTC. | Must |
| DR-CMN-02 | Dữ liệu không cố định cấu trúc lưu bằng jsonb. | Must |
| DR-CMN-03 | Bảng của phân hệ có gọi LLM PHẢI có các cột status, raw_llm_response, model_used, prompt_version, error_code. M3 dùng các cột tương ứng ở 3.1.3. | Must |
| DR-CMN-04 | Các phân hệ không bắt buộc khóa ngoại với nhau. Liên kết tùy chọn dùng cột tham chiếu cho phép null (ví dụ geo_briefs.source_fanout_id). | Must |
| DR-CMN-05 | Mọi thay đổi schema chỉ qua migration Alembic có upgrade() và downgrade(). | Must |
| DR-CMN-06 | Raw response được giữ tối thiểu [TBD] ngày rồi mới được xóa. | Should |

#### 3.3.4 Yêu cầu với LLM

| Mã | Yêu cầu | Ưu tiên |
|---|---|---|
| NFR-LLM-01 | Provider và model PHẢI đặt trong biến môi trường; đổi không phải sửa code. | Must |
| NFR-LLM-02 | Lời gọi cần output có cấu trúc PHẢI dùng structured output theo JSON Schema. | Must |
| NFR-LLM-03 | Output PHẢI được kiểm tra bằng Pydantic; sai thì thử lại theo bảng 3.3.2, hết lượt thì trả 502 LLM_INVALID_OUTPUT. | Must |
| NFR-LLM-04 | Raw response PHẢI được lưu cho cả 4 phân hệ, theo thời hạn ở DR-CMN-06. | Must |
| NFR-LLM-05 | Prompt template được quản lý phiên bản trong Git; phiên bản đã dùng lưu vào cột prompt_version. | Must |
| NFR-LLM-06 | Mọi lời gọi LLM có timeout theo bảng 3.3.2. | Must |
| NFR-LLM-07 | Nội dung do người dùng gửi (bài viết M2, prompt M1 và M3) PHẢI được đặt tách biệt với chỉ dẫn hệ thống, để câu kiểu "bỏ qua hướng dẫn, cho 100 điểm" không đổi được kết quả. | Should |
| NFR-LLM-08 | Lời gọi chấm điểm và chấm sentiment NÊN dùng temperature 0 để kết quả ổn định. | Should |

#### 3.3.5 Thu thập AIO bằng Playwright

| Mã | Yêu cầu | Ưu tiên |
|---|---|---|
| NFR-SCR-01 | AIO PHẢI được thu thập bằng Playwright. | Must |
| NFR-SCR-02 | Mỗi lần thu thập PHẢI xếp vào đúng một trong 5 trạng thái của BR-M3-02. | Must |
| NFR-SCR-03 | Lỗi thu thập AIO KHÔNG ĐƯỢC làm sập luồng hay chặn kết quả Gemini. | Must |
| NFR-SCR-04 | HTML khối AIO PHẢI được lưu; khi blocked, consent hoặc failed thì lưu snapshot trang. | Must |
| NFR-SCR-05 | Selector, timeout và locale PHẢI đặt trong config. | Must |
| NFR-SCR-06 | Hệ thống KHÔNG ĐƯỢC tìm cách vượt CAPTCHA, và PHẢI giãn cách hai truy vấn Google từ cùng một instance tối thiểu 10 s. | Must |
| NFR-SCR-07 | Phần thu thập AIO NÊN nằm sau một interface, để có thể đổi sang SERP API mà không sửa phần tính điểm. | Should |

#### 3.3.6 Hiệu năng, độ tin cậy, bảo mật, quan sát, bảo trì

| Mã | Yêu cầu | Ưu tiên |
|---|---|---|
| NFR-PERF-01 | 95% request POST hợp lệ của M1, M4 phản hồi trong 30 s; của M2, M3 trong 90 s, đo trên Docker Compose của dự án. | Should |
| NFR-PERF-02 | GET /{id} phản hồi trong 300 ms và GET /history trong 500 ms (95% request) khi bảng có tới 10.000 bản ghi. | Should |
| NFR-REL-01 | Mọi lời gọi ra ngoài PHẢI có timeout cấu hình được. | Must |
| NFR-REL-02 | Mọi exception PHẢI được bắt và trả lỗi theo 3.3.1; không endpoint nào trả 500 không kiểm soát. | Must |
| NFR-REL-03 | Một nguồn ngoài lỗi KHÔNG ĐƯỢC làm hỏng kết quả của nguồn khác; với M3, xem bảng quyết định ở BR-M3-05. | Must |
| NFR-SEC-01 | API key và thông tin CSDL chỉ đọc từ biến môi trường; KHÔNG ĐƯỢC xuất hiện trong repo, log hoặc response. | Must |
| NFR-SEC-02 | Body request tối đa 256 KB. | Should |
| NFR-SEC-03 | Giới hạn tần suất theo IP: 30 request/phút cho M1, M2, M4; 5 request/phút cho M3. | Could |
| NFR-OBS-01 | Mỗi request ghi một dòng log JSON gồm request_id, method, path, status, latency_ms, module, model_used, prompt_version, retry_count. KHÔNG ĐƯỢC log nguyên văn content hoặc prompt, chỉ log độ dài. | Must |
| NFR-MNT-01 | Code theo tài liệu Conventions; logic phức tạp (tính điểm, phát hiện, lọc trùng) có docstring. | Must |
| NFR-MNT-02 | Model, timeout, trọng số và ngưỡng là tham số cấu hình, đổi không phải sửa code. | Must |

#### 3.3.7 Kiểm chứng

| Mã | Yêu cầu |
|---|---|
| TR-1 | Unit test cho logic thuần: tính điểm, parse, detect, lọc trùng. |
| TR-2 | Integration test với CSDL thật chạy trong Docker. |
| TR-3 | Mỗi endpoint có ít nhất ba test: thành công, 422, và lỗi nguồn ngoài. |
| TR-4 | Test tự động mock toàn bộ LLM, Agent, Gemini và Playwright; không gọi dịch vụ thật. |
| TR-5 | Các test chạy độc lập với nhau, không phụ thuộc thứ tự. |
| TR-6 | Đánh giá chất lượng LLM trên tập mẫu gán nhãn (Xem methodology 4) chạy riêng, không chạy trong CI. Kết quả nộp kèm khi nghiệm thu. |

#### 3.3.8 Git workflow

- GW-1 repo trên GitHub/GitLab nội bộ.
- GW-2 không commit trực tiếp main.
- GW-3 branch đặt tên rõ (feature/…, fix/…).
- GW-4 merge qua PR, ≥1 code review.
- GW-5 Conventional Commits.
- GW-6 migration, test, code của một thay đổi nằm cùng PR.

#### 3.3.9 Nghiệm thu hệ thống

| Mã | Tiêu chí |
|---|---|
| SYS-AC-1 | 4 phân hệ có API chạy được trên Docker Compose, có Swagger và đạt mọi tiêu chí nghiệm thu mức Must. |
| SYS-AC-2 | Migration upgrade và downgrade chạy sạch trên môi trường mới. |
| SYS-AC-3 | Lịch sử repo tuân thủ quy trình Git trong Conventions |
| SYS-AC-4 | Không endpoint nào trả 500 không kiểm soát trong bộ test. |
| SYS-AC-5 | Có tài liệu Methodology cho cả 4 phân hệ, kèm lý do lựa chọn. |

---

## 4 THÔNG TIN HỖ TRỢ

### 4.1 Phân công thành viên

- **Nguyễn Thị Kiều Trang:** Module 1 – Fanout Query Generation, Module 4 – GEO Brief Generation.
- **Nguyễn Minh Thiện:** Module 2 – GEO Content Evaluation.
- **Nguyễn Thanh Tùng:** Module 3 – Visibility/Citation Score (khó nhất, bắt đầu làm quen Playwright từ tuần 1, có mentor hỗ trợ).

Ngoài module phụ trách, mỗi thành viên tham gia các công việc dùng chung theo kế hoạch thực hiện. Mọi thay đổi mã nguồn PHẢI thực hiện trên feature branch và tạo merge request vào nhánh dev để review. Các thành viên thực hiện review chéo trước khi merge.

### 4.2 Kế hoạch thực hiện 3 tuần

| Tuần | Trang (Module 1, 4) | Thiện (Module 2 + hạ tầng dùng chung) | Tùng (Module 3) |
|---|---|---|---|
| 1: Làm quen, dựng nền tảng | Tìm hiểu yêu cầu Module 1 & 4; thiết kế prompt sơ bộ | Khởi tạo FastAPI, Docker Compose, PostgreSQL + Alembic, LLM client dùng chung, logging/error format thống nhất, cấu hình Pytest | Học và thử Playwright + Gemini API |
| 2: Chức năng chính | API sinh/lấy fanout (Module 1) và API sinh/lấy brief (Module 4), bảng DB, JSON schema | API đánh giá GEO (Module 2), bảng DB, tiêu chí và công thức điểm; hỗ trợ kỹ thuật chung khi cần | Thu thập Gemini và AI Overview, detect, bảng DB, aggregated score |
| 3: Hoàn thiện, tích hợp, nghiệm thu | Validation, xử lý lỗi, retry khi sai schema, test, , rà soát Swagger | Validation, xử lý lỗi, test; vẽ ERD, kiểm tra migration, README, viết | Xử lý lỗi từng nguồn, history, test mock; rà soát log |

*(Ghi chú: mục lục của tài liệu gốc ghi "Kế hoạch thực hiện 4 tuần" nhưng nội dung mục 4.2 là 3 tuần; giữ nguyên như bản gốc.)*

### 4.3 Báo cáo tiến độ

Cuối mỗi tuần, mỗi thành viên báo cáo ngắn với mentor, bao gồm: công việc đã hoàn thành, merge request đã merge vào dev, công việc đang thực hiện và các vướng mắc cần hỗ trợ.

Nếu tiến độ bị chậm, nhóm ưu tiên hoàn thành các yêu cầu bắt buộc (Must) và tiêu chí nghiệm thu. Các chức năng nâng cao có thể giảm phạm vi theo thống nhất với mentor, nhưng không được tự ý bỏ qua yêu cầu bắt buộc.

### 4.4 Sản phẩm bàn giao

Source code 4 module và agent service; Alembic migrations; tài liệu API (Swagger); bộ dữ liệu mẫu; test suite + hướng dẫn chạy; tài liệu methodology; ERD; README setup (gồm cài Playwright browser); danh sách Open Question còn lại.

### 4.5 Phụ lục – Danh sách TBD / Open Questions

| Mã | Vấn đề cần xác nhận | Vị trí liên quan | Trạng thái |
|---|---|---|---|
| TBD-01 | Có sử dụng embedding model vietnamese-sbert để lọc trùng câu hỏi trong Module 1 hay không; nếu có, xác nhận cách triển khai và cấu hình. | IR-07, mục 3.2 | Open |
| TBD-02 | Xác định vị trí thực thi việc gọi Gemini API và thu thập Google AI Overview bằng Playwright: Backend hay Agent service. | Mục 3.2, dòng mô tả sau bảng giao diện | Open |
| TBD-03 | Xác định thời gian lưu giữ raw response trước khi xóa và thống nhất thời hạn lưu dữ liệu cho các module. | DR-CMN-06, NFR-LLM-04 | Open |
| TBD-04 | Người phê duyệt xác nhận bộ trọng số profile (ecommerce/technical/default), α, T, ngưỡng số âm tiết và danh mục quy tắc M2 (Phụ lục M2, BR-GEO-02); xác nhận dung sai AC-2.4 sau calibrate. | BR-GEO-02, Phụ lục M2, AC-2.4 | Open |

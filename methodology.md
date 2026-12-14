# GEO SUITE – BACKEND GEO/AEO — Methodology

**DTYC – VCCorp**
**Mã dự án:** [TBD] | [Địa điểm], 10/2026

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

---

## 1. Introduction

### 1.1 Purpose

Tài liệu này mô tả phương pháp luận được lựa chọn cho bốn phân hệ chính của hệ thống. Nội dung trình bày các phương pháp tiếp cận được đề xuất, lý do lựa chọn và cách áp dụng các phương pháp để giải quyết vấn đề của từng phân hệ.

### 1.2 Scope

Tài liệu bao gồm phương pháp luận được áp dụng cho bốn phân hệ chính của hệ thống, cụ thể:

- Vấn đề cần giải quyết và mục tiêu của từng phân hệ.
- Phương pháp và hướng tiếp cận được lựa chọn để triển khai chức năng.
- Cơ sở và lý do lựa chọn phương pháp.
- Cách đánh giá hiệu quả của phương pháp, nếu có.

Mỗi phân hệ được trình bày trong một mục riêng. Tài liệu tập trung vào phương pháp tiếp cận tổng thể và cơ sở lựa chọn, không đi sâu vào yêu cầu chức năng, đặc tả API, hướng dẫn triển khai hoặc công thức tính toán chi tiết. Các nội dung này được trình bày trong SRS và các tài liệu liên quan.

---

## 2. Module 1 - Fanout Query Generation

### 2.1 Vấn đề cần giải quyết và mục tiêu

Trong môi trường tìm kiếm AI (tiêu biểu như Google AI Overview, Gemini), truy vấn của người dùng thường mang tính hội thoại và bao gồm nhiều nhu cầu tìm kiếm mở rộng xoay quanh một chủ đề chính. Việc chỉ tối ưu hóa nội dung cho một truy vấn đơn lẻ ban đầu sẽ khiến bài viết thiếu tính toàn diện và giảm khả năng được AI trích dẫn khi người dùng mở rộng câu hỏi sang các khía cạnh liên quan.

Mục tiêu của Module 1 là tự động mở rộng một chủ đề chính (topic) thành một tập hợp từ 8 đến 12 câu hỏi tìm kiếm đa chiều, bao quát các nhóm ý định tìm kiếm khác nhau của độc giả. Hệ thống phải giải quyết 3 yêu cầu kỹ thuật trọng tâm:

1. Neo chặt nội dung vào chủ đề chính, ngăn chặn hiện tượng sinh câu hỏi lệch chủ đề;
2. Phát hiện và loại bỏ các câu hỏi trùng lặp ngữ nghĩa;
3. Xuất dữ liệu có cấu trúc chuẩn hóa để làm nguồn dữ liệu chất lượng cao phục vụ các phân hệ tiếp theo hoặc sử dụng độc lập.

### 2.2 Phương pháp và hướng tiếp cận được lựa chọn

Module 1 áp dụng phương pháp tiếp cận có cấu trúc gồm 3 thành phần kỹ thuật chính:

**1. Phân loại câu hỏi theo 4 nhóm ý định tìm kiếm (Search Intent Taxonomies):**

Thay vì để AI sinh câu hỏi tự do, hệ thống áp dụng kỹ thuật Prompt Engineering có ràng buộc cấu trúc, bắt buộc tập câu hỏi sinh ra phải phân bổ đều vào 4 nhóm ý định nghiệp vụ:

- `informational_definition`: Khái niệm, bản chất và nguồn gốc của sản phẩm hoặc vấn đề.
- `informational_statistic`: Thông số định lượng, thành phần dinh dưỡng, số liệu đo lường kỹ thuật.
- `comparative_alternative`: So sánh đối chiếu giữa các sản phẩm hoặc phương án lựa chọn khác nhau.
- `operational_troubleshooting`: Hướng dẫn quy trình sử dụng, phương pháp bảo quản và cách xử lý sự cố thực tế.

**2. Lộ trình thuật toán lọc trùng lặp ngữ nghĩa theo 2 giai đoạn:**

- **Giai đoạn 1 (Baseline):** Sử dụng mô hình Sentence-Transformers (`keepitreal/vietnamese-sbert`) trích xuất vector embedding [d=768] và tính ma trận độ tương đồng Cosine. Thiết lập ngưỡng 0.85 để tự động loại bỏ các câu hỏi trùng lặp. Phương pháp này tối ưu hóa tài nguyên tính toán (thời gian xử lý dưới 50ms trên CPU) và không phát sinh chi phí gọi API bên ngoài.
- **Giai đoạn 2 (Two-tier Filtering - Lọc hai tầng):** Áp dụng cơ chế lọc kết hợp khi hệ thống đi vào vận hành ổn định.
  - Tầng 1 sử dụng Cosine để phân loại nhanh: loại bỏ trực tiếp các câu có độ tương đồng trên 0.92 (trùng từ vựng) và giữ lại các câu dưới 0.78 (khác biệt rõ ràng).
  - Tầng 2 xử lý vùng nghi vấn (từ 0.78 đến 0.92) bằng cách chuyển tiếp sang mô hình AI tốc độ cao (Gemini 2.5 Flash) để phân tích ngữ cảnh và quyết định xem hai câu hỏi có cùng giải quyết một nhu cầu hay phục vụ hai đối tượng độc lập.

**3. Cơ chế kiểm soát số lượng và bù trừ câu hỏi tự động:**

Sau bước lọc trùng, nếu số lượng câu hỏi còn lại dưới 5 câu, hệ thống tự động xác định nhóm ý định bị thiếu và kích hoạt duy nhất 01 lượt sinh bù tập trung vào nhóm đó.

Hệ thống áp dụng cơ chế ngắt mạch (Circuit Breaker): nếu sau lượt sinh bù vẫn dưới 5 câu, hệ thống gán trạng thái `partial`, lưu cơ sở dữ liệu và trả về cảnh báo, không lặp lại để khống chế thời gian phản hồi trong ngân sách 25 giây. Nếu số câu vượt quá 15, hệ thống tự động cắt tỉa về 12 câu có độ phân tán góc nhìn cao nhất.

### 2.3 Cơ sở khoa học, lý do lựa chọn và phân tích đánh đổi (Trade-off Analysis)

**1. Cơ sở phân loại 4 nhóm ý định tìm kiếm:** Dựa trên các nghiên cứu thực nghiệm về thuật toán trích dẫn của công cụ tìm kiếm AI (Aggarwal et al., KDD 2024), hệ thống tìm kiếm AI luôn ưu tiên tổng hợp câu trả lời từ các bài viết bao quát đầy đủ từ khái niệm, số liệu chứng minh, so sánh đến chỉ dẫn thực hành. Việc bắt buộc phân bổ 4 nhóm ý định giúp nội dung đạt độ bao phủ ngữ nghĩa tối đa.

**2. Phân tích đánh đổi giữa Cosine đơn thuần và Lọc hai tầng:**

- **Hạn chế của Cosine đơn thuần (Hiện tượng False Positive):** Công thức tính độ tương đồng Cosine dựa trên vector từ vựng chỉ phản ánh sự tương đồng về mặt cấu trúc ngữ pháp mà thiếu khả năng phân biệt đối tượng áp dụng.

  Ví dụ: hai câu hỏi 'Sữa hạt dinh dưỡng cho bà bầu' và 'Sữa hạt dinh dưỡng cho người tiểu đường' có cấu trúc từ ngữ giống nhau đến 90% (Cosine xấp xỉ 0.88 > 0.85), dẫn đến việc thuật toán Baseline tự động xóa nhầm một câu hỏi, làm mất đi một phân khúc người dùng quan trọng.

- **Đánh đổi khi áp dụng cơ chế Lọc hai tầng:** Hệ thống phải chấp nhận tăng thời gian xử lý thêm và tiêu tốn một lượng token cho các câu rơi vào vùng nghi vấn. Tuy nhiên, đổi lại độ chính xác phân biệt ý định tìm kiếm tăng, loại bỏ triệt để nguy cơ xóa nhầm câu hỏi phục vụ các nhóm đối tượng khác nhau.

**3. Cơ chế ưu tiên bảo vệ chủ đề chính:**

Hệ thống thiết lập ma trận ưu tiên: Quy định an toàn hệ thống và cấu trúc dữ liệu JSON > Chủ đề chính (topic) > Lời nhắc định hướng (optimize_prompt) > Lời nhắc chung (prompt). Nguyên tắc này đảm bảo mô hình AI luôn neo chặt vào chủ đề chính, ngăn chặn các kỹ thuật prompt injection làm chệch hướng nội dung.

### 2.4 Phương pháp đánh giá hiệu quả (Evaluation Metrics)

Hiệu quả hoạt động của Module 1 được định lượng thông qua 3 chỉ số kỹ thuật:

- **Intent Coverage Ratio (Tỷ lệ bao phủ ý định):** Đạt 100% (tập kết quả sau lọc bắt buộc phải có mặt đủ cả 4 nhóm ý định tìm kiếm).
- **Deduplication Precision (Độ chính xác lọc trùng):** Đạt trên 95% ở cơ chế lọc hai tầng (tỷ lệ các cặp câu bị xóa thực sự là trùng lặp ngữ nghĩa).
- **Generation Success Rate (Tỷ lệ sinh thành công):** Đạt trên 95% số yêu cầu sinh ra đủ từ 5 đến 15 câu hỏi hợp lệ trong lần gọi đầu tiên mà không phải chuyển sang trạng thái partial.

---

## 3. Module 2 - GEO Content Evaluation

### 3.1 Vấn đề cần giải quyết và mục tiêu

Trong hệ sinh thái tìm kiếm generative (AI Search Engine như Google AI Overview, Gemini, Perplexity, ChatGPT), thuật toán trích dẫn nguồn (citation selection & absorption) vận hành hoàn toàn khác so với thuật toán xếp hạng SEO truyền thống. Việc viết nội dung theo cảm tính hoặc chỉ tập trung vào mật độ từ khóa (keyword density) không còn đảm bảo bài viết được AI đưa vào câu trả lời tổng hợp.

Phân hệ Module 2 – GEO Content Evaluation được thiết kế làm một dịch vụ backend độc lập, có nhiệm vụ đánh giá bài viết theo bộ tiêu chí Generative Engine Optimization (GEO), tính toán điểm số tổng quan `overall_score`, đồng thời chỉ ra các lỗi cụ thể (issues) và đề xuất hướng cải thiện (suggestions) cho biên tập viên.

Phân hệ này giải quyết 3 bài toán kỹ thuật và nghiệp vụ trọng tâm:

- **Khắc phục tính biến động ngẫu nhiên (Stochasticity) của LLM:** Các nghiên cứu thực nghiệm chỉ ra rằng nếu phó mặc hoàn toàn cho LLM tự "cảm nhận" và cho điểm trực tiếp, kết quả chấm cùng một bài viết qua các lần chạy sẽ bị sai lệch lớn (dung sai cao), gây mất tin tưởng cho người dùng. Phân hệ phải đưa ra cơ chế kiểm soát độ ổn định của điểm số.
- **Đảm bảo tính minh bạch và khả năng giải thích (Explainable AI):** Người viết bài không chỉ cần một con số điểm tròn trĩnh mà cần biết chính xác vì sao bài viết bị điểm thấp, đoạn văn nào thiếu bằng chứng và cần bổ sung yếu tố gì (số liệu, trích dẫn, bảng so sánh) để tăng khả năng được AI trích dẫn.
- **Thích ứng linh hoạt theo bối cảnh ngành hàng:** Mức độ ưu tiên các yếu tố nội dung của AI Search Engine thay đổi mạnh theo từng nhóm chủ đề (ví dụ: nội dung Thương mại điện tử đòi hỏi giá cả và thông số kỹ thuật; nội dung Nghiên cứu/Tin tức đòi hỏi trích dẫn nguồn uy tín và độ sâu phân tích). Phân hệ phải điều chỉnh thước đo linh hoạt thay vì áp dụng một quy chuẩn cứng nhắc.

### 3.2 Phương pháp và hướng tiếp cận được lựa chọn

#### 3.2.1 Kiến trúc Đánh giá Hybrid 3 lớp (Tri-Layer Evaluation)

Điểm tổng quan `overall_score` không do LLM sinh ra ngẫu nhiên mà được Backend tính toán minh bạch dựa trên 3 chỉ số thành phần độc lập:

```
overall_score = w1 · Rule_Compliance_Ratio + w2 · Position_Weighted_Density + w3 · Semantic_Relevance
```

Khi lớp Semantic không áp dụng được (không có topic, keyword lẫn brand_entity) thì loại w3 và chuẩn hóa lại: `w1' = w1/(w1+w2)`, `w2' = w2/(w1+w2)`. Cách này giữ kết quả tất định, tránh ép LLM tự tưởng tượng một chủ đề để chấm. Các quy tắc phụ thuộc bối cảnh được gắn N/A và bị loại khỏi mẫu số của Rule Compliance Ratio.

Trong đó:

- **Rule Compliance Ratio (w1) — Tỷ lệ tuân thủ quy tắc:**
  - Bản chất: Đánh giá điều kiện cần (Gatekeeper) dạng nhị phân (Followed / Violated).
  - Thực thi: Kết hợp giữa kiểm tra bằng code/regex thuần (có thẻ H2/H3, có danh sách bullet/bảng, có timestamp, đạt ngưỡng độ dài) và kiểm tra bằng LLM Verifier (có giá niêm yết, có thông số kỹ thuật, có trích dẫn nguồn uy tín). Backend hạ quy tắc cần bằng chứng từ Followed xuống Violated nếu không xác minh được span nào nằm nguyên văn trong bài; LLM chỉ đề xuất, Backend là bên thẩm định cuối.
- **Position-Weighted Density (w2) — Mật độ và Vị trí Bằng chứng:**
  - Bản chất: Đánh giá độ dầy dặn thông tin và vị trí ưu tiên của các "đoạn bằng chứng" (Evidence Units: số liệu thống kê, trích dẫn, so sánh, định nghĩa, hướng dẫn quy trình).
  - Thực thi: LLM chỉ trả chuỗi bằng chứng (`evidence_spans`), không trả vị trí. Backend tự tách bài thành các đoạn `p_0 … p_{N−1}` (chỉ số bắt đầu từ 0), xác minh từng span nằm nguyên văn trong một đoạn (loại span không có trong bài), mỗi đoạn tối đa 1 span để chống nhồi số liệu, rồi áp dụng hàm suy giảm theo vị trí (Exponential Decay Weighting) và chuẩn hóa về 0–100:

    ```
    D_raw  = Σ_{p có span hợp lệ} e^(−α·p / N)
    D_max  = Σ_{p=0}^{N−1} e^(−α·p / N)
    Density_Score = min(100, D_raw / (T · D_max) × 100)
    ```

    (với `N` là tổng số đoạn văn, α là hệ số suy giảm mặc định 1.0, `T ∈ (0,1]` là ngưỡng bão hòa mặc định 0.5; cả hai là tham số cấu hình). T áp trên khối lượng đã trọng số vị trí chứ không phải tỷ lệ số đoạn, nên bằng chứng ở nửa đầu bài dễ đạt điểm tối đa hơn nửa sau. Công thức này đảm bảo các bằng chứng xuất hiện ở ngay đầu bài viết (vùng "vàng" trích xuất của AI) nhận được trọng số cao vượt trội.
- **Semantic Relevance (w3) — Độ tương đồng Ngữ nghĩa:**
  - Bản chất: Đo độ khớp toàn cục giữa nội dung bài viết so với topic, keyword và brand_entity mục tiêu, đảm bảo bài viết không bị lan man hay nhồi nhét từ khóa đối phó.
  - Thực thi: LLM Verifier trả 4 câu hỏi Boolean rời rạc (đề cập đúng chủ đề, lồng ghép từ khóa tự nhiên, không lan man, ngữ cảnh thương hiệu hợp lệ). Backend quyết định câu nào áp dụng theo input có hay không và tính `Semantic = số câu True / số câu áp dụng × 100`. LLM không được trả điểm số thực tự do. Phương án Vector Embedding Similarity được giữ làm hướng mở rộng.

#### 3.2.2 Mô hình Kiểm định Prompting (Rule-Based Verifier Pattern)

Để kiểm soát LLM và sinh dữ liệu có cấu trúc chuẩn hóa cho Backend xử lý:

- **Thiết lập Prompt:** Truyền danh sách các quy tắc GEO dưới dạng cấu trúc JSON Rules vào Prompt. Yêu cầu LLM đối chiếu bài viết và chỉ trả về hai trạng thái duy nhất: `Followed` hoặc `Violated` kèm theo lý do (`reason`) và đoạn văn bản làm bằng chứng (`evidence_spans`).
- **Đồng bộ Lỗi & Đề xuất:** Danh sách `issues` và `suggestions` được trích xuất tự nhiên và bắt buộc từ các quy tắc bị Violated. Điều này loại bỏ hoàn toàn nguy cơ xung đột logic (ví dụ: điểm cao nhưng nhận xét chê, hoặc ngược lại).
- **Khống chế tham số:** Đặt nhiệt độ sinh câu trả lời `temperature = 0.0` (hoặc 0.1) và bật chế độ JSON Mode / Schema Enforced để kết quả đạt độ ổn định cao nhất.

#### 3.2.3 Cấu hình Trọng số Phân hóa theo Bối cảnh (Contextual Weight Profiles)

Backend tự động lựa chọn bộ trọng số `WEIGHT_PROFILES` dựa trên việc phân tích thuộc tính topic / keyword gửi lên:

- **Profile `ecommerce`:** Phù hợp cho các bài viết đánh giá, giới thiệu sản phẩm. Thiết lập trọng số w1, w2 cao cho các quy tắc kiểm tra giá niêm yết, thông số kỹ thuật, bảng so sánh ưu/nhược điểm.
- **Profile `technical`:** Phù hợp cho bài viết phân tích, nghiên cứu, tin tức. Ưu tiên trọng số cho quy tắc trích dẫn nguồn uy tín, số liệu thống kê định lượng và tính trung lập khách quan.
- **Profile `default`:** Phân bổ trọng số cân bằng khi chủ đề không thuộc hai nhóm đặc thù trên.

Việc chọn profile là tất định: khớp từ khóa theo ranh giới từ (NFC, chữ thường) trên topic và keyword, có thứ tự ưu tiên khi khớp nhiều profile, và dùng `default` khi không khớp hoặc thiếu cả hai. Bộ từ khóa và trọng số là cấu hình; tổng trọng số mỗi profile phải bằng 1 khi khởi động. Chi tiết số liệu ở Phụ lục M2 của SRS. Rủi ro đã biết: profile quyết định cả trọng số và tập quy tắc áp dụng, nên cùng một bài gửi có hoặc không có topic/keyword có thể chấm với profile khác nhau.

#### 3.2.4 Chuẩn hóa văn bản đầu vào và tính điểm ổn định

- `content` có thể là văn bản, HTML hoặc Markdown. Backend tách hai bản: văn bản thuần (tách đoạn, đếm âm tiết, xác minh span, và là bản duy nhất gửi cho LLM) và cấu trúc DOM (kiểm tra thẻ). Ngưỡng độ dài tính theo âm tiết (tách theo khoảng trắng) và là tham số cấu hình, calibrate trên bài mẫu tiếng Việt, không dùng hệ số quy đổi cố định.
- Issues và suggestions được Backend sinh từ bảng thông điệp chuẩn theo `rule_id` của quy tắc Violated, mang kèm `severity` cấu hình, nên luôn khớp với lỗi. Đánh đổi: thông điệp tĩnh chưa chỉ ra đoạn văn cụ thể; việc gắn vị trí vào issue là hướng mở rộng.
- Đánh đổi độ nhạy: rubric rời rạc cho kết quả ổn định hơn điểm thực tự do, nhưng một câu Boolean hoặc một quy tắc đổi trạng thái làm overall_score lệch khoảng 5–10 điểm. `temperature = 0` không đảm bảo tất định tuyệt đối, nên độ ổn định được đo thực nghiệm (mục 3.4) thay vì cam kết tuyệt đối.
- Giới hạn bảo vệ chống prompt injection: Backend chỉ kiểm chứng được quy tắc cần bằng chứng và span trong bài; quy tắc không cần span và các câu Semantic vẫn phụ thuộc LLM nên chỉ được giảm thiểu rủi ro.

### 3.3 Cơ sở khoa học, lý do lựa chọn

- **Các yếu tố quyết định trích dẫn trong nghiên cứu GEO:**
  - Nghiên cứu của Aggarwal et al. (KDD 2024) và AutoGEO (Wu et al., 2025) chứng minh việc bổ sung số liệu định lượng (Statistics Addition) giúp tăng 25% – 61.5% độ hiển thị trong câu trả lời AI; bổ sung trích dẫn nguồn (Cite Sources) tăng 30% – 76.9%; nội dung so sánh (Comparisons) tăng 55.3%.
  - Nghiên cứu *From Citation Selection to Citation Absorption* (Zhang Kai et al., 2026) đưa ra giả thuyết Evidence-Container: Công cụ AI trích xuất nội dung dựa trên mật độ bằng chứng và cấu trúc mô-đun (headings, tables, lists) chứ không dựa vào định dạng FAQ bề nổi.
- **Cơ sở cho hàm suy giảm vị trí (Position Decay):** Nghiên cứu *What Gets Cited* (Vishwakarma et al., 2026) xác nhận vị trí xuất hiện của thông tin ở đầu trang (Early Position Bias) đóng vai trò là "yếu tố sinh tồn" (Gatekeeper) quyết định việc LLM trích dẫn nguồn.
- **Khống chế biến động LLM:** Nghiên cứu *Don't Measure Once* (2026) và ReliableEval (Lior et al., 2025) chỉ ra câu trả lời của AI Search Engine có độ biến động cao giữa các lượt chạy. Do đó, việc chuyển toàn bộ thuật toán tính điểm tổng về Backend và đặt temperature = 0 là phương pháp tối ưu để đảm bảo tính nhất quán giữa các lần chấm.

### 3.4 Phương pháp đánh giá hiệu quả (Evaluation Metrics)

Hiệu quả hoạt động và chất lượng của Module 2 được đo lường thông qua 3 chỉ số kỹ thuật định lượng:

1. **Score Consistency Rate (Độ ổn định điểm số - Đáp ứng AC-4 của SRS):**
   - Định nghĩa: Dung sai chênh lệch điểm số khi gửi cùng một bài viết chấm lặp lại N = 10 lần qua API.
   - Mục tiêu: Chênh lệch max − min của overall_score trong 10 lần chạy nằm trong dung sai cấu hình (mục tiêu ban đầu 5 điểm trên thang 100, xác nhận sau calibrate). Chỉ số này chạy riêng, ngoài CI, và báo cáo kèm độ nhạy theo mục 3.2.4.
2. **Issue-Suggestion Synchronicity (Độ đồng bộ giữa Lỗi và Đề xuất):**
   - Định nghĩa: Tỷ lệ các đề xuất cải thiện (suggestions) khớp chính xác với danh sách tiêu chí bị xác nhận là Violated.
   - Mục tiêu: Đạt 100% (triệt tiêu hoàn toàn rủi ro LLM đề xuất linh tinh không liên quan đến lỗi đã chỉ ra).
3. **API & Schema Validation Compliance (Tỷ lệ tuân thủ chuẩn giao diện):**
   - Định nghĩa: Tỷ lệ phản hồi đúng cấu trúc JSON, xử lý chuẩn xác các ngoại lệ đầu vào và tích hợp DB.
   - Mục tiêu:
     - Đạt 100% trả về HTTP 422 khi content rỗng, dưới 200 hoặc vượt 50.000 ký tự (không truncate âm thầm).
     - Đạt 100% bản ghi lưu trữ đầy đủ các cột audit (`rule_results`, `density_score`, `semantic_score`, `weight_profile_used`) trong cơ sở dữ liệu PostgreSQL.

---

## 4. Module 3 - Visibility Score / Citation Score

### 4.1 Vấn đề cần giải quyết và mục tiêu

Khi người dùng hỏi các công cụ AI như Gemini hoặc Google AI Overview (AIO), họ nhận về một đoạn trả lời tổng hợp kèm vài nguồn, thay vì danh sách 10 liên kết. Thứ hạng SEO truyền thống không cho biết thương hiệu có xuất hiện trong đoạn trả lời đó hay không, website của thương hiệu có được dùng làm nguồn hay không, và AI nói về thương hiệu theo hướng nào.

Mục tiêu của Module 3 là đo ba khía cạnh đó cho một cặp prompt và thương hiệu:

- **Visibility:** thương hiệu có được nhắc tên trong câu trả lời hay không.
- **Citation:** website của thương hiệu có được trích làm nguồn hay không, và đứng ở vị trí thứ mấy trong danh sách nguồn.
- **Sentiment:** khi được nhắc hoặc được trích, AI nói về thương hiệu theo hướng tích cực, trung tính hay tiêu cực.

Phân hệ này giải quyết 3 bài toán kỹ thuật trọng tâm:

- **Câu trả lời AI không ổn định:** cùng một prompt hỏi hai lần trong 24 giờ chỉ trùng 33–48% thương hiệu được nhắc (Schulte et al., 2026). Một lần hỏi duy nhất chủ yếu phản ánh nhiễu, nên phân hệ phải đo trên nhiều lần hỏi.
- **Phân biệt "không có dữ liệu" với "không được nhắc":** AIO không phải lúc nào cũng xuất hiện, và Google có thể chặn trình duyệt tự động. Các trường hợp này không được tính là 0 điểm (US-3.4).
- **Điểm phải giải thích được và chấm lại được:** mỗi điểm phải truy ngược được về câu trả lời gốc, và khi đổi trọng số có thể tính lại mà không phải hỏi lại AI.

### 4.2 Phương pháp và hướng tiếp cận được chọn

Mỗi lần đo đi qua 5 bước: thu thập dữ liệu, phát hiện thương hiệu, chấm sắc thái, tính điểm từng nguồn và gộp hai nguồn. Visibility, citation và sentiment đều được tính từ cùng một lần thu thập, nên mỗi lần đo luôn có đủ 4 điểm.

#### 4.2.1 Thu thập dữ liệu từ hai nguồn

- **Gemini:** gọi qua API, bật Grounding with Google Search, hỏi 3 lần song song cho mỗi request. Dữ liệu dùng gồm văn bản câu trả lời, danh sách nguồn (`groundingChunks`) và liên kết giữa từng đoạn văn với nguồn (`groundingSupports`). Grounding được bật vì cả ứng dụng Gemini lẫn AIO đều tìm kiếm trước khi trả lời; không bật thì chỉ đo được kiến thức sẵn có trong model.
- **Google AI Overview:** mở trang kết quả Google bằng Playwright với `hl=vi`, `gl=vn`, locale `vi-VN`, lấy 1 lần cho mỗi request. Dữ liệu dùng gồm văn bản khối AIO, các liên kết nguồn theo thứ tự đọc và HTML của khối AIO.

Mỗi lần thu thập AIO được xếp vào một trong 5 trạng thái dưới đây. Hệ thống kiểm tra trường hợp bị chặn trước, rồi mới kết luận "không có AIO", để không nhầm một trang bị chặn thành trang không có AIO.

| Trạng thái | Điều kiện | Ý nghĩa |
|---|---|---|
| `present` | Trang tải bình thường, có khối AIO | Có dữ liệu |
| `not_triggered` | Trang tải bình thường, không có khối AIO | Hợp lệ, không phải lỗi |
| `blocked` | Chuyển sang trang /sorry/, HTTP 429 hoặc trang CAPTCHA | Lỗi nguồn |
| `consent` | Chuyển sang trang xin đồng ý cookie | Lỗi nguồn |
| `failed` | Hết thời gian chờ, hoặc không tìm thấy trang kết quả (có thể do Google đổi giao diện) | Lỗi nguồn |

#### 4.2.2 Phát hiện thương hiệu được nhắc và được trích dẫn

- **Phát hiện lượt nhắc (mention):** so khớp bằng luật theo tầng. Danh sách tên gồm `brand_entity`, các biến thể tự sinh (bỏ dấu, bỏ khoảng trắng, bỏ tiền tố chung như "ngân hàng", "hãng") và `aliases` do người dùng nhập. Cả văn bản và tên được chuẩn hóa Unicode NFC, chuyển chữ thường, rồi so khớp theo ranh giới từ để "Tiki" không khớp trong "Tikimart". So khớp không dấu chỉ là phương án dự phòng cho tên đủ dài; LLM chỉ được dùng để xác nhận các thương hiệu dễ nhầm với từ thông thường.
- **Phát hiện trích dẫn (citation):** lấy tên miền của từng nguồn (Gemini dùng `uri`, hoặc `title` khi `uri` là liên kết chuyển hướng; AIO dùng `href` của liên kết trong khối AIO), chuẩn hóa về tên miền gốc bằng thư viện `tldextract` (xử lý đúng đuôi .com.vn và gộp subdomain), rồi gộp các nguồn trùng tên miền. Toàn bộ `brand_domains` được coi là một mục B. Thứ hạng của thương hiệu bằng 1 cộng số tên miền khác xuất hiện trước B trong câu trả lời.

#### 4.2.3 Chấm sắc thái (sentiment)

- **Đối tượng chấm:** thương hiệu và sản phẩm của thương hiệu. Nhãn được gán theo từng lần nhắc và đối với thương hiệu, không theo giọng điệu chung của cả câu trả lời, vì một câu trả lời có thể khen thương hiệu A và chê thương hiệu B.
- **Đoạn văn được chấm:** câu chứa tên thương hiệu cùng câu đứng trước và câu đứng sau (khoảng 400–600 ký tự). Với citation, đoạn được chấm là các câu dựa vào website thương hiệu làm nguồn, kể cả khi câu không nhắc tên thương hiệu.
- **Bộ nhãn:** `positive`, `neutral`, `negative`, `mixed`. Không được nhắc thì nhãn là `null`, không phải `neutral`.
- **Người chấm:** LLM qua Agent service với temperature 0 và prompt có phiên bản. LLM bắt buộc trả kèm trích dẫn nguyên văn làm bằng chứng; Backend kiểm tra bằng Pydantic và kiểm tra bằng chứng phải nằm trong đoạn được chấm.

#### 4.2.4 Công thức điểm cho từng nguồn

Ký hiệu chung: `s` là nguồn (Gemini hoặc AIO); `R_s` là tập các lần chạy hợp lệ của nguồn s. Một lần chạy hợp lệ khi Gemini gọi thành công hoặc AIO ở trạng thái `present`; với citation cần thêm điều kiện có ít nhất một tên miền nguồn. Nếu `R_s` rỗng thì nguồn s không có điểm, khác với 0 điểm.

**Visibility** là tỷ lệ số lần thương hiệu được nhắc:

```
V_s = (100 / |R_s|) · Σ_{i ∈ R_s} x_{s,i}
```

Trong đó `x_{s,i}` bằng 1 nếu lần chạy i có nhắc thương hiệu và bằng 0 nếu không. Điểm luôn đi kèm khoảng tin cậy Wilson 95%, vì số lần chạy nhỏ (tối đa 3); ví dụ 2 trên 3 lần được nhắc cho khoảng [20,8; 93,9].

**Citation** được tính theo thứ hạng của thương hiệu trong danh sách nguồn:

```
C_s = (100 / |R_s|) · Σ_{i ∈ R_s} w_{s,i},     w_{s,i} = 1 / log2(r_{s,i} + 1)
```

Trong đó `r_{s,i}` là thứ hạng của thương hiệu ở lần chạy i, và `w_{s,i}` bằng 0 khi thương hiệu không được trích. Hạng 1 có trọng số 1; hạng 2 khoảng 0,63; hạng 3 bằng 0,5. Kèm theo điểm này, hệ thống luôn trả tỷ lệ được trích, thứ hạng tốt nhất và thứ hạng trung vị.

**Điểm có trọng số sentiment** nhân thêm trọng số của nhãn vào hai điểm trên:

```
SV_s = (100 / |R_s|) · Σ_{i ∈ R_s} x_{s,i} · σ(l_{s,i})

C_s^sent = (100 / |R_s|) · Σ_{i ∈ R_s} w_{s,i} · σ_c(l_{s,i}^cit)
```

| Nhãn | Trọng số cho visibility (σ) | Trọng số cho citation (σ_c) |
|---|---|---|
| positive | +1 | 1 |
| neutral | +0,5 | 1 |
| mixed | 0 | 0,5 |
| negative | −1 | −1 |

Hai điểm này nằm trong khoảng −100 đến +100. Lần được nhắc nhưng chấm lỗi được tính như neutral và gắn cờ `unlabeled`. Mỗi nguồn trả thêm net sentiment `NSS = 100 × (số lần positive − số lần negative) / số lần được nhắc`. Một số chỉ số phụ (WordShare, CitationShare, PAWC theo Aggarwal et al., vị trí nhắc đầu tiên) được lưu trong phần chi tiết để tham khảo, không đưa vào điểm chính vì dao động mạnh và phụ thuộc độ dài câu trả lời.

#### 4.2.5 Gộp hai nguồn, chế độ đo và trạng thái thu thập

```
S = (1 / |A|) · Σ_{s ∈ A} Score_s
```

Trong đó A là tập các nguồn có điểm. Nguồn lỗi, không có AIO, hoặc Gemini không dùng nguồn web (với citation) bị loại khỏi A, không bao giờ tính là 0. Nếu A rỗng thì điểm gộp là `null`. Phép gộp này áp dụng cho cả 4 điểm, cho ra `aggregated_scores`. Trường `aggregated_score` là một trong 4 điểm gộp đó, chọn theo chế độ đo mà người dùng gửi lên:

| metric_type | with_sentiment = false | with_sentiment = true |
|---|---|---|
| visibility | visibility (0..100) | visibility_sentiment (−100..+100) |
| citation | citation (0..100) | citation_sentiment (−100..+100) |

**Ví dụ:** Gemini được hỏi 3 lần. Lần 1 nhắc thương hiệu theo hướng tích cực và trích website ở hạng 1; lần 2 nhắc trung tính và trích ở hạng 3; lần 3 không nhắc, không trích. AIO nhắc thương hiệu với cả khen lẫn chê, và trích website ở hạng 4 trong một câu chê thương hiệu.

| Điểm | Gemini | AIO | Gộp hai nguồn |
|---|---|---|---|
| visibility | 66,7 | 100 | 83,3 |
| visibility_sentiment | 50 | 0 | 25 |
| citation | 50 | 43,1 | 46,5 |
| citation_sentiment | 50 | −43,1 | 3,5 |

Với `metric_type = citation` và `with_sentiment = true`, `aggregated_score` bằng 3,5. Chỉ một câu chê kèm liên kết ở AIO đã kéo điểm citation từ 46,5 xuống 3,5, nên response luôn trả kèm các điểm thành phần để người dùng biết điểm giảm vì đâu.

Trạng thái thu thập (`collection_status`) được xác định như sau: không nguồn nào lỗi là `success`; đúng một nguồn lỗi là `partial`; cả hai nguồn lỗi là `failed`. Bảng quyết định đầy đủ 9 trường hợp nằm ở SRS (BR-M3-05). Lỗi khi chấm sentiment không làm thay đổi trạng thái này; khi đó các điểm có sentiment là `null` và `aggregated_score` dùng điểm không có sentiment.

#### 4.2.6 Tần suất đo, lưu trữ và tham số cấu hình

- **Tần suất:** phân hệ đo theo yêu cầu của người dùng, không tự chạy theo lịch. Khuyến nghị đo mỗi tuần một lần cho mỗi cặp prompt và thương hiệu: nội dung AIO thay đổi khoảng 70% giữa hai lần kiểm tra (Ahrefs), nên đo hằng ngày chủ yếu ghi lại dao động, tốn chi phí gấp 7 lần và dễ bị Google chặn.
- **Lưu trữ:** mỗi lần đo ghi đúng một bản ghi sau khi đã có kết quả cuối. Bản ghi lưu đủ dữ liệu thô (câu trả lời, tên miền theo thứ tự, nhãn và bằng chứng sentiment) cùng `scoring_version`, để có thể chấm lại bằng trọng số khác mà không phải hỏi lại AI.
- **Đọc xu hướng:** chỉ kết luận điểm tăng hoặc giảm khi khoảng tin cậy của hai giai đoạn không chồng nhau. Không vẽ chung trên một đường các điểm có thang khác nhau (0..100 và −100..+100).

| Tham số cấu hình | Giá trị mặc định |
|---|---|
| GEMINI_SAMPLES (số lần hỏi Gemini) | 3 |
| CITATION_WEIGHTING (trọng số thứ hạng) | dcg, tức 1/log2(r+1) |
| SENTIMENT_WEIGHTS (visibility) | +1 / +0,5 / 0 / −1 |
| CITATION_SENTIMENT_WEIGHTS (citation) | 1 / 1 / 0,5 / −1 |
| DEFAULT_WITH_SENTIMENT | true |
| Timeout Gemini / Playwright / sentiment | 30 s / 45 s / 20 s; tổng một lần đo 90 s |
| Giãn cách hai truy vấn Google | 10 s |
| Selector khối AIO | Đặt trong config vì Google đổi giao diện thường xuyên |

### 4.3 Cơ sở khoa học, lý do lựa chọn và phân tích đánh đổi (Trade-off Analysis)

- **Hỏi Gemini 3 lần thay vì 1 lần:** vì câu trả lời chỉ trùng 33–48% giữa hai lần hỏi (Schulte et al., 2026), lấy tỷ lệ trên nhiều lần hỏi giúp giảm nhiễu; khoảng Wilson được chọn vì vẫn đúng khi số lần nhỏ và khi tỷ lệ bằng 0 hoặc 1. Đánh đổi: chi phí gọi API gấp 3, và khoảng tin cậy với 3 lần vẫn rộng, nên xu hướng phải đọc qua nhiều lần đo. AIO chỉ lấy 1 lần vì truy vấn Google nhiều lần dễ bị chặn.
- **Phát hiện bằng luật thay vì LLM:** luật không tốn phí, chạy lại cho cùng kết quả và dễ kiểm tra; hiện chưa có mô hình nhận diện tên thương hiệu tiếng Việt công khai, còn LLM tốn phí và kết quả không cố định. Đánh đổi: có thể bỏ sót cách gọi khác chưa có trong aliases, nên người dùng cần bổ sung aliases cho thương hiệu có nhiều tên gọi.
- **Citation theo thứ hạng thay vì chỉ có hoặc không:** dữ liệu thực tế cho thấy lượt nhấp giảm mạnh sau vị trí 2–3, nên được trích ở hạng 1 có giá trị hơn hạng 5. Trọng số theo hạng tuyệt đối (trọng số nDCG) giúp so sánh được giữa các câu trả lời có số nguồn khác nhau. Đánh đổi: thứ tự nguồn dao động mạnh hơn việc có mặt, nên điểm citation luôn được trả kèm tỷ lệ được trích.
- **Sentiment theo từng lần nhắc và đối với thương hiệu:** tránh trường hợp câu trả lời khen đối thủ làm điểm của thương hiệu tăng theo. Trọng số neutral +0,5 để "được nhắc trung tính" vẫn hơn "không được nhắc"; negative −1 để hình ảnh xấu thể hiện thành điểm âm. Với citation, neutral được 1 vì AI dùng website làm nguồn thông tin trung tính là trường hợp tốt bình thường.
- **Không tính 0 cho nguồn không có dữ liệu:** nếu tính 0, một lần AIO không xuất hiện sẽ bị hiểu nhầm thành "thương hiệu không được nhắc", trái với US-3.4. Hệ quả là điểm gộp đúng cho từng lần đo nhưng không nên so sánh trực tiếp giữa các lần đo có tập nguồn khác nhau.

**Hạn chế và rủi ro đã biết:**

- Thương hiệu được nhắc qua Gemini API và qua giao diện Gemini chỉ trùng khoảng 15–32% (Surfer), nên điểm Gemini là phép đo xấp xỉ.
- Website của chính thương hiệu chỉ chiếm khoảng 2,9% lượt trích (số liệu của nhà cung cấp công cụ), nên điểm citation thường thấp; AI chủ yếu trích nguồn bên thứ ba.
- Câu trả lời mang sắc thái tiêu cực chỉ khoảng 1–2%, nên NSS và điểm có sentiment ít thay đổi giữa các lần đo; giá trị chính nằm ở các câu chê có bằng chứng.
- Hầu hết số liệu tham chiếu chưa có nghiên cứu cho tiếng Việt; các số liệu của nhà cung cấp công cụ chỉ dùng để định hướng.
- Điều khoản của Grounding with Google Search hạn chế việc phân tích kết quả, và việc truy vấn Google tự động bằng Playwright trái với chính sách của Google. Phân hệ chạy với tần suất thấp, không vượt CAPTCHA và đặt phần thu thập AIO sau một interface để có thể đổi sang SERP API. Hai điểm này cần mentor và bộ phận pháp chế xác nhận.

### 4.4 Phương pháp đánh giá hiệu quả (Evaluation Metrics)

Hiệu quả của Module 3 được đo qua 5 chỉ số:

- **Detection Accuracy (Độ chính xác phát hiện):** gán nhãn tay mention và citation trên khoảng 50 câu trả lời tiếng Việt thật; báo cáo precision và recall, so sánh với cách so khớp chính xác tên.
- **Score Stability (Độ ổn định điểm):** đo lặp 5 lần trên 5 prompt với N = 1 và N = 3 lần hỏi Gemini. Mục tiêu: độ dao động với N = 3 thấp hơn rõ rệt so với N = 1 (theo lý thuyết còn khoảng 58%).
- **AIO State Classification (Phân loại trạng thái AIO):** dùng bộ file HTML mẫu gồm có AIO, không có AIO, bị chặn, trang cookie và các bố cục nguồn khác nhau. Mục tiêu: phân loại đúng 100% và đủ 9 trường hợp của bảng quyết định (AC-M3-03, AC-M3-04 của SRS).
- **Sentiment Agreement (Độ khớp nhãn sắc thái):** khoảng 100 đoạn văn tiếng Việt, hai người gán nhãn độc lập rồi phân xử thành tập chuẩn. Mục tiêu: hệ số kappa giữa LLM và tập chuẩn ≥ 0,6 và recall của nhãn negative ≥ 0,7.
- **Scoring Correctness (Độ đúng của phép tính điểm):** chạy ví dụ ở mục 4.2.5 với đủ 4 tổ hợp metric_type × with_sentiment. Mục tiêu: `aggregated_scores` bằng 83,3 / 25,0 / 46,5 / 3,5 (sai số ±0,1), và khi `with_sentiment = false` thì không có lời gọi LLM nào (AC-M3-02, AC-M3-05 của SRS).

Các test tự động đều mock Gemini, Playwright và LLM chấm sentiment. Phần đánh giá trên tập gán nhãn tay chạy riêng, không chạy trong CI.

---

## 5. Module 4 - GEO Brief Generation

### 5.1 Vấn đề cần giải quyết và mục tiêu

Về mặt kiến trúc hệ thống, Module 4 được thiết kế là một dịch vụ độc lập trong hệ thống backend, có nhiệm vụ tự động lập bản dàn ý chi tiết (GEO Content Brief) định hướng cho người viết bài (Content Writer).

Module tiếp nhận các tham số đầu vào độc lập gồm: từ khóa chính (`keyword`), chủ đề (`topic`) và danh sách từ khóa phụ tùy chọn (`subkeyword`). Danh sách từ khóa phụ có thể được người dùng nhập trực tiếp từ bên ngoài (từ các công cụ SEO như Google Search Console, Ahrefs) hoặc được tiếp nhận từ kết quả sinh câu hỏi của Module 1 khi chạy trong quy trình liên kết.

Phân hệ này giải quyết 2 bài toán nghiệp vụ then chốt:

1. **Ngăn chặn nguy cơ sai lệch thông tin khi sinh văn bản tự do:** Nếu sử dụng AI để sinh toàn văn bài viết, hệ thống đối mặt với rủi ro cao về hiện tượng bịa đặt thông tin (Hallucination), đặc biệt là các số liệu thống kê dinh dưỡng, tỷ lệ phần trăm hoặc nghiên cứu y tế không có căn cứ. Trong các ngành nghề nhạy cảm (sức khỏe, tài chính), việc đăng tải nội dung chứa số liệu do AI tự tạo sẽ gây tổn hại nghiêm trọng đến uy tín thương hiệu.
2. **Tối ưu hóa cấu trúc bài viết cho công cụ tìm kiếm AI:** Nội dung viết theo cảm tính thường thiếu các đoạn tóm tắt ngắn trực diện và bảng đối chiếu dữ liệu, làm giảm khả năng được các công cụ tìm kiếm AI (Google AI Overview, Gemini) trích xuất làm câu trả lời tóm tắt trên giao diện tìm kiếm.

Mục tiêu của Module 4 là đóng vai trò công cụ thiết kế kiến trúc nội dung, tự động sinh ra bản dàn ý chi tiết có cấu trúc rõ ràng: phân rã cây đề mục H1/H2/H3, chỉ dẫn nội dung từng phần, đoạn tóm tắt Fact 35–45 từ, hệ thống ô trống quy chuẩn để kiểm chứng số liệu, và các thành phần trình bày đặc thù (bảng so sánh, mục hỏi đáp).

### 5.2 Phương pháp và hướng tiếp cận được lựa chọn

Module 4 áp dụng phương pháp tiếp cận kỹ thuật gồm 3 trụ cột:

**1. Cơ chế vận hành độc lập và khả năng mở rộng liên kết luồng:**

- **Vận hành độc lập (Standalone Mode):** Phân hệ cung cấp API riêng biệt cho phép người dùng truyền vào keyword, topic và danh sách subkeyword tùy ý. Phân hệ tự động chuẩn hóa, loại bỏ từ khóa trùng và xây dựng bản dàn ý hoàn chỉnh mà không phụ thuộc vào bất kỳ module nào khác trong hệ thống.
- **Khả năng liên kết trong quy trình chung (Pipeline Integration Mode):** Khi hệ thống vận hành theo chuỗi liên kết tổng thể của GEO Suite (Flow 1 → 4 → 2 → 3), Module 4 có khả năng tiếp nhận danh sách câu hỏi đầu ra từ Module 1 (`fanout_queries`). Sự liên kết này được thực hiện linh hoạt bằng cách truyền mảng câu hỏi vào tham số `subkeyword`, hoặc truyền mã định danh `source_fanout_id` (UUID). Khi nhận `source_fanout_id`, hệ thống tự động truy vấn bảng `fanout_generations` trong cơ sở dữ liệu để lấy danh sách câu hỏi. Trong bản dàn ý sinh ra, trường `mapped_subqueries` tại mỗi đề mục H2/H3 sẽ ánh xạ trực tiếp các câu hỏi này vào nội dung tương ứng, bảo đảm mọi thắc mắc của người đọc đều được giải quyết trong bài viết.

**2. Cấu trúc chuẩn hóa của bản dàn ý (Brief Schema):**

Bản dàn ý được cấu trúc hóa bằng Pydantic JSON Schema, gồm các trường dữ liệu bắt buộc:

- `metadata`: Chủ đề, từ khóa chính, số lượng từ mục tiêu, đối tượng người đọc và văn phong bài viết.
- `recommended_entities`: Danh sách 3 đến 5 thực thể thông tin cốt lõi mà bài viết bắt buộc phải đề cập.
- `outline`: Cây đề mục 3 cấp (H1, H2, H3); mỗi mục có chỉ dẫn nội dung chi tiết (`content_directive`) và danh sách từ khóa/câu hỏi được ánh xạ (`mapped_subqueries`).
- `direct_answer_directive`: Chỉ thị viết đoạn tóm tắt ngắn từ 35 đến 45 từ ngay dưới tiêu đề H2 ở các mục định nghĩa hoặc thông số, tối ưu hóa cho công cụ tìm kiếm AI đọc hiểu và trích xuất.
- `data_placeholders`: Danh sách các ô trống quy chuẩn theo mẫu `[Cần điền: ...]` để người viết bài tự tra cứu từ tài liệu chính thức của doanh nghiệp và điền số liệu thực tế.
- `structural_component`: Định dạng hiển thị đặc biệt gồm bảng so sánh hoặc khung câu hỏi thường gặp.
- `uncovered_subkeywords`: Danh sách các từ khóa phụ chưa được đưa vào bài kèm lý do kỹ thuật rõ ràng.

**3. Điều kiện ngữ cảnh kích hoạt thành phần đặc thù:**

- **Bảng so sánh (`comparison_table`):** Chỉ kích hoạt khi chủ đề bài viết có từ 2 sản phẩm hoặc phương án cần so sánh đối chiếu thông số.
- **Khung câu hỏi thường gặp (`faq_accordion`):** Chỉ kích hoạt đối với các câu hỏi nhỏ về mẹo dùng, cách bảo quản hoặc xử lý sự cố thực tế không đủ dung lượng tách thành tiêu đề H2 độc lập.

### 5.3 Cơ sở khoa học, lý do lựa chọn và phân tích đánh đổi (Trade-off Analysis)

**1. Cơ sở tối ưu trích dẫn trên công cụ tìm kiếm AI:**

Nghiên cứu của Aggarwal et al. (KDD 2024) chỉ ra rằng các công cụ tìm kiếm AI có xác suất trích dẫn cao nhất đối với các nội dung có câu trả lời trực tiếp ngắn gọn ở đầu đoạn và dữ liệu được cấu trúc dưới dạng bảng đối chiếu. Việc thiết kế sẵn đoạn tóm tắt 35–45 từ và cấu trúc bảng so sánh trong dàn ý giúp gia tăng khả năng xuất hiện trong câu trả lời tổng hợp của AI.

**2. Phân tích đánh đổi giữa việc sinh dàn ý (Brief) và sinh toàn văn bài viết (Full Content):**

- Sinh toàn văn bài viết bằng AI giúp tự động hóa toàn bộ quy trình nhưng tiềm ẩn nguy cơ rất lớn về việc sai lệch số liệu thực tế và vi phạm bản quyền thông tin.
- Lựa chọn sinh bản dàn ý đặc tả giúp khai thác tối đa năng lực tổ chức logic và phân rã cấu trúc của AI, đồng thời duy trì sự kiểm soát của con người đối với tính chính xác của dữ liệu thông qua hệ thống ô trống kiểm chứng.

**3. Quy tắc bao phủ từ khóa phụ (tối thiểu 80%):** Hệ thống quy định ít nhất 80% số từ khóa phụ do người dùng nhập vào phải được phân bổ hợp lý vào dàn ý bài viết. Tỷ lệ này đảm bảo bài viết giải quyết trọn vẹn nhu cầu tìm kiếm của độc giả, đồng thời cho phép loại trừ tối đa 20% các từ khóa bị trùng lặp hoặc không phù hợp thông qua trường giải trình `uncovered_subkeywords`.

### 5.4 Phương pháp đánh giá hiệu quả (Evaluation Metrics)

Hiệu quả hoạt động của Module 4 được đo lường thông qua 3 tiêu chuẩn định lượng:

- **Subkeyword Mapping Coverage (Tỷ lệ bao phủ từ khóa phụ):** Đạt từ 80% trở lên số lượng từ khóa phụ được ánh xạ thành công vào dàn ý.
- **Schema Compliance Rate (Tỷ lệ chuẩn hóa cấu trúc):** Đạt trên 98% bản dàn ý sinh ra vượt qua khâu kiểm tra cấu trúc dữ liệu JSON trong lần gọi đầu tiên.
- **Content Writer Usability Score (Mức độ chấp thuận của người viết):** Đạt trên 90% bản dàn ý được đội ngũ biên tập nghiệm thu để viết bài mà không cần yêu cầu sinh lại.

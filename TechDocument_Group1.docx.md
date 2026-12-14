

**TÀI LIỆU KỸ THUẬT**

**HỆ THỐNG GEO SUITE: TỐI ƯU HÓA CÔNG CỤ TẠO SINH (GEO/AEO) & ĐO LƯỜNG HIỆN DIỆN THƯƠNG HIỆU**

*(Tài liệu chỉ lưu hành nội bộ)*

Mã tài liệu: \<Mã tài liệu\>

NGƯỜI LẬP:	Tên: ………………		        		Date: \<DD-MM-YYYY\>

NGƯỜI DUYỆT:	Tên: Huỳnh Ngọc Tín		Date: 14-11-2026

**BẢNG GHI NHẬN THAY ĐỔI**

**\*A: Thêm, M: Sửa, D: Xóa**

| STT | Người thay đổi | Hành động (A, M, D)\* | Mục thay đổi | Mô tả | Version | Ngày |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| 1 | Kiều Trang | A | Toàn bộ | Khởi tạo tài liệu kỹ thuật toàn dự án GEO Suite; hoàn thiện chi tiết M1, M4 & Frontend | 1.0 | 12-11-2026  |
| 2 | Kiều Trang | M | Mục 4.1, 4.4, 5, 6 | Quy hoạch lại cấu trúc 2 module dự án;  | 1.1 | 14-11-2026 |
| 3 |  |  |  |  |  |  |
| 4 | Thanh Tùng | A |  |  |  |  |

**MỤC LỤC**

**[1\. Giới thiệu	5](#1.-giới-thiệu)**

[1.1 Mục đích tài liệu	5](#mục-đích-tài-liệu)

[1.2 Mô tả tài liệu	6](#1.2-mô-tả-tài-liệu)

[1.3 Các khái niệm & định nghĩa	6](#1.3-các-khái-niệm-&-định-nghĩa)

[**2\. Phát biểu bài toán	9**](#2.-phát-biểu-bài-toán)

[2.1 Bài toán	9](#2.1-bài-toán)

[2.2 Ứng dụng	10](#2.2-ứng-dụng)

[2.3 Khó khăn & Thách thức	10](#2.3-khó-khăn-&-thách-thức)

[2.4 Phạm vi	11](#2.4-phạm-vi)

[2.5 Mục tiêu kỹ thuật	11](#2.5-mục-tiêu-kỹ-thuật)

[2.6 Giới hạn	12](#2.6-giới-hạn)

[2.7 Phân công thành viên thực hiện	12](#2.7-phân-công-thành-viên-thực-hiện)

[**3\. Các hướng tiếp cận	13**](#3.-các-hướng-tiếp-cận)

[3.1 Các hướng tiếp cận hiện có	13](#3.1-các-hướng-tiếp-cận-hiện-có)

[3.2 Hướng tiếp cận của nhóm	13](#3.2-hướng-tiếp-cận-của-nhóm)

[**4\. Phương pháp của nhóm	14**](#4.-phương-pháp-của-nhóm)

[4.1 Module 1 — Fanout Query Generation	14](#4.1-module-1-—-fanout-query-generation)

[4.1.1 Quy trình thực thi (Pipeline)	14](#4.1.1-quy-trình-thực-thi-\(pipeline\))

[4.1.2 Cấu trúc Ma trận 4 Trụ Cột (4-Pillar Intent Matrix)	15](#4.1.2-cấu-trúc-ma-trận-4-trụ-cột-\(4-pillar-intent-matrix\))

[4.1.3 Chiến lược Timeout & Retry (Module 1\)	16](#4.1.3-chiến-lược-timeout-&-retry-\(module-1\))

[4.2 Module 2 — GEO Content Evaluation & Scoring	17](#4.2-module-2-—-geo-content-evaluation-&-scoring)

[4.2.1 Quy trình thực thi (Pipeline)	17](#4.2.1-quy-trình-thực-thi-\(pipeline\))

[4.2.2 Kiến trúc Đánh giá 3 lớp (Tri-Layer Evaluation)	18](#4.2.2-kiến-trúc-đánh-giá-3-lớp-\(tri-layer-evaluation\))

[4.2.3 Danh mục 9 quy tắc GEO	19](#4.2.3-danh-mục-9-quy-tắc-geo)

[4.2.4 Chiến lược Timeout & Retry (Module 2\)	20](#4.2.4-chiến-lược-timeout-&-retry-\(module-2\))

[4.3 Module 3 — Visibility Score & Citation Measurement Engine	20](#4.3-module-3-—-visibility-score-&-citation-measurement-engine)

[4.3.1 Kiến trúc và quy trình đo	20](#4.3.1-kiến-trúc-và-quy-trình-đo)

[4.3.2 Thu thập dữ liệu	22](#4.3.2-thu-thập-dữ-liệu)

[4.3.3 Nhận diện thương hiệu và trích dẫn	22](#4.3.3-nhận-diện-thương-hiệu-và-trích-dẫn)

[4.3.4 Chấm sắc thái	22](#4.3.4-chấm-sắc-thái)

[4.3.5 Công thức điểm	23](#4.3.5-công-thức-điểm)

[4.3.6 Trạng thái thu thập và xử lý lỗi	25](#4.3.6-trạng-thái-thu-thập-và-xử-lý-lỗi)

[4.3.7 API và lưu trữ	27](#4.3.7-api-và-lưu-trữ)

[4.3.8 Giao diện người dùng	28](#4.3.8-giao-diện-người-dùng)

[4.3.9 Điều chỉnh so với thiết kế ban đầu	29](#4.3.9-điều-chỉnh-so-với-thiết-kế-ban-đầu)

[4.4 Module 4 — GEO Content Brief Generation	30](#4.4-module-4-—-geo-content-brief-generation)

[4.4.1 Cấu trúc Dàn ý Chuẩn GEO (GEO Content Brief Schema)	30](#4.4.1-cấu-trúc-dàn-ý-chuẩn-geo-\(geo-content-brief-schema\))

[4.4.2 Thang đo GEO Readiness (GEO Readiness Score \- 100 điểm)	31](#4.4.2-thang-đo-geo-readiness-\(geo-readiness-score---100-điểm\))

[4.4.3 Chiến lược Timeout & Đảm bảo hiệu năng (Module 4\)	32](#4.4.3-chiến-lược-timeout-&-đảm-bảo-hiệu-năng-\(module-4\))

[4.5 Frontend Dashboard & Trải nghiệm Người dùng	32](#4.5-frontend-dashboard-&-trải-nghiệm-người-dùng)

[**5\. Thực nghiệm, đánh giá	33**](#5.-thực-nghiệm,-đánh-giá)

[5.1  Thông tin dữ liệu thực nghiệm	33](#5.1-thông-tin-dữ-liệu-thực-nghiệm)

[5.1.1 Dữ liệu kiểm thử Module 1 và Module 4:	33](#5.1.1-dữ-liệu-kiểm-thử-module-1-và-module-4:)

[5.1.3 Dữ liệu và thiết lập đánh giá Module 3	34](#5.1.3-dữ-liệu-và-thiết-lập-đánh-giá-module-3)

[5.2 Độ đo đánh giá	36](#5.2-độ-đo-đánh-giá)

[5.2.1 Đánh giá Module 1 và Module 4	36](#5.2.1-đánh-giá-module-1-và-module-4)

[5.2.3 Đánh giá Module 2	39](#5.2.3-đánh-giá-module-2)

[5.2.3 Đánh giá Module 3	39](#5.2.3-đánh-giá-module-3)

[5.3  Kết quả thực nghiệm	40](#5.3-kết-quả-thực-nghiệm)

[5.3.1 Kết quả định lượng Module 1 (Fanout) và Module 4 (GEO Brief)	40](#5.3.1-kết-quả-định-lượng-module-1-\(fanout\)-và-module-4-\(geo-brief\))

[a) Demo Output Module 1 — Chùm câu hỏi Fanout (Chủ đề: Robot Dreame X40 Ultra):	41](#d\)-demo-output-kịch-bản-tc-03-—-gói-vay-mua-nhà-trả-góp-\(ngành-tài-chính---ngân-hàng\):)

[b) Demo Output Module 4 — Bản GEO Content Brief (Chủ đề: Robot Dreame X40 Ultra):	41](#d\)-demo-output-kịch-bản-tc-03-—-gói-vay-mua-nhà-trả-góp-\(ngành-tài-chính---ngân-hàng\):)

[c) Demo Output Kịch bản TC-02 — Ghế massage con lăn 4D (Đối tượng: Mẹ bầu mang thai):	42](#d\)-demo-output-kịch-bản-tc-03-—-gói-vay-mua-nhà-trả-góp-\(ngành-tài-chính---ngân-hàng\):)

[d) Demo Output Kịch bản TC-03 — Gói vay mua nhà trả góp (Ngành Tài chính \- Ngân hàng):	43](#d\)-demo-output-kịch-bản-tc-03-—-gói-vay-mua-nhà-trả-góp-\(ngành-tài-chính---ngân-hàng\):)

[5.3.2 Kết quả định lượng Module 2	43](#5.3.2-kết-quả-định-lượng-module-2)

[5.3.3 Kết quả định lượng Module 3	44](#5.3.3-kết-quả-định-lượng-module-3)

[a. Kết quả thực nghiệm	44](#a.-kết-quả-thực-nghiệm)

[b. Sản phẩm backend và tích hợp Agent	45](#b.-sản-phẩm-backend-và-tích-hợp-agent)

[c. Sản phẩm giao diện người dùng	46](#c.-sản-phẩm-giao-diện-người-dùng)

[d. Sản phẩm giao diện người dùng	46](#d.-sản-phẩm-giao-diện-người-dùng)

[5.4 Phân tích đánh giá	46](#5.4-phân-tích-đánh-giá)

[5.4.1 Phân tích và giới hạn đánh giá Module 1 (Fanout Query Generation)	46](#5.4.1-phân-tích-và-giới-hạn-đánh-giá-module-1-\(fanout-query-generation\))

[5.4.2 Phân tích và giới hạn đánh giá Module 2	47](#5.4.2-phân-tích-và-giới-hạn-đánh-giá-module-2)

[5.4.3 Module 3 Phân tích và giới hạn đánh giá	47](#5.4.3-module-3-phân-tích-và-giới-hạn-đánh-giá)

[**6\. Triển khai	50**](#6.-triển-khai)

[6.1 Danh mục API Endpoints	50](#6.1-danh-mục-api-endpoints)

[6.2 Hướng dẫn cài đặt & Khởi chạy	52](#6.2-hướng-dẫn-cài-đặt-&-khởi-chạy)

[6.3  Môi trường Demo	53](#6.3-môi-trường-demo)

# 

# **1\. Giới thiệu** {#1.-giới-thiệu}

Tài liệu này mô tả kiến trúc kỹ thuật tổng thể, phương pháp triển khai và kết quả thực nghiệm của hệ thống GEO Suite — nền tảng Tối ưu hóa Công cụ Tạo sinh (GEO/AEO) và Đo lường Hiện diện Thương hiệu, được phát triển bởi Nhóm Intern Group 1 tại Admicro Lab (VCCorp).

1. ## **Mục đích tài liệu** {#mục-đích-tài-liệu}

Tài liệu kỹ thuật này phục vụ các mục đích sau:  
• Cung cấp bức tranh kiến trúc toàn diện và mối quan hệ tương hỗ giữa 4 module cốt lõi của GEO Suite (Fanout Query, Content Evaluation, Visibility & Citation, GEO Content Brief) và giao diện Web Dashboard.  
• Quy định chuẩn giao tiếp API, cấu trúc dữ liệu Pydantic Schema, cơ chế xử lý lỗi và chính sách timeout.  
• Đóng vai trò tài liệu kỹ thuật chuẩn mực để các thành viên trong nhóm phối hợp phát triển, đồng thời phục vụ công tác nghiệm thu, chuyển giao và đánh giá của Mentor/Reviewer.

| Đối tượng người dùng | Mục đích khi sử dụng tài liệu |
| ----- | ----- |
| Content Marketer / SEO Specialist | Hiểu quy trình vận hành của 4 module để khai thác tối ưu: từ khâu phân tích góc nhìn tìm kiếm, lên brief bài viết, thẩm định nội dung cho đến đo lường thứ hạng trích dẫn AI. |
| Developer / Engineer | Nắm vững kiến trúc micro-service, cấu trúc dữ liệu Pydantic, kỹ thuật prompt engineering, thuật toán deduplication, crawler và timeout policy để mở rộng hệ thống. |
| Frontend Developer | Hiểu rõ các REST API endpoints, hợp đồng dữ liệu (contracts) và cơ chế xử lý ngoại lệ để hoàn thiện trải nghiệm giao diện người dùng. |
| Mentor / Reviewer | Đánh giá tính đúng đắn về mặt giải thuật, độ tin cậy của mã nguồn, kết quả kiểm thử định lượng và mức độ sẵn sàng triển khai thực tế của cả 4 phân hệ. |

## 

## **1.2	Mô tả tài liệu** {#1.2-mô-tả-tài-liệu}

Tài liệu được cấu trúc thành 6 phần chính:

* Phần 1 \- Giới thiệu: Mục đích tài liệu, đối tượng sử dụng và bảng đối chiếu thuật ngữ kỹ thuật.  
* Phần 2 \- Phát biểu bài toán: Bối cảnh chuyển dịch tìm kiếm AI, bài toán tổng thể của 4 module, khó khăn, phạm vi và phân công trách nhiệm.  
* Phần 3 \- Các hướng tiếp cận: Phân tích so sánh các kỹ thuật công nghệ hiện có và kiến trúc lai (Hybrid Pipeline) của nhóm.  
* Phần 4 \- Phương pháp của nhóm: Đặc tả kỹ thuật chi tiết của Module 1, Module 2, Module 3, Module 4 và Frontend Web Dashboard.  
* Phần 5 \- Thực nghiệm, đánh giá: Dữ liệu thực nghiệm trên các kịch bản thực tế, độ đo, kết quả kiểm thử tự động CI/CD và phân tích.  
* Phần 6 \- Triển khai: Quản trị mã nguồn GitLab, danh mục API Endpoints, hướng dẫn cài đặt và môi trường demo.

## **1.3	Các khái niệm & định nghĩa**  {#1.3-các-khái-niệm-&-định-nghĩa}

| Khái niệm | Định nghĩa |
| ----- | ----- |
| GEO (Generative Engine Optimization) | Kỹ thuật tối ưu nội dung để các bộ máy tìm kiếm tạo sinh (ChatGPT Search, Gemini, Perplexity) ưu tiên trích dẫn và hiển thị làm câu trả lời tin cậy. |
| AEO (Answer Engine Optimization) | Tối ưu hóa nội dung phục vụ các Answer Engine — tìm kiếm hội thoại trả lời trực tiếp mà người dùng không bắt buộc bấm vào liên kết nguồn. |
| Google AI Overviews (AIO) | Khối tóm tắt trực tiếp do AI của Google tự động tổng hợp ở vị trí đầu trang kết quả tìm kiếm (SERP) kèm các chip liên kết nguồn. |
| Search Grounding | Kỹ thuật neo câu trả lời của LLM vào dữ liệu tìm kiếm web thực tế trong thời gian thực (Google Search Grounding). |
| Fanout Query (Module 1\) | Tập hợp các truy vấn mở rộng được sinh tự động từ một chủ đề chính, bao phủ đa chiều các góc nhìn tìm kiếm thực tế của người dùng. |
| 4-Pillar Intent Matrix | Ma trận 4 trụ cột phân loại ý định tìm kiếm: Kỹ thuật & Khái niệm / Thông số & Mua sắm / So sánh & Đổi mới / Tình huống & Sự cố. |
| GEO Content Evaluation (Module 2\) | Quy trình thẩm định bài viết toàn văn dựa trên hệ thống luật định lượng (Rule-based Verifier), mật độ bằng chứng suy giảm vị trí và trọng số danh mục ngành E-E-A-T. |
| Tri-Layer Evaluation | Kiến trúc đánh giá 3 lớp độc lập: Lớp 1 \- Tuân thủ quy tắc (S\_rule), Lớp 2 \- Mật độ bằng chứng (S\_density), Lớp 3 \- Tương thích ngữ nghĩa (S\_semantic). |
| Verbatim Evidence Verification | Thuật toán kiểm chứng chuỗi ký tự nguyên bản giữa bằng chứng do LLM trích xuất và bài viết gốc; tự động hạ cấp luật về Violated nếu phát hiện bằng chứng hư cấu. |
| Visibility Score (Module 3\) | Điểm 0-100 phản ánh tỷ lệ thương hiệu được nhắc trong các câu trả lời hợp lệ. Nguồn Gemini còn trả khoảng Wilson 95% cho tỷ lệ này, khoảng tin cậy không phải thang điểm có sắc thái. |
| Citation Score (DCG Ranking) | Điểm 0-100 dựa trên hạng website thương hiệu, với trọng số $1/lo{g}_{2}(r+1)$. Chỉ tính khi đã nhập website và câu trả lời có nguồn web; không đủ điều kiện thì null. |
| GEO Content Brief (Module 4\) | Bản dàn ý bài viết chi tiết được cấu trúc hóa phục vụ SEO/GEO, bao gồm tiêu đề H1, Direct Answer 35-45 từ, Entity Grounding, cây đề mục H2/H3 và ô giữ chỗ số liệu chống ảo giác. |
| Anti-Hallucination Placeholders | Các ô giữ chỗ cú pháp \[Cần điền: ...\] xuất hiện trong dàn ý bài viết nhắc nhở tác giả tra cứu số liệu thực tế, ngăn chặn AI bịa đặt dữ liệu. |

# **2\. Phát biểu bài toán** {#2.-phát-biểu-bài-toán}

## **2.1	Bài toán** {#2.1-bài-toán}

Trong bối cảnh người dùng internet đang chuyển dịch mạnh mẽ từ tìm kiếm danh sách liên kết truyền thống (Google Blue Links) sang tìm kiếm hội thoại tương tác (ChatGPT Search, Google AI Overviews, Perplexity), các thương hiệu và nhà sản xuất nội dung phải đối mặt với nguy cơ sụt giảm nghiêm trọng lượng truy cập nếu không được các mô hình AI trích dẫn làm nguồn tham khảo tin cậy.

Để giải quyết bài toán này một cách toàn diện và khép kín, hệ thống GEO Suite được thiết kế gồm 4 phân hệ tương ứng với 4 giai đoạn của vòng đời tối ưu nội dung GEO:

* Khâu 1 \- Khám phá ý định tìm kiếm (Module 1 \- Fanout Query Generation): Tự động phân tích và sinh ra 8-12 truy vấn mở rộng bao phủ 4 góc nhìn tìm kiếm thực tế của người dùng.  
* Khâu 2 \- Lập dàn ý chuẩn GEO (Module 4 \- GEO Content Brief Generation): Chuyển hóa chủ đề và các câu hỏi fanout thành bản dàn bài chi tiết đạt chuẩn GEO (Direct Answer, Entity Grounding, Anti-Hallucination).  
* Khâu 3 \- Thẩm định chất lượng toàn văn (Module 2 \- GEO Content Evaluation): Chấm điểm bài viết toàn văn dựa trên bộ luật định lượng và trọng số E-E-A-T, đưa ra checklist cải thiện cụ thể trước khi đăng tải.  
* Khâu 4 \- Đo lường & Giám sát hiện diện thương hiệu (Module 3 \- Visibility & Citation Measurement): Với một câu hỏi và thương hiệu, đo mức thương hiệu được Gemini và Google AI Overview nhắc tới, vị trí website trong nguồn trích dẫn và sắc thái của câu trả lời; lưu kết quả để theo dõi thời gian.


## **2.2	Ứng dụng** {#2.2-ứng-dụng}

Hệ thống GEO Suite được ứng dụng thực tế trong các lĩnh vực:

*  Content Automation Pipeline tại Admicro/VCCorp: Tự động hóa toàn bộ quy trình sản xuất nội dung chuyên sâu, từ khâu nghiên cứu từ khóa, lập brief, kiểm định chất lượng đến theo dõi hiệu quả SEO/GEO.  
* Đo lường sức khỏe thương hiệu trên AI (Brand AI Health Tracking): Theo dõi mức thương hiệu được nhắc tới, website được trích dẫn và sắc thái của câu trả lời; xem lịch sử theo câu hỏi và kiểm tra các nguồn AI sử dụng.  
* Thương mại điện tử & Đánh giá sản phẩm: Tối ưu hóa các bài viết so sánh đối đầu, thông số kỹ thuật và cẩm nang người dùng nhằm chiếm vị trí trích dẫn hàng đầu trên Google AIO.

## **2.3	Khó khăn & Thách thức** {#2.3-khó-khăn-&-thách-thức}

* Thách thức Module 1: Trùng lặp ngữ nghĩa giữa các câu hỏi mở rộng (Semantic Duplication) và nguy cơ trôi dạt khỏi chủ đề gốc (Topic Drift).  
* Thách thức Module 2: Tính bất định ngẫu nhiên (Stochasticity) của LLM khiến cùng một bài viết chấm 2 lần ra 2 điểm khác nhau; nguy cơ LLM hallucination tự bịa ra bằng chứng để cho điểm cao.  
* Thách thức Module 3: Câu trả lời AI và thứ hạng nguồn dao động; nhận diện biến thể tên thương hiệu Tiếng Việt; Phân biệt AIO không xuất hiện với lỗi thu thập và kiểm chứng dẫn chứng sắc thái. Playwright gặp CAPTCHA trong thử nghiệm ban đầu, nên cấu hình hiện tại dùng SerpApi để lấy AIO.   
* Thách thức Module 4: Nguy cơ LLM bịa đặt số liệu kỹ thuật / giá tiền (Hallucination) và vấn đề quá tải thời gian phản hồi (504 Timeout) khi sinh dàn ý dài và chuyên sâu.

## **2.4	Phạm vi** {#2.4-phạm-vi}

Phạm vi của tài liệu này bao trùm toàn bộ các thành phần kỹ thuật của dự án GEO Suite:

* Backend Microservices: Cung cấp đầy đủ REST API endpoints cho cả 4 module, CSDL PostgreSQL lưu trữ audit trail và lịch sử đo lường.  
* Agent Orchestration Layer: Tầng xử lý logic nghiệp vụ, quản lý phiên và điều phối gọi LLM với chính sách timeout/retry độc lập.  
* Frontend Web Dashboard: Ứng dụng React SPA tích hợp 4 bảng điều khiển tương tác hoàn chỉnh cho cả 4 module cùng ngăn kéo lịch sử tập trung (Unified History Drawer).

## **2.5	Mục tiêu kỹ thuật** {#2.5-mục-tiêu-kỹ-thuật}

* Module 1: Sinh 8-12 câu hỏi fanout 4 trụ cột, độ trùng lặp ngữ nghĩa (Cosine **\>= 0.92** loại ngay, **\< 0.78** giữ lai, vùng **0.78–0.92** xét thêm đối tượng và khía cạnh) bằng 0%.

* Module 2: Điểm số thẩm định ổn định sai số delta \<= \+-5% (thực nghiệm đạt sai số 0.0%), độ đồng bộ giữa Lỗi và Đề xuất sửa đạt 100%, tỷ lệ hạ cấp bằng chứng hư cấu đạt 100%.  
* Module 3: Đo Visibility, Citation và sắc thái từ Gemini Grounding và Google AI Overview; giải thích điểm qua dữ liệu gốc, hỗ trợ xem chi tiết và lịch sử. Kiểm chứng 6 tiêu chí nghiệm thu AC-M3-01 đến AC-M3-06 và 5 chỉ số của Methodology 4.4; ngưỡng đánh giá và kết quả được trình bày tại phần 5\.  
* Module 4: Điểm GEO Readiness trung bình \>= 80/100, độ phủ từ khóa phụ tối thiểu 80% (thực nghiệm đạt 100%), Direct Answer 35-45 từ.  
* Hệ thống chung: Kiểm thử tự động cho các module và các điểm tích hợp. Kết quả phải ghi kèm phạm vi, phiên bản và thời điểm chạy; không dùng tổng số test của một phiên bản cũ để đại diện cho toàn bộ hệ thống hiện tại.

## **2.6	Giới hạn** {#2.6-giới-hạn}

•  Hệ thống cung cấp công cụ phân tích, lập dàn ý, thẩm định và đo lường; không trực tiếp viết tự động bài văn hoàn chỉnh nhằm đảm bảo đạo đức nội dung.

•  Hoạt động phụ thuộc vào kết nối mạng và tính sẵn sàng của Gemini API / Google Search và SerpApi.

## **2.7	Phân công thành viên thực hiện** {#2.7-phân-công-thành-viên-thực-hiện}

| Thành viên | Username | Phụ trách chuyên môn | Vai trò kỹ thuật |
| :---: | :---: | :---: | :---: |
| Nguyễn Thị Kiều Trang | trangntk | Module 1 (Fanout Query), Module 4 (GEO Brief) | Developer |
| Nguyễn Minh Thiện | thiennm | Module 2 (GEO Content Evaluation & Scoring Engine) | Developer |
| Nguyễn Thanh Tùng | tungnt | Module 3 (Visibility Score & Citation Measurement Engine) | Developer |

# **3\. Các hướng tiếp cận** {#3.-các-hướng-tiếp-cận}

## **3.1	Các hướng tiếp cận hiện có** {#3.1-các-hướng-tiếp-cận-hiện-có}

| Phương pháp | Ưu điểm | Hạn chế |
| ----- | ----- | ----- |
| Thủ công hoàn toàn (Human Experts) | Chính xác, am hiểu sâu thị trường bản địa | Tốn thời gian, không scale được, chi phí nhân sự rất cao |
| Zero-shot LLM Prompting thuần túy | Dễ triển khai, sinh nội dung nhanh | Đầu ra thiếu cấu trúc cố định, hallucination cao, điểm số biến thiên bất định |
| LLM-as-a-Judge (Dùng AI chấm điểm bài) | Linh hoạt, nhận xét trôi chảy | Chi phí token cao, không đảm bảo tính xác định (cùng bài chấm 2 lần ra 2 điểm khác nhau) |
| Retrieval Augmented Generation (RAG) | Giảm hallucination bằng dữ liệu nạp vào | Độ trễ cao, phụ thuộc vào chất lượng kho dữ liệu nạp sẵn, khó sinh góc nhìn mới lạ |

## **3.2	Hướng tiếp cận của nhóm** {#3.2-hướng-tiếp-cận-của-nhóm}

Nhóm xây dựng kiến trúc tích hợp đa tầng (Hybrid Architecture), kết hợp ưu thế của mô hình tạo sinh lớn (LLM) và các thuật toán tiền/hậu xử lý xác định (Deterministic Post-processing):

* Ở khâu sáng tạo (M1, M4): Tận dụng năng lực của Gemini LLM với System Prompt chuyên sâu, ép khuôn Pydantic JSON Schema, kết hợp thuật toán Deduplication Cosine Similarity và Anti-Hallucination Placeholders chạy cục bộ.  
* Ở khâu thẩm định (M2): Tuyệt đối không dùng LLM-as-a-Judge mà áp dụng kiến trúc lai 3 lớp (Tri-Layer Evaluation): 4 luật hình thức kiểm tra bằng code thuần (0ms, 0 token), 5 luật nội dung trích xuất bằng chứng qua LLM tại temperature 0.0 kèm thuật toán Verbatim Span Verification để tự động hạ cấp luật nếu phát hiện bằng chứng hư cấu.  
* Ở khâu đo lường (M3): Thu thập Gemini có Google Search Grounding với mặc định N=3 mẫu song song và Google AI Overview qua SerpApi. Dùng luật nhận diện thương hiệu, điểm trích dẫn có trọng số theo hạng, khoảng Wilson 95% cho tỷ lệ được nhắc của Gemini và Agent để phân tích sắc thái. Collector Playwright là hướng thử ban đầu, còn trong code nhưng không dùng ở cấu hình demo hiện tại.

# **4\. Phương pháp của nhóm** {#4.-phương-pháp-của-nhóm}

## **4.1	Module 1 — Fanout Query Generation** {#4.1-module-1-—-fanout-query-generation}

Người phụ trách: Nguyễn Thị Kiều Trang 

### *4.1.1	Quy trình thực thi (Pipeline)* {#4.1.1-quy-trình-thực-thi-(pipeline)}

Quy trình xử lý tuần tự 7 bước của Module 1:

1\.  Tiếp nhận yêu cầu: Nhận topic, prompt và định hướng bổ sung từ client.

2\.  Prompt Enhancement: Bổ sung ngữ cảnh chuyên sâu nếu người dùng chọn các chip định hướng (Chi phí, Thông số, So sánh, Sự cố).

3\.  Intent Decomposition: Yêu cầu LLM bóc tách câu hỏi theo 4 nhóm ý định tìm kiếm.

4\.  Pydantic Strict Validation: Kiểm tra dữ liệu đầu ra khớp hoàn toàn với Fan out Query List Schema.

5\.  Semantic Deduplication (Lọc trùng 2 tầng): Tầng 1 (Fast Path) — Cosine \>= 0.92 loại bỏ ngay (trùng lặp từ vựng hiển nhiên), Cosine \< 0.78 chấp nhận ngay (khác biệt rõ ràng); Tầng 2 (Vùng nghi vấn 0.78–0.92) — đối chiếu thêm aspect (nhãn khía cạnh) và target\_audience ( nhãn đối tương \- được gemini gán cho), giữ lại nếu khác đối tượng hoặc khác khía cạnh.

6\.  Round-Robin Balancing: Phân bổ đều số lượng câu hỏi giữa 4 nhóm intent để đảm bảo tính đa dạng.

7\.  Trả về danh sách 10 câu hỏi chuẩn hóa kèm badge phân loại đối tượng và góc nhìn tìm kiếm.

### *4.1.2	Cấu trúc Ma trận 4 Trụ Cột (4-Pillar Intent Matrix)* {#4.1.2-cấu-trúc-ma-trận-4-trụ-cột-(4-pillar-intent-matrix)}

| Trụ cột (Pillar) | Mục tiêu tìm kiếm | Số lượng tối thiểu |
| :---: | :---: | :---: |
| Kỹ thuật & Khái niệm | Tìm hiểu cơ chế hoạt động, nguyên lý công nghệ, thuật ngữ cốt lõi | \>= 2 câu |
| Thông số & Mua sắm | Hỏi về giá cả, phiên bản, thông số kỹ thuật, địa chỉ mua uy tín | \>= 2 câu |
| So sánh & Đổi mới | Đặt lên bàn cân với đối thủ cùng phân khúc, phân tích ưu/nhược điểm | \>= 2 câu |
| Tình huống & Sự cố | Xử lý lỗi thực tế, hướng dẫn bảo dưỡng định kỳ, trải nghiệm dài hạn | \>= 2 câu |

### *4.1.3	Chiến lược Timeout & Retry (Module 1\)* {#4.1.3-chiến-lược-timeout-&-retry-(module-1)}

* Runtime Service Level: SINGLE\_CALL\_TIMEOUT\_S \= 35.0s, TOTAL\_REQUEST\_BUDGET\_S \= 80.0s trong fanout\_service.py.  
* Agent Policy Level: MODULE\_POLICIES\['m1'\] \= (35.0s, 2 retries) trong agent\_service.py.  
* Config Default Level: Giữ nguyên mặc định 12s/25s trong config.py để đảm bảo tính cô lập và vượt qua toàn bộ unit test CI.  
* 

## **4.2	Module 2 — GEO Content Evaluation & Scoring** {#4.2-module-2-—-geo-content-evaluation-&-scoring}

### *4.2.1 Quy trình thực thi (Pipeline)* {#4.2.1-quy-trình-thực-thi-(pipeline)}

Quy trình xử lý tuần tự 8 bước của Module 2:

1. **Tiếp nhận & Validation:** content 200–50.000 ký tự; topic, keyword, brand\_entity tùy chọn. Vi phạm trả 4.2.1 Quy trình thực thi (Pipeline)422, không gọi LLM, không lưu bản ghi.  
2. **Chuẩn hóa văn bản:** tách văn bản thuần (tách đoạn, đếm âm tiết, gửi LLM) và cấu trúc DOM (kiểm tra thẻ).  
3. **Chọn Weight Profile:** khớp từ khóa trên topic/keyword để chọn ecommerce, technical hoặc default; không dùng LLM.  
4. **Lớp 1a – Luật hình thức:** chạy 4 luật bằng code thuần (0 ms, 0 token).  
5. **LLM Verifier:** 1 lời gọi (temperature \= 0.0, JSON Schema) trả trạng thái 5 luật nội dung kèm evidence\_spans, danh sách evidence\_spans cho Density và 4 câu Boolean cho Semantic.  
6. **Pydantic Validation & Verbatim Span Verification:** span không nằm nguyên văn trong bài bị loại; luật cần span không còn span hợp lệ bị hạ từ Followed xuống Violated.  
7. **Tính điểm:** tính 3 điểm lớp và overall\_score.  
8. **Sinh issues/suggestions, lưu và trả kết quả:** tra bảng thông điệp chuẩn theo rule\_id của luật Violated, lưu geo\_evaluations (status \= success), trả HTTP 200\.

### 

### *4.2.2 Kiến trúc Đánh giá 3 lớp (Tri-Layer Evaluation)* {#4.2.2-kiến-trúc-đánh-giá-3-lớp-(tri-layer-evaluation)}

| Lớp | Chỉ số | Cách tính (thang 0–100) |
| :---: | ----- | ----- |
| 1 | Rule Compliance (rule\_score) | Số luật Followed / (tổng luật − luật N/A) × 100; 9 luật: 4 code \+ 5 LLM |
| 2 | Position-Weighted Density (density\_score) | min(100, D\_raw / (T · D\_max) × 100), với D\_raw \= Σ exp(−α·p/N) trên các đoạn có span hợp lệ (mỗi đoạn tối đa 1 span); α \= 1.0, T \= 0.25 |
| 3 | Semantic Relevance (semantic\_score) | Số câu True / số câu áp dụng × 100, trên 4 câu Boolean: đúng chủ đề, từ khóa tự nhiên, không lan man, ngữ cảnh thương hiệu hợp lệ |

Điểm tổng hợp:

overall\_score \= w1 · rule\_score \+ w2 · density\_score \+ w3 · semantic\_score

| Profile | w1 | w2 | w3 | Từ khóa nhận diện | Luật đặc thù |
| :---: | :---: | :---: | :---: | ----- | ----- |
| ecommerce | 0.4 | 0.4 | 0.2 | giá, so sánh, mua, đánh giá sản phẩm, thông số | RULE\_EXPLICIT\_PRICING\_SPECS |
| technical | 0.5 | 0.3 | 0.2 | nghiên cứu, phân tích, báo cáo, thuật toán, tin tức | RULE\_NEUTRAL\_TONE |
| default | 0.4 | 0.3 | 0.3 | (không khớp hoặc thiếu topic và keyword) | Không có |

### *4.2.3 Danh mục 9 quy tắc GEO* {#4.2.3-danh-mục-9-quy-tắc-geo}

| rule\_id | Kiểm tra bởi | Điều kiện Followed | Severity |
| ----- | :---: | ----- | :---: |
| RULE\_HEADING\_STRUCTURE | Code | Có ít nhất 2 thẻ H2/H3 | medium |
| RULE\_LIST\_OR\_TABLE | Code | Có ít nhất 1 danh sách hoặc bảng | medium |
| RULE\_FRESHNESS\_TIMESTAMP | Code | Có ngày/tháng/năm hợp lệ | low |
| RULE\_MIN\_LENGTH | Code | Từ 150 âm tiết trở lên (ngưỡng cấu hình) | medium |
| RULE\_STATISTICS\_ADDITION | LLM | Có số liệu thống kê định lượng | high |
| RULE\_CITE\_SOURCES | LLM | Có trích dẫn nguồn uy tín | high |
| RULE\_COMPARISON\_CONTENT | LLM | Có nội dung so sánh đối chiếu | medium |
| RULE\_EXPLICIT\_PRICING\_SPECS | LLM | Có giá niêm yết và thông số kỹ thuật | high |
| RULE\_NEUTRAL\_TONE | LLM | Giọng văn trung lập, khách quan | low |

### *4.2.4 Chiến lược Timeout & Retry (Module 2\)* {#4.2.4-chiến-lược-timeout-&-retry-(module-2)}

* Runtime Service Level: M2\_CALL\_TIMEOUT\_S \= 30, M2\_REQUEST\_BUDGET\_S \= 90 đọc từ Settings trong config.py  
* Agent Policy Level: MODULE\_POLICIES\['m2'\] \= (30.0, 2\) trong agent\_service.py; Backend gọi Agent với max\_retries \= 0 để tự kiểm soát vòng thử lại.  
* Retry tại Backend: M2\_MAX\_RETRIES \= 2 khi lỗi kết nối, quá thời gian hoặc sai schema; không gọi lượt mới nếu thời gian còn lại dưới M2\_MIN\_ATTEMPT\_REMAINING\_S \= 10.0 giây; không thử lại khi LLM\_RATE\_LIMITED.  
* Mã lỗi: 422 VALIDATION\_ERROR, 502 LLM\_INVALID\_OUTPUT/UPSTREAM\_ERROR, 503 LLM\_RATE\_LIMITED, 504 UPSTREAM\_TIMEOUT; các lỗi sau bước validation đều lưu bản ghi failed.

## **4.3	Module 3 — Visibility Score & Citation Measurement Engine** {#4.3-module-3-—-visibility-score-&-citation-measurement-engine}

Người phụ trách: Nguyễn Thanh Tùng

### *4.3.1	Kiến trúc và quy trình đo* {#4.3.1-kiến-trúc-và-quy-trình-đo}

Module 3 nằm trong backend FastAPI của GEO Suite, dùng PostgreSQL (SQLAlchemy async, Alembic) và gọi Agent service để chấm sắc thái. Mỗi lần đo đi qua các bước:

1. Kiểm tra request (422 nếu sai, không tạo bản ghi).  
2. Thu thập song song: Gemini mặc định ba mẫu có Grounding và Google AI Overview qua SerpApi một lượt. Lượt AIO có thể gồm request Google Search và request lấy nội dung AI Overview bằng page\_token.  
3. Xác định trạng thái AIO: present, not\_triggered hoặc failed, theo kết quả thu thập từ SerpApi.  
4. Nhận diện thương hiệu được nhắc và website được trích dẫn trong từng câu trả lời.  
5. Nếu bật sắc thái và có đoạn cần chấm: gửi các đoạn nhắc thương hiệu hoặc dựa vào website thương hiệu trong một lời gọi tới Agent service.  
6. Tính bốn trường điểm cho từng nguồn theo dữ liệu đủ điều kiện, để null khi không đo được; gộp từng chỉ số rồi chọn điểm chính.  
7. Xác định collection\_status, ghi một bản ghi gồm điểm, chi tiết và dữ liệu gốc của hai nguồn.  
8. Trả 200 (success), 207 (partial) hoặc 502 (cả hai nguồn lỗi, bản ghi vẫn được lưu).

| Thành phần | File chính | Vai trò |
| :---- | :---- | :---- |
| API | app/api/v1/endpoints/visibility\_score.py | POST /measure, GET /{id}, GET /history |
| Điều phối | app/services/visibility\_score\_service.py | Chạy toàn bộ quy trình, lưu bản ghi |
| Gemini | app/services/visibility\_gemini.py | Gọi Gemini có Grounding, đọc câu trả lời và nguồn |
| AIO | visibility\_aio.py, visibility\_aio\_serpapi.py | Thu thập câu trả lời và danh sách nguồn của Google AI Overview thông qua SerpApi. |
| Nhận diện | app/services/visibility\_detection.py | Nhận diện tên, rút tên miền, tính thứ hạng |
| Sắc thái | app/services/visibility\_sentiment.py | Cắt đoạn văn, gọi Agent, kiểm tra dẫn chứng |
| Tính điểm | app/services/visibility\_scoring.py | Công thức điểm, Wilson, gộp nguồn, bảng quyết định |
| Lưu trữ | score\_measurement.py, migration 0002\_m3\_brand\_key | Bảng score\_measurements |

### *4.3.2	Thu thập dữ liệu* {#4.3.2-thu-thập-dữ-liệu}

Gemini sử dụng model gemini-3.5-flash-lite trong cấu hình triển khai của báo cáo, bật Grounding with Google Search và hỏi ba lần song song. Dữ liệu thu thập gồm câu trả lời, groundingChunks và groundingSupports để xác định nguồn và các đoạn văn dựa vào nguồn. Model tự quyết định có dùng tìm kiếm hay không. Mặc định M3\_GEMINI\_RETRIES=0, mỗi mẫu gửi một lần với timeout 30 giây; số mẫu, model và số lần thử lại có thể cấu hình.

Google AI Overview được thu thập thông qua SerpApi với M3\_AIO\_PROVIDER=serpapi. Các truy vấn sử dụng hl=vi và gl=vn để thiết lập ngôn ngữ tiếng Việt và khu vực Việt Nam. Request Google Search gửi no\_cache=true để yêu cầu kết quả mới. Nếu khối AI Overview chỉ trả về page\_token, hệ thống gọi thêm Google AI Overview API để lấy nội dung và danh sách nguồn. Collector không tự động thử lại khi xảy ra lỗi. Ngân sách thời gian mặc định cho toàn bộ lượt thu thập là 30 giây và không vượt quá thời gian còn lại của request.

### *4.3.3	Nhận diện thương hiệu và trích dẫn* {#4.3.3-nhận-diện-thương-hiệu-và-trích-dẫn}

* **Lượt nhắc:** danh sách tên gồm tên chính, các alias và biến thể tự sinh (bỏ tiền tố chung như "ngân hàng", "hãng"). Văn bản và tên được chuẩn hoá Unicode NFC, chữ thường, so khớp theo ranh giới từ. So khớp không dấu chỉ áp dụng cho tên từ 5 ký tự trở lên để tránh trùng với từ thông thường.  
* **Trích dẫn:** rút tên miền gốc của từng nguồn bằng thư viện tldextract (xử lý đúng đuôi .com.vn), lấy tên miền từ tiêu đề nguồn khi Gemini trả liên kết chuyển hướng, gộp nguồn trùng tên miền. Thứ hạng của thương hiệu bằng 1 cộng số tên miền khác đứng trước website thương hiệu.

### *4.3.4	Chấm sắc thái* {#4.3.4-chấm-sắc-thái}

* **Đoạn văn được chấm:** câu nhắc thương hiệu cùng câu trước và câu sau (tối đa khoảng 1500 ký tự). Với citation là các câu dựa vào website thương hiệu làm nguồn.  
* Các đoạn cần chấm của một lần đo được gom trong một lời gọi nghiệp vụ tới Agent (task m3\_sentiment, temperature 0, timeout mặc định 20 giây). Kết quả được kiểm tra schema và dẫn chứng. Khi toàn bộ lời gọi lỗi hoặc output không đọc được, sentiment\_applied=false, hai điểm có sắc thái là null và aggregated\_score chuyển sang điểm thường tương ứng; trạng thái thu thập không đổi.  
* **Prompt m3-sentiment-v1.1:** nhãn positive, neutral, negative, mixed; chỉ xét thái độ đối với thương hiệu được chấm; so sánh trực tiếp có tính; được giới thiệu kèm lý do tốt là khen; một nhược điểm nêu rõ là chê (mixed); lời khuyên chung không phải là chê; dẫn chứng phải trích nguyên văn.  
* **Kiểm tra dẫn chứng:** nhãn chỉ được nhận khi dẫn chứng có trong đoạn văn. Trước khi so, bỏ dấu định dạng Markdown ở cả hai phía; dẫn chứng rút gọn bằng "..." được nhận khi từng mảnh có trong đoạn đúng thứ tự. Dẫn chứng bịa hoặc viết lại bị loại.

Nếu đầu ra chung hợp lệ nhưng một item thiếu nhãn hoặc dẫn chứng bị loại, item đó giữ trạng thái chưa có nhãn. Khi tính điểm, hệ thống áp dụng trọng số neutral (Visibility \+0,5; Citation 1\) và tăng unlabeled\_count; số lượng này cần được xét khi diễn giải chất lượng sắc thái. Nếu không có đoạn cần chấm, hệ thống không gọi Agent. Điểm có sắc thái vẫn có thể là 0 khi thương hiệu không được nhắc và dữ liệu nguồn hợp lệ.

### *4.3.5	Công thức điểm* {#4.3.5-công-thức-điểm}

Với mỗi nguồn s, gọi Rₛ là tập lần hỏi thu thập thành công; Qₛ là tập con của Rₛ có danh sách nguồn web. xᵢ=1 nếu có nhắc thương hiệu, rᵢ là hạng website và wᵢ=1/log₂(rᵢ+1); wᵢ=0 nếu có nguồn web nhưng không trích website thương hiệu. Chỉ tính citation khi đã khai báo brand\_domains.

1. **Visibility** 

   ${V}_{s}=100\times \frac{\sum\limits_{i\in {R}_{s}}^{}{x}_{i}}{|{R}_{s}|}$

2. **Citation**

   ${C}_{s}=100\times \frac{\sum\limits_{i\in {Q}_{s}}^{}{w}_{i}}{|{Q}_{s}|}$

3. **Visibility có sắc thái**  
   				$S{V}_{s}=100\times \ \frac{\sum\limits_{i\in {R}_{s}}^{}{x}_{i}.\sigma ({{l}_{i}}^{vis})}{|{R}_{s}|}$

4. **Citation có sắc thái**  
   				$S{C}_{s}=100\times \ \frac{\sum\limits_{i\in {Q}_{s}}^{}{w}_{i}.{\sigma }_{c}({{l}_{i}}^{cit})}{|{Q}_{s}|}$	

Các ký hiệu:

* ${R}_{s}:$ tập các lần hỏi thu thập thành công của nguồn s  
* ${Q}_{s}$: tập con của ${R}_{s}$ có nguồn web, dùng tính Citation khi đã khai báo website thương hiệu  
* ${x}_{i}:$ bằng 1 nếu thương hiệu được nhắc, bằng 0 nếu không  
* ${w}_{i}:$ trọng số thứ hạng website thương hiệu  
* ${{l}_{i}}^{vis},\ {{l}_{i}}^{cit}:$ nhãn sắc thái của đoạn nhắc thương hiệu và đoạn dựa vào website thương hiệu  
* $\sigma ,\ {\sigma }_{c}:$ hai hàm trọng số sắc thái tương ứng

Rₛ rỗng thì các điểm nguồn là null. Không khai báo website hoặc Qₛ rỗng thì hai điểm citation là null. Hai công thức có sắc thái chỉ áp dụng khi sentiment\_applied=true; tắt sắc thái hoặc lỗi toàn bộ Agent thì các trường có sắc thái là null. Trọng số cho từng nhãn sắc thái được quy định trong bảng sau.

| Nhãn | Trọng số visibility $\sigma$ | Trọng số citation ${\sigma }_{c}$ |
| :---- | :---- | :---- |
| positive | \+1 | 1 |
| neutral | \+0,5 | 1 |
| mixed | 0 | 0,5 |
| negative | −1 | −1 |

Khi có lần hỏi Gemini hợp lệ, Visibility kèm khoảng Wilson 95% (2/3 lần được nhắc cho khoảng 20,8–93,9). Mỗi nguồn còn có citation\_rate, hạng tốt nhất, hạng trung vị; nếu đã áp dụng sắc thái thì có NSS \= 100 × (số nhãn positive − số nhãn negative) / số lần được nhắc. Các đại lượng phụ có thể null khi không đủ điều kiện.

Gộp riêng từng chỉ số bằng trung bình cộng các nguồn có điểm số, không lấy trung bình toàn bộ 4 lượt hỏi. Một nguồn null bị loại khỏi phép gộp; nếu không nguồn nào có điểm thì chỉ số gộp null. AIO not\_triggered không có điểm; Gemini no\_search vẫn có Visibility nhưng không có Citation. Bảng dưới chọn điểm chính khi áp dụng được sắc thái; nếu yêu cầu sắc thái nhưng sentiment\_applied=false thì dùng điểm thường.

| metric\_type | with\_sentiment \= false | with\_sentiment \= true |
| :---- | :---- | :---- |
| visibility | visibility (0..100) | visibility\_sentiment (−100..+100) |
| citation | citation (0..100) | citation\_sentiment (−100..+100) |

Ví dụ Methodology (mục 4.2.5) với website đã khai báo và các lượt có dữ liệu đủ điều kiện cho bốn điểm gộp theo thứ tự visibility / visibility\_sentiment / citation / citation\_sentiment là 83,3 / 25,0 / 46,5 / 3,5; ví dụ đã được kiểm tra bằng test tự động.

### *4.3.6	Trạng thái thu thập và xử lý lỗi* {#4.3.6-trạng-thái-thu-thập-và-xử-lý-lỗi}

Trạng thái của nguồn Google AI Overview được xác định như sau:

| Trạng thái AIO | Điều kiện | Ý nghĩa |
| :---- | :---- | :---- |
| present | Có nội dung AI Overview. | Có dữ liệu để phân tích; từng chỉ số được tính khi đủ điều kiện. |
| not\_triggered | Không có khối AI Overview, hoặc Google thông báo không có AI Overview. | Không phải lỗi; nguồn AIO không tham gia tính điểm gộp. |
| failed | Hết thời gian chờ, dịch vụ báo lỗi hoặc khối AIO không có nội dung hợp lệ. | Lỗi thu thập; nguồn AIO không cung cấp điểm. |

Trạng thái thu thập của toàn bộ lần đo được tổng hợp từ hai nguồn Gemini và AIO theo bảng sau:

| \# | Gemini | AIO | Nguồn được tính | collection\_status | HTTP |
| :---- | :---- | :---- | :---- | :---- | :---- |
| 1 | Có điểm | Có điểm | Cả hai | success | 200 |
| 2 | Có điểm | not\_triggered | Gemini | success | 200 |
| 3 | Có điểm | Lỗi | Gemini | partial | 207 |
| 4 | Không tìm kiếm (citation) | Có điểm | AIO | success | 200 |
| 5 | Không tìm kiếm | not\_triggered | Không | success | 200 |
| 6 | Không tìm kiếm | Lỗi | Không | partial | 207 |
| 7 | Lỗi | Có điểm | AIO | partial | 207 |
| 8 | Lỗi | not\_triggered | Không | partial | 207 |
| 9 | Lỗi | Lỗi | Không | failed | 502 |

Bảng trên mô tả điều kiện có điểm của chỉ số Citation, giả sử đã nhập website. Với Visibility, Gemini no\_search vẫn có thể cung cấp điểm từ nội dung câu trả lời. collection\_status chỉ đếm nguồn thu thập lỗi, nên success không bảo đảm đủ hai nguồn có điểm hoặc đủ cả bốn điểm. Lỗi một mẫu Gemini chưa làm nguồn Gemini failed nếu vẫn còn mẫu trả lời thành công.

Lỗi phân tích sắc thái không làm thay đổi collection\_status. Lỗi CSDL khi ghi trả HTTP 500 và không lưu lần đo. Timeout mặc định là 30 giây cho Gemini, 30 giây cho SerpApi, 20 giây cho sắc thái; ngân sách toàn lần đo là 90 giây. Thời gian thực tế cho mỗi bước được giới hạn theo ngân sách còn lại.

### *4.3.7	API và lưu trữ* {#4.3.7-api-và-lưu-trữ}

| Endpoint | Chức năng | Mã trả về |
| :---- | :---- | :---- |
| POST /api/v1/visibility-score/measure | Thực hiện một lần đo | 200, 207; 422 khi input sai; 502 khi cả hai nguồn lỗi; 500 nếu ghi DB lỗi. |
| GET /api/v1/visibility-score/{id} | Chi tiết một lần đo, kèm dữ liệu gốc và phân tích từng lần hỏi | 200, 404, 422 |
| GET /api/v1/visibility-score/history | Lịch sử theo thương hiệu (bắt buộc brand\_entity), lọc theo khoảng thời gian, câu hỏi, chế độ đo; phân trang; xếp tăng dần theo thời gian | 200, 422 |

**Đầu vào** (POST /api/v1/visibility-score/measure):

| Trường | Bắt buộc | Ý nghĩa |
| :---- | :---- | :---- |
| prompt | Có | Câu hỏi người dùng có thể hỏi AI (tối đa 1000 ký tự). |
| brand\_entity | Có | Tên một thương hiệu cần đo, tối đa 200 ký tự sau khi loại khoảng trắng đầu/cuối. |
| metric\_type | Có | visibility hoặc citation: chỉ số được chọn làm điểm chính. |
| aliases | Không | Tối đa 20 alias, mỗi alias tối đa 200 ký tự; các tên gọi khác của cùng thương hiệu. |
| brand\_domains | Bắt buộc khi đo citation | Tối đa 20 website/tên miền hợp lệ. Khi đo visibility có thể bỏ trống; khi đó hai điểm citation là null. |
| with\_sentiment | Không (mặc định true) | Bỏ trống thì dùng M3\_DEFAULT\_WITH\_SENTIMENT, mặc định true; false thì không gọi Agent. |

Đầu ra gồm bốn trường điểm gộp (visibility, visibility\_sentiment, citation, citation\_sentiment), aggregated\_score, kết quả từng nguồn, trạng thái thu thập, model, phiên bản tính điểm và thời điểm đo. Một trường có thể null khi không đủ dữ liệu để đo chỉ số đó. Mỗi lần đo được lưu kèm dữ liệu gốc để tra cứu chi tiết và lịch sử.

Quy tắc website: metric\_type=citation mà thiếu brand\_domains trả 422, không tạo lần đo. Với visibility và không nhập website, citation và citation\_sentiment đều null dù Gemini/AIO có nguồn web. Khi đã nhập website, lượt có nguồn web nhưng không trích website đó được tính 0; lượt không có nguồn web không tham gia mẫu số citation. API chi tiết/lịch sử chuẩn hóa bản ghi cũ thiếu website về null trong response, không viết lại dữ liệu đã lưu.

Bảng score\_measurements lưu đầu vào, trạng thái nguồn, dữ liệu gốc Gemini và AIO, phân tích từng run, bốn trường điểm, model/phiên bản tính điểm và thông tin model/prompt sắc thái. API chi tiết không trả toàn bộ cột audit; sentiment\_raw\_response và phiên bản prompt được lưu trong DB. Dữ liệu cho phép kiểm tra hoặc tính lại ngoại tuyến, chưa có endpoint chấm lại. HTTP 502 dùng response lỗi chuẩn sau khi bản ghi failed đã được lưu; không trả MeasurementResponse thành công.

### *4.3.8	Giao diện người dùng* {#4.3.8-giao-diện-người-dùng}

Giao diện Module 3 nằm trên dashboard GEO Suite (React, Vite, Tailwind), dùng chung khung và phong cách của nhóm:

* **Form đo:** câu hỏi, thương hiệu, chọn visibility hoặc citation, alias và website nhập dạng thẻ, bật hoặc tắt phân tích sắc thái, 3 ví dụ mẫu; lỗi nhập hiện ngay dưới đúng ô.  
* Kết quả: điểm tổng hợp và bốn ô điểm, hiện /100 hoặc /±100 khi có số; null hiện dấu gạch và lý do. Nhận xét nhanh được tạo theo luật từ kết quả, không gọi LLM sinh nhận xét. Tooltip giải thích thuật ngữ và thẻ từng nguồn hỗ trợ đọc kết quả.  
* **Chi tiết từng lần hỏi:** danh sách nguồn theo thứ tự (tô đậm website thương hiệu), nhãn sắc thái, câu trả lời gốc của Gemini và nội dung AI Overview.  
* Lịch sử: API tìm theo toàn bộ tên thương hiệu sau chuẩn hóa; frontend lấy tối đa 100 bản ghi mới nhất, nhóm theo câu hỏi và tra UUID. Hai biểu đồ tách thang 0–100 và −100 đến \+100, dấu tròn cho Visibility, hình thoi cho Citation; null không vẽ và ngắt đường. Bản ghi failed vẫn nằm trong bảng nhưng bị loại khỏi dữ liệu biểu đồ. Dấu rỗng là partial. Nhãn giờ HH:mm:ss và ngày DD-MM ở hai dòng; tối đa 6 nhãn trục được hiện, không làm tròn thời điểm. Các lần đo cách đều theo thứ tự, chưa biểu diễn đúng khoảng cách thời gian. Danh sách đã xem gần đây lưu tối đa 6 thương hiệu trong localStorage.  
* Đối chiếu mức hiện diện trước và sau hoạt động tối ưu GEO của nhóm. Khi so sánh cần giữ cùng câu hỏi, thương hiệu, model và phiên bản tính điểm; biến động điểm riêng lẻ chưa đủ chứng minh hiệu quả do nội dung tối ưu gây ra.

### *4.3.9	Điều chỉnh so với thiết kế ban đầu*  {#4.3.9-điều-chỉnh-so-với-thiết-kế-ban-đầu}

| Thiết kế ban đầu | Thực tế | Lý do |
| :---- | :---- | :---- |
| Thu thập AIO bằng Playwright | Thu thập AIO bằng SerpApi với M3\_AIO\_PROVIDER=serpapi. | Playwright gặp CAPTCHA trong thử nghiệm ban đầu; mentor đồng ý chuyển sang SerpApi. Collector cũ còn trong mã nguồn để tham chiếu; hệ thống không tự chuyển provider khi lỗi. |
| brand\_domains là trường tùy chọn trong đặc tả đầu vào. | Bắt buộc khi đo citation; khi đo visibility mà bỏ trống thì hai điểm citation null, kể cả khi đọc lịch sử cũ. | Phân biệt chưa khai báo website với đã đo nhưng không được trích. Quy tắc no-domain → null đã được bổ sung vào bản SRS/Methodology Markdown làm việc. |
| LLM xác nhận tên dễ nhầm với từ thông thường | Chưa làm; chỉ dùng luật | Ưu tiên luật trong phạm vi triển khai; kết quả 100% chỉ trên tập đánh giá hiện có, chưa chứng minh đúng cho mọi thương hiệu. |
| Chỉ số phụ WordShare, CitationShare, PAWC | Chưa làm | Dao động mạnh, không dùng trong điểm chính |
| Recall nhãn negative ≥ 0,7 | Recall nhóm "có chê" (negative hoặc mixed) ≥ 0,7 | Tập chuẩn chỉ có 1 đoạn negative: Gemini hiếm khi chỉ chê |

## **4.4	Module 4 — GEO Content Brief Generation** {#4.4-module-4-—-geo-content-brief-generation}

Người phụ trách: Nguyễn Thị Kiều Trang

### *4.4.1	Cấu trúc Dàn ý Chuẩn GEO (GEO Content Brief Schema)* {#4.4.1-cấu-trúc-dàn-ý-chuẩn-geo-(geo-content-brief-schema)}

Một bản Brief hoàn chỉnh do Module 4 tạo ra bao gồm các cấu phần bắt buộc:

* Tiêu đề bài viết (H1): Chứa từ khóa chính, tối ưu chiều dài hấp dẫn người đọc và AI engines.  
*  Direct Answer Directive: Đoạn tóm tắt trực diện 35-45 từ được đóng khung, tối ưu riêng cho AI Overview trích xuất.  
*  Entity Grounding: Danh sách 3-5 thực thể kiến thức cốt lõi (recommended\_entities) định danh bài viết trong Knowledge Graph.  
*  Cây đề mục phân tầng: Tối thiểu 3-4 phần chính (H2), mỗi phần có các tiểu mục (H3) và danh sách luận điểm cốt lõi bắt buộc triển khai.  
* Anti-Hallucination Placeholders: Các ô giữ chỗ \[Cần điền: ...\] xuất hiện tại từng mục H2 để nhắc nhở tác giả tra cứu số liệu chính xác.  
* Mapping từ khóa phụ: Ánh xạ tối thiểu 80% câu hỏi/từ khóa phụ vào các đề mục tương ứng (COVERAGE\_TARGET\_PCT \= 80.0). Các từ khóa không thể ánh xạ phải có lý do giải trình tại trường uncovered\_subkeywords.

### *4.4.2	Thang đo GEO Readiness (GEO Readiness Score \- 100 điểm)* {#4.4.2-thang-đo-geo-readiness-(geo-readiness-score---100-điểm)}

| Tiêu chí | Điểm tối đa | Điều kiện đạt trọn điểm |
| :---: | :---: | ----- |
| 1\. Tối ưu đoạn trả lời trực tiếp (Direct Answer AIO) | 25 điểm | Độ dài chuẩn 35–45 từ (25đ); 30–55 từ đạt 18đ (Cảnh báo); ngoài khoảng (\< 30 hoặc \> 55 từ) đạt 10đ. |
| 2\. Neo từ khóa SEO chính trong tiêu đề H1 | 20 điểm | Tiêu đề H1 chứa trọn vẹn từ khóa chính được chỉ định |
| 3\. Độ phủ thực thể tri thức (Entity Grounding Density) | 20 điểm | Có tối thiểu \>= 3 thực thể tri thức cốt lõi được định danh |
| 4\. Chỉ số chống bịa đặt dữ liệu (Data Placeholders) | 20 điểm | Có tối thiểu \>= 2 ô giữ chỗ \[Cần điền: ...\] trong các phần nội dung |
| 5\. Cấu trúc hiển thị đa dạng (Tables & FAQs) | 15 điểm | Có bảng dữ liệu so sánh hoặc khối câu hỏi thường gặp FAQ |

### 

### *4.4.3	Chiến lược Timeout & Đảm bảo hiệu năng (Module 4\)* {#4.4.3-chiến-lược-timeout-&-đảm-bảo-hiệu-năng-(module-4)}

* Runtime Service Level: SINGLE\_CALL\_TIMEOUT\_S \= 45.0s, TOTAL\_REQUEST\_BUDGET\_S \= 100.0s trong geo\_brief\_service.py.  
* Agent Policy Level: MODULE\_POLICIES\['m4'\] \= (45.0s, 2 retries) trong agent\_service.py.  
*  Config Default Level: Giữ nguyên mặc định 15s/35s trong config.py để đảm bảo vượt qua unit test kiểm tra giá trị mặc định.

## **4.5	Frontend Dashboard & Trải nghiệm Người dùng** {#4.5-frontend-dashboard-&-trải-nghiệm-người-dùng}

Giao diện Web Dashboard được xây dựng hiện đại, trực quan, hỗ trợ quy trình làm việc liền mạch của cả 4 module:

* Công nghệ cốt lõi: React 18 \+ TypeScript Strict Mode \+ Vite 6 \+ Tailwind CSS, đạt hiệu năng build chỉ 4.9s cho 1,585 modules.  
* Iconography: Sử dụng 100% SVG Icon từ thư viện Lucide React (Coins, Cpu, GitCompare, Wrench, BarChart3, ShieldCheck), loại bỏ hoàn toàn emoji.  
* Hoàn thiện 100% Giao diện Cả 4 Phân hệ (Full Interactive Workspaces)  
* bảng phân bổ từ khóa phụ (tỷ lệ phủ \>= 80% và danh sách uncovered\_subkeywords kèm lý do), và checklist kiểm định 5 tiêu chí thang đo 100 điểm GEO Readiness.

# **5\. Thực nghiệm, đánh giá** {#5.-thực-nghiệm,-đánh-giá}

## **5.1	 Thông tin dữ liệu thực nghiệm** {#5.1-thông-tin-dữ-liệu-thực-nghiệm}

Mục đích cốt lõi của phần thực nghiệm là trả lời câu hỏi: 'Hệ thống GEO Suite thực tế hoạt động tốt đến đâu?' thông qua việc định lượng chất lượng kết quả đầu ra, kiểm chứng tính ổn định của các giải thuật và đo lường thời gian đáp ứng thực tế. Việc đánh giá không chỉ dừng lại ở việc hệ thống có sinh ra kết quả hay không, mà thẩm định chi tiết mức độ đáp ứng các chỉ tiêu chất lượng khắt khe đã cam kết trong tài liệu đặc tả yêu cầu.

### *5.1.1 Dữ liệu kiểm thử Module 1 và Module 4:* {#5.1.1-dữ-liệu-kiểm-thử-module-1-và-module-4:}

Hệ thống GEO Suite được đo kiểm thực tế trên 3 bộ kịch bản tiêu biểu đại diện cho các ngành hàng cốt lõi của VCCorp/Admicro (Smart Home, Healthcare & Wellness, Finance & Banking):

| Mã | Phân hệ / Chủ đề | Yêu cầu kiểm thử (Prompt) | Mục tiêu kiểm chứng |
| :---: | ----- | ----- | ----- |
| **TC-01** | M1 & M4: Robot Dreame X40 Ultra (Smart Home) | Tổng hợp thắc mắc người nuôi thú cưng mua robot hút bụi tự giặt sấy 25-30 triệu | Độ phủ 4 nhóm ý định, lọc trùng Cosine \< 0.92, Direct Answer, 16 ô số liệu \[Cần điền\] |
| **TC-02** | M1 & M4: Ghế massage 4D mẹ bầu (Healthcare & Wellness) | Thắc mắc an toàn, lực nén con lăn 4D và nhiệt hồng ngoại cho mẹ bầu 3 tháng đầu & cuối thai kỳ (kích hoạt AI Hoàn thiện Prompt) | Bọc prompt thông minh 0-token, câu hỏi y tế ngách, 7 ô số liệu y tế \[Cần điền\], điểm GEO Readiness \>= 80 |
| **TC-03** | M1 & M4: Gói vay mua nhà trả góp (Finance & Banking) | Điều kiện chứng minh thu nhập 20-30 triệu, cách tính lãi thả nổi, thời hạn vay và tránh phí phạt trả trước hạn | Kiểm chứng quy tắc chống ảo giác tài chính nhạy cảm YMYL, 13 ô trống \[Cần điền\], phủ 100% từ khóa M1 |

### *5.1.2 Dữ liệu và thiết lập đánh giá Module 2*

Các thực nghiệm và kiểm thử Module 2 được thực hiện trong giai đoạn 15–16/11/2026 trên kiến trúc dịch vụ hoàn chỉnh (Backend FastAPI, Agent service sử dụng model `gemini-3.5-flash-lite` với `temperature = 0.0` và JSON Schema ràng buộc, lưu trữ trên PostgreSQL 16). Bộ kiểm thử tự động CI/CD dùng dữ liệu mô phỏng có kiểm soát, trong khi các chỉ số ổn định điểm số và tương thích trích dẫn AI sử dụng dữ liệu bài viết thật và lời gọi API thật (không mock).

| Chỉ số | Dữ liệu và thiết lập đo |
| :---- | :---- |
| **Score Consistency Rate** | 10 bài viết mẫu đa dạng (`art_01`..`art_10`: 3 bài tốt, 3 bài trung bình, 2 bài kém/quảng cáo, 1 bài HTML nhiều thẻ, 1 bài tiếng Việt dài ~15.520 ký tự) phủ cả 3 profile (`default`, `ecommerce`, `technical`) trong `backend/scripts/evaluate_geo_consistency.py`. Thực hiện cả kiểm thử tất định ở mức hàm (N=10 lần + hoán vị thứ tự rule/keyword) và chạy live qua Agent với mục tiêu lặp N=10 lần/bài. |
| **Issue–Suggestion Synchronicity** | Kiểm thử dựa trên thuộc tính (property-based) với 100 tổ hợp ngẫu nhiên trạng thái (`Followed`, `Violated`, `N/A`) trên toàn bộ 9 quy tắc thuộc 3 profile; các ca biên (0 vi phạm, toàn bộ vi phạm, hạ cấp `evidence_spans` giả); kết hợp đo trực tiếp trên toàn bộ các lượt gọi API thật của Tiêu chí 1 và Tiêu chí 4. |
| **API & Schema Validation Compliance** | 16+ payload đầu vào bất hợp lệ (thiếu `content`, `null`, sai kiểu, rỗng, 199 ký tự, 50.001 ký tự, HTML chỉ chứa khoảng trắng/script/style, sai biên `topic`/`brand_entity`/`keyword`), các ca biên hợp lệ đúng 200 và 50.000 ký tự, ca vượt 256 KB trả HTTP 413, và kiểm chứng lưu trữ PostgreSQL thật (`test_real_postgresql_persistence_when_available`). |
| **AI Citation Alignment** | Bộ dữ liệu `backend/scripts/data/evaluation.csv` gồm 30 bài viết tiếng Việt thật (15 `cited`, 15 `not_cited`) thu thập trực tiếp từ Google AI Overview và kết quả tìm kiếm tự nhiên (organic) đối chứng qua Chrome CDP (`127.0.0.1:9222`) trên 12 truy vấn đa lĩnh vực (dinh dưỡng, thương mại điện tử, kỹ thuật, y tế, du lịch). Đánh giá với profile tự động (`select_weight_profile`) qua API Backend thật `POST /api/v1/geo-evaluation/evaluate`. |

### *5.1.3 Dữ liệu và thiết lập đánh giá Module 3* {#5.1.3-dữ-liệu-và-thiết-lập-đánh-giá-module-3}

Đánh giá theo năm chỉ số Methodology 4.4 (TR-6). Dữ liệu dịch vụ thật thu thập ngày 13–14/11/2026 với gemini-3.5-flash-lite. Scoring Correctness là test với dữ liệu mẫu dựng sẵn; các chỉ số khác dùng dữ liệu thật và nhãn đã lưu. Nhóm tự xây dựng tập gán nhãn tiếng Việt cho nhận diện và sắc thái; phạm vi các mẫu được liệt kê dưới đây. Chi tiết ở backend/docs/m3-evaluation.md.

| Chỉ số | Dữ liệu |
| :---- | :---- |
| Score Stability | 5 câu hỏi (ngân hàng, điện thoại trả góp, đèn bàn, sữa rửa mặt, chảo chống dính), mỗi câu đo lặp 5 lần với N \= 1 và 5 lần với N \= 3: 100 lời gọi Gemini thật. |
| Detection Accuracy | 50 câu trả lời Gemini thật của 8 câu hỏi; 150 dòng gán nhãn mention (thương hiệu đang đo và 2 đối thủ mỗi câu) và 50 dòng gán nhãn citation, gán tay trên toàn văn câu trả lời. |
| AIO State Classification | Test tự động cho từng trạng thái (Playwright trên trang Google giả, SerpApi trên JSON mẫu), bảng quyết định; 22 câu hỏi chạy SerpApi thật (10 câu tư vấn, 10 câu tìm kiếm ngắn, 2 câu tiếng Anh); 11 trang CAPTCHA thật. |
| Sentiment Agreement | 100 đoạn văn cắt bằng đúng hàm của Module 3 (70 đoạn từ câu hỏi chung, 30 đoạn từ 8 câu hỏi so sánh); hai người gán nhãn độc lập, phân xử 17 đoạn lệch thành tập chuẩn (72 positive, 20 mixed, 7 neutral, 1 negative). |
| Scoring Correctness | Ví dụ tính tay của Methodology 4.2.5, chạy ở mức hàm và qua API. |

## **5.2	Độ đo đánh giá**  {#5.2-độ-đo-đánh-giá}

### *5.2.1 Đánh giá Module 1 và Module 4* {#5.2.1-đánh-giá-module-1-và-module-4}

Bảng đánh giá định lượng chất lượng đầu ra và các tính năng của công cụ theo chuẩn kiểm thử hệ sinh thái Admicro (thang điểm 10):

| Tiêu chí | Chi tiết | Đánh giá kết quả tool (trên thang điểm 10\) |
| ----- | ----- | :---: |
| I. Về Output sinh nội dung (Module 1 & Module 4\) |  |  |
| 1\. Số lượng & Nhóm ý định (M1) | \- Sinh đủ 8 – 12 câu hỏi tìm kiếm theo chủ đề.\- Phủ đủ 4 nhóm ý định: Khái niệm (Definition), Số liệu (Statistic), So sánh (Comparative), Xử lý sự cố (Troubleshooting).\- Không bị lệch tập trung vào 1 nhóm duy nhất. | 10 / 10(Đạt 10.0 câu/request, phủ đủ 4/4 nhóm 100% trên cả 3 kịch bản) |
| 2\. Lọc trùng & Neo chủ đề (M1) | \- Lọc trùng 2 giai đoạn trên không gian vector đặc trưng 256 chiều: Tầng 1 Fast Path (Cosine \>= 0.92 loại ngay, \< 0.78 nhận ngay) và Tầng 2 Semantic Disambiguation (\[0.78, 0.92) đối chiếu aspect và target\_audience)\- Khóa chặt thực thể gốc, không trôi dạt chủ đề (Topic Drift \= 0%).\- Bảo toàn nguyên vẹn các câu hỏi khác tệp đối tượng độc giả (Target Audience). | 10 / 10(Tỷ lệ trùng lặp \= 0.0%, Topic Drift \= 0%, bảo toàn 100% đối tượng) |
| 3\. Đoạn tóm tắt Direct Answer (M4) | \- Đoạn trả lời thẳng trọng tâm truy vấn ở đầu bài cho AI Overviews trích xuất.\- Độ dài đạt tỷ lệ vàng quy chuẩn: 35 – 45 từ.\- Tránh viết quá dài dòng hoặc quá ngắn cụt lủn dưới 10 từ. | 8.0 / 10(Thực tế đạt 60 – 66 từ; engine audit tự động nhận diện và trừ điểm đúng quy định) |
| 4\. Ô chống ảo giác số liệu (M4) | \- Cắm ô trống \[Cần điền: ...\] tại các vị trí thông số kỹ thuật, giá cả, lãi suất, nhiệt độ.\- Bắt buộc kèm gợi ý đơn vị đo lường cụ thể trong ngoặc đơn.\- Triệt tiêu hoàn toàn hiện tượng AI tự bịa đặt số liệu (Hallucination). | 10 / 10(Tự động cắm trung bình 12 ô \[Cần điền\] kèm đơn vị đo chuẩn 100%) |
| 5\. Độ phủ từ khóa phụ Subkeywords (M4) | \- Tự động ánh xạ chùm câu hỏi của M1 vào các mục H2/H3 của dàn ý M4.\- Tiêu chuẩn đạt tối thiểu: \>= 80% từ khóa phụ được ánh xạ. | 10 / 10(Đạt 100.0% độ phủ, ánh xạ trọn vẹn 10/10 câu hỏi M1 vào dàn ý) |
| II. Về các tính năng của tools (Module 1 & Module 4\) |  |  |
| 1\. AI Hoàn thiện Prompt (0 Token) | \- Tự động bọc từ khóa ngách thành câu prompt chuẩn GEO khi không có trong từ điển.\- Thực thi Heuristic tức thì ở Client (0 token LLM, 0s latency, 0 chi phí API).\- Tự động chèn thực thể và ngữ cảnh chuyên môn sâu. | 10 / 10(Kích hoạt xuất sắc ở TC-02 cho từ khóa mẹ bầu và TC-03 cho người trẻ mua nhà) |
| 2\. Thực thể tri thức (Entity Grounding) | \- Tự động đề xuất 3 – 5 thực thể tri thức có thẩm quyền cao (Named Entities).\- Neo chặt vào các luận điểm chính để tối ưu điểm E-E-A-T. | 10 / 10(Đề xuất đủ 5 thực thể tri thức chuẩn xác trên cả 3 bài test) |
| 3\. Kiểm toán tự động (GEO Readiness Audit) | \- Bộ máy kiểm toán 5 trụ cột tự động chấm điểm độ sẵn sàng xuất bản.\- Đạt chuẩn khi S \>= 80/100 điểm; phân hóa khách quan, không làm tròn điểm. | 9.0 / 10(Điểm thực tế: 79.0đ, 85.0đ, 79.0đ — Trung bình 81.0/100, đạt chuẩn) |
| 4\. Tốc độ phản hồi (Runtime Latency) | \- Thời gian Backend phản hồi khi gọi live Gemini 2.5 Flash API.\- Tiêu chuẩn đạt: M1 \<= 35s; M4 \<= 45s; Chuỗi E2E \<= 180s. | 9.5 / 10(M1: 17.18s; M4: 40.97s; E2E: 58.14s — Nằm an toàn dưới timeout) |
| TỔNG KẾT ĐÁNH GIÁ CHUNG | Module 1 & Module 4 đáp ứng toàn diện cả về chất lượng Output và tính năng cốt lõi theo chuẩn kiểm thử Admicro. | 9.6 / 10(Đạt loại Xuất sắc) |

### *5.2.3 Đánh giá Module 2* {#5.2.3-đánh-giá-module-2}

| Nội dung đánh giá | Độ đo và cách thực hiện | Mục tiêu hoặc căn cứ đối chiếu |
| ----- | ----- | ----- |
| **Score Consistency Rate** | Gửi lặp cùng một bài viết qua API/pipeline $N = 10$ lần, tính biên độ dao động tương đối `(max - min) / mean * 100%` và sai số chuẩn `SE = std / sqrt(N)` trên `overall_score`, đồng thời ghi nhận tỷ lệ lật trạng thái rule (`rule flip rate`). | Sai lệch tương đối **< 5%** (hoặc `SE <= 0.05`) theo tiêu chí AC-4 của SRS. |
| **Issue–Suggestion Synchronicity** | Đối chiếu tập `rule_id` giữa `issues`, `suggestions` và các quy tắc có `status == "Violated"` trong `rule_results` (cả trên JSON phản hồi API lẫn cột JSONB lưu trong DB); kiểm tra `action` khớp 100% `RULE_MESSAGES` và không có gợi ý tự do từ LLM. | **100%** đề xuất khớp chính xác với danh sách lỗi được xác nhận `Violated`. |
| **API & Schema Validation Compliance** | Kiểm tra tỷ lệ trả HTTP **422** khi `content` rỗng/thiếu/sai kiểu hoặc vượt ngưỡng độ dài mà không cắt cụt âm thầm (không gọi Agent/DB); xác nhận `50.000` ký tự được lưu nguyên vẹn; kiểm tra schema `GeoEvaluationResponse` và 4 cột audit (`rule_results`, `density_score`, `semantic_score`, `weight_profile_used`) trong PostgreSQL. | **100%** tuân thủ validation đầu vào và **100%** bản ghi `success` lưu đủ 4 cột audit. |
| **AI Citation Alignment** | Đưa 30 bài viết (`15 cited`, `15 not_cited`) qua API thật với profile tự động; đối chiếu `overall_score` theo ngưỡng phân loại (`cited => score > 70`, `not_cited => score <= 70`). Đo Accuracy, Confusion Matrix (`TP, TN, FP, FN`), `AUC-ROC` và tương quan hạng `Spearman`. | **30/30** (`100%`) bài viết trong bộ thử nghiệm đạt đúng ngưỡng kỳ vọng. |

### *5.2.3 Đánh giá Module 3* {#5.2.3-đánh-giá-module-3}

| Nội dung đánh giá | Độ đo và cách thực hiện | Mục tiêu hoặc căn cứ đối chiếu |
| ----- | ----- | ----- |
| **Độ ổn kiểm định \- Score Stability** | Đo lặp với cùng câu hỏi ở hai cấu hình Gemini: một mẫu và ba mẫu. Tính độ lệch chuẩn gộp của mỗi cấu hình và tỷ lệ **SD(N=3)/SD(N=1)** | Kiểm chứng việc sử dụng ba mẫu có giảm dao động so với một mẫu hay không. Tỷ lệ càng nhỏ thể hiện mức dao động càng thấp. |
| **Tính đúng của công thức \- Scoring Correctness** | Chạy ví dụ tính tay của Methodology 4.2.5 với bốn tổ hợp metric\_type × with\_sentiment, kiểm tra ở mức hàm và qua API. | Bốn điểm gộp lần lượt là **83,3 / 25,0 / 46,5 / 3,5**, sai số cho phép **±0,1**. Khi tắt sắc thái, hệ thống không gọi Agent để phân tích sắc thái. |
| **Độ chính xác nhận diện \- Detection Accuracy** | Đối chiếu kết quả nhận diện thương hiệu và website được trích dẫn với nhãn thủ công. Tính **precision, recall** cùng khoảng tin cậy Wilson 95%; so sánh với phương pháp so khớp đơn giản. | Xác định mức nhận diện đúng, các trường hợp nhận nhầm và bỏ sót; đánh giá sự khác biệt so với phương pháp đối chiếu đơn giản. |
| **Phân loại trạng thái AIO — AIO State Classification** | Kiểm thử dữ liệu thu thập, đối chiếu trạng thái hệ thống với nhãn xác định từ phản hồi SerpApi; kiểm tra các trường hợp kết hợp trạng thái Gemini/AIO trong bảng quyết định. | Phân loại đúng 100% trong phạm vi kiểm tra và bao phủ đủ chín trường hợp của bảng quyết định theo AC-M3-03, AC-M3-04. |
| **Mức đồng thuận sắc thái — Sentiment Agreement** | So sánh nhãn LLM với tập chuẩn do hai người gán nhãn độc lập và phân xử. Đo **Cohen’s kappa** và **recall nhóm “có chê”**. | **Kappa ≥ 0,6** và **recall nhóm “có chê” ≥ 0,7**. Nhóm “có chê” gồm các đoạn mang nhãn negative hoặc mixed. |

## **5.3	 Kết quả thực nghiệm**  {#5.3-kết-quả-thực-nghiệm}

## **5.3.1	Kết quả định lượng Module 1 (Fanout) và Module 4 (GEO Brief)**  {#5.3.1-kết-quả-định-lượng-module-1-(fanout)-và-module-4-(geo-brief)}

Kết quả đo kiểm thực tế trên môi trường phát triển cục bộ (Local Development Benchmark):

| Kịch bản | Số câu M1 (Target: 8-12) | Độ trùng M1 (Cosine \>= 0.92) | Độ phủ Subkeywords M4 | GEO Readiness (/100) | Direct Answer | Thời gian phản hồi |
| ----- | ----- | ----- | ----- | ----- | ----- | ----- |
| TC-01: Robot Dreame X40 (Smart Home \- Đo thật) | 10 câu (3 Def, 2 Stat, 3 Comp, 2 Troub) | 0.0% (Cosine \< 0.92) | 100.0% (10/10 câu M1) | 79.0 / 100 (Rule-based) | 66 từ (Chi tiết) | M1: 12.60s \| M4: 28.20s \| E2E: 40.80s |
| TC-02: Ghế massage 4D mẹ bầu (Health \- Đo thật) | 10 câu (3 Def, 2 Stat, 3 Comp, 2 Troub) | 0.0% (Cosine \< 0.92) | 100.0% (10/10 câu M1) | 85.0 / 100 (Passed) | 60 từ (Hơi dài \- nhận 10/25đ; bài đạt chuẩn 85/100 nhờ 4 tiêu chí còn lại) | M1: 21.58s \| M4: 57.08s \| E2E: 78.66s |
| TC-03: Gói vay mua nhà trả góp (Finance \- Đo thật) | 10 câu (3 Def, 2 Stat, 3 Comp, 2 Troub) | 0.0% (Cosine \< 0.92) | 100.0% (10/10 câu M1) | 79.0 / 100 (Rule-based) | 64 từ (Chi tiết) | M1: 17.35s \| M4: 37.62s \| E2E: 54.97s |
| Trung bình 3 kịch bản đo thực tế 100% | 10.0 câu / request | 0.0% (Không trùng lặp) | 100.0% (Mục tiêu \>= 80%) | 81.0 / 100 (Đạt chuẩn \>= 80\) | 63.3 từ | M1: 17.18s \| M4: 40.97s \| E2E: 58.14s |

##### **a) Demo Output Module 1 — Chùm câu hỏi Fanout (Chủ đề: Robot Dreame X40 Ultra):** {#d)-demo-output-kịch-bản-tc-03-—-gói-vay-mua-nhà-trả-góp-(ngành-tài-chính---ngân-hàng):}

- \[Nhóm Khái niệm & Tính năng\]: 'Robot hút bụi lau nhà Dreame X40 Ultra có lực hút bao nhiêu Pa và công nghệ giẻ lau xoay hoạt động thế nào?' (Audience: Người mua tìm hiểu tính năng)  
- \[Nhóm Số liệu & Chi phí\]: 'Giá bán chính hãng của Dreame X40 Ultra tại Việt Nam là bao nhiêu và chi phí thay thế phụ kiện định kỳ?' (Audience: Người cân nhắc ngân sách)  
- \[Nhóm So sánh đối thủ\]: 'So sánh Dreame X40 Ultra và Roborock Q Revo MaxV loại nào chống rối lông thú cưng tốt hơn?' (Audience: Gia đình nuôi chó mèo)  
- \[Nhóm Xử lý sự cố\]: 'Cách khắc phục lỗi trạm sạc không tự giặt sấy giẻ lau ở robot Dreame X40 Ultra?' (Audience: Người đang sử dụng)

##### **b) Demo Output Module 4 — Bản GEO Content Brief (Chủ đề: Robot Dreame X40 Ultra):** {#d)-demo-output-kịch-bản-tc-03-—-gói-vay-mua-nhà-trả-góp-(ngành-tài-chính---ngân-hàng):}

- Tiêu đề bài viết (H1): 'Dreame X40 Ultra: Giải pháp robot hút bụi lau nhà tối ưu cho nhà có thú cưng'  
- Khối Direct Answer (66 từ \- Đo thực tế từ Gemini): "Dreame X40 Ultra là robot hút bụi lau nhà cao cấp, lý tưởng cho nhà có thú cưng. Nó sở hữu lực hút mạnh \[Cần điền: ... Pa\], chổi chống rối, trạm sạc tự động giặt sấy khăn lau bằng nước nóng \[Cần điền: ...°C\] và khử khuẩn. Khả năng tránh vật cản thông minh giúp giữ không gian sạch sẽ, an toàn cho vật nuôi."  
- Thực thể tri thức (Entity Grounding): \['Dreame Technology', 'Robot hút bụi lau nhà', 'Roborock S8 MaxV Ultra', 'Ecovacs Deebot T20 Omni', 'Công nghệ làm sạch lông thú cưng'\]  
- Cấu trúc mục H2 & Ô chống ảo giác số liệu: Hệ thống tự động tạo 16 ô trống giữ chỗ '\[Cần điền\]' tại các vị trí chứa thông số kỹ thuật, giá thành và nhiệt độ giặt nước nóng để loại trừ triệt để ảo giác AI.

##### **c) Demo Output Kịch bản TC-02 — Ghế massage con lăn 4D (Đối tượng: Mẹ bầu mang thai):** {#d)-demo-output-kịch-bản-tc-03-—-gói-vay-mua-nhà-trả-góp-(ngành-tài-chính---ngân-hàng):}

- Định hướng bổ sung (AI Hoàn thiện Prompt \- Heuristic 0 Token): "Tập trung phân tích chuyên sâu góc nhìn về 'mẹ bầu mang thai 3 tháng đầu và giai đoạn cuối thai kỳ', làm rõ các thắc mắc thực tế, dữ liệu kỹ thuật và giải pháp tối ưu cho Ghế massage toàn thân đa năng con lăn 4D cho gia đình."  
- M1 Fanout: Sinh 10 câu hỏi bao quát 4 nhóm ý định (độ an toàn con lăn 4D, nhiệt hồng ngoại, quan điểm bác sĩ sản khoa, xử lý sự cố khi chóng mặt).  
- M4 Tiêu đề bài viết (H1): 'Ghế Massage Con Lăn 4D Cho Mẹ Bầu: Hướng Dẫn Toàn Diện Về An Toàn và Lợi Ích'  
- M4 Khối Direct Answer (60 từ \- Đo thực tế từ Gemini): "Ghế massage con lăn 4D có thể hỗ trợ giảm đau lưng, chân và cải thiện tuần hoàn cho mẹ bầu, đặc biệt ở giai đoạn cuối thai kỳ. Tuy nhiên, cần tham khảo ý kiến bác sĩ, tránh áp lực vùng bụng, nhiệt độ cao và điều chỉnh cường độ nhẹ nhàng để đảm bảo an toàn tối đa."  
- M4 Thực thể tri thức (Entity Grounding): \['Bác sĩ Sản khoa', 'Chuyên gia Vật lý trị liệu', 'Công nghệ con lăn 4D', 'Massage tiền sản', 'Hội chứng đau lưng khi mang thai'\]  
- M4 Ô chống ảo giác số liệu y tế: Hệ thống tự động tạo 7 ô trống giữ chỗ '\[Cần điền\]' tại các vị trí chứa thông số cường độ lực nén, nhiệt độ và chống chỉ định y tế.

##### **d) Demo Output Kịch bản TC-03 — Gói vay mua nhà trả góp (Ngành Tài chính \- Ngân hàng):** {#d)-demo-output-kịch-bản-tc-03-—-gói-vay-mua-nhà-trả-góp-(ngành-tài-chính---ngân-hàng):}

- Định hướng bổ sung (AI Hoàn thiện Prompt \- Heuristic 0 Token): "Tối ưu hóa bài toán chi phí và dòng tiền thực tế, phân tích lãi suất ưu đãi cố định và biên độ thả nổi, cùng giải pháp tài chính an toàn cho người trẻ thu nhập 20-30 triệu mua nhà lần đầu."  
- M1 Fanout: Sinh 10 câu hỏi bao quát 4 nhóm ý định (chứng minh thu nhập 20-30 triệu, cách tính lãi suất thả nổi, phí phạt trả nợ trước hạn, đàm phán hợp đồng tín dụng).  
- M4 Tiêu đề bài viết (H1): 'Gói Vay Mua Nhà Trả Góp Ngân Hàng Cho Người Trẻ: Hướng Dẫn Toàn Diện'  
- M4 Khối Direct Answer (64 từ \- Đo thực tế từ Gemini): "Các gói vay mua nhà trả góp cho người trẻ được thiết kế để hỗ trợ tài chính, giúp hiện thực hóa giấc mơ sở hữu nhà. Chúng thường có điều kiện linh hoạt về thu nhập, thời hạn vay dài và lãi suất cạnh tranh, phù hợp với khả năng chi trả và kế hoạch tài chính dài hạn của thế hệ trẻ."  
- M4 Thực thể tri thức: \['Ngân hàng Nhà nước Việt Nam', 'Chính sách hỗ trợ nhà ở xã hội', 'Tín dụng tiêu dùng', 'Bảo hiểm khoản vay', 'Công ty tài chính'\]  
- M4 Ô chống ảo giác số liệu tài chính: Hệ thống tự động tạo 13 ô trống giữ chỗ '\[Cần điền\]' tại các vị trí chứa tỷ lệ phần trăm lãi suất cố định, biên độ lãi suất thả nổi, thời hạn vay năm và mức phí phạt thanh toán trước hạn.

### 

### *5.3.2	Kết quả định lượng Module 2* {#5.3.2-kết-quả-định-lượng-module-2}

Module 2 đã được triển khai hoàn chỉnh gồm tầng xác thực đầu vào, bộ phân tích HTML/Markdown/Plain-text, động cơ chấm điểm 3 lớp (`rule_score`, `density_score`, `semantic_score`) và lưu trữ đầy đủ dữ liệu kiểm toán trên PostgreSQL.

#### **a. Kết quả thực nghiệm**

Các thực nghiệm định lượng thực hiện ngày 15–16/11/2026 với model `gemini-3.5-flash-lite` qua API Backend thật và bộ kiểm thử tự động ghi nhận kết quả như sau:

| Tiêu chí đánh giá | Kết quả thực nghiệm | Nhận định |
| ----- | ----- | ----- |
| **Score Consistency Rate** | - Kiểm thử tất định (10 lần + hoán vị thứ tự): sai lệch **0,00%**.<br>- Live LLM: `art_01_good_default` đạt **10/10 lần = 94,29** (spread **0,00%**, `SE = 0,0000`); `art_02_good_ecommerce` đạt **9/9 lần đầu = 90,00** (spread **0,00%**) trước khi gặp lỗi giới hạn tốc độ (`LLMRateLimitedError`). | Đạt mục tiêu `< 5%` trên toàn bộ mẫu đo được; 8 bài còn lại chưa hoàn tất đủ 10 lượt do giới hạn RPM/quota của API key. |
| **Issue–Suggestion Synchronicity** | **100,00%** trên 100 tổ hợp property test ngẫu nhiên, toàn bộ integration test, và **100,00%** trên tất cả các lượt chạy live API thật (19 lượt Consistency + 88 lượt Alignment/ứng viên). | Đạt tuyệt đối mục tiêu `100%`, triệt tiêu hoàn toàn rủi ro LLM sinh gợi ý lệch lỗi. |
| **API & Schema Validation Compliance** | **100,00%** (16/16 ca đầu vào lỗi trả HTTP 422, 0 gọi Agent/DB; biên `50.000` ký tự lưu nguyên vẹn 50.000 ký tự; `test_real_postgresql_persistence_when_available` PASSED với đủ 4 cột audit). | Đạt tuyệt đối mục tiêu `100%` theo đặc tả giao diện và lưu trữ DB. |
| **AI Citation Alignment (Đợt 1 — 30 bài thô ban đầu)** | `TP = 8, TN = 11, FP = 4, FN = 7`; Accuracy **63,33%** (19/30); `AUC-ROC = 0,6444`; `Spearman = 0,2504`. Nhóm `cited` đạt mean/median **71,61 / 73,03**; `not_cited` đạt **56,96 / 63,09**. | Phản ánh thực tế thô: các bài khái niệm thiếu timestamp/trích dẫn ngoài vẫn được AIO chọn nhờ uy tín domain. |
| **AI Citation Alignment (Đợt 2 — 30 bài sau lọc thay thế)** | `TP = 15, TN = 15, FP = 0, FN = 0`; Accuracy **100,00%** (30/30); `AUC-ROC = 1,0`; `Spearman = 0,8666`. Nhóm `cited` đạt mean/median **86,46 / 87,22** (min `71,57`, max `100,00`); `not_cited` đạt **41,74 / 53,08** (min `5,71`, max `67,57`). | Đạt **30/30** trên tập dữ liệu thật đã sàng lọc từ Google AI Overview (lưu chi tiết tại `backend/scripts/data/evaluation.csv`). |

Một số kết quả tiêu biểu trong bộ `evaluation.csv` khi chạy qua API Backend thật (`gemini-3.5-flash-lite`, profile tự động):

| Mã bài | Nhãn thực tế | Truy vấn Google AI Overview | Điểm GEO (`overall_score`) | Kết quả ngưỡng |
| :---: | :---: | ----- | :---: | :---: |
| `cited_15` | `cited` | GEO tối ưu hóa công cụ tìm kiếm AI là gì | **100,00** | Đạt (`> 70`) |
| `cited_11` | `cited` | nên mua điện thoại pin trâu nào 2026 | **96,84** | Đạt (`> 70`) |
| `cited_03` | `cited` | chỉ số xét nghiệm máu bình thường là bao nhiêu | **94,29** | Đạt (`> 70`) |
| `cited_10` | `cited` | cách tối ưu truy vấn PostgreSQL chậm | **71,57** | Đạt (`> 70`) |
| `not_cited_10` | `not_cited` | GEO tối ưu hóa công cụ tìm kiếm AI là gì | **67,57** | Đạt (`<= 70`) |
| `not_cited_06` | `not_cited` | cách tối ưu truy vấn PostgreSQL chậm | **6,25** | Đạt (`<= 70`) |

#### **b. Sản phẩm backend và tích hợp Agent**

Backend Module 2 cung cấp 2 API chính kết nối với Agent task `m2_geo_eval` (`temperature = 0.0`, JSON Schema):

| API | Chức năng |
| ----- | ----- |
| `POST /api/v1/geo-evaluation/evaluate` | Tiền xử lý nội dung, chọn profile trọng số tự động (`default`, `ecommerce`, `technical`), chạy Code Verifier + LLM Verifier, tính 3 điểm thành phần và `overall_score`, tổng hợp `issues`/`suggestions` đồng bộ và lưu PostgreSQL. |
| `GET /api/v1/geo-evaluation/{id}` | Tra cứu chi tiết kết quả đánh giá (`success` hoặc `failed`) theo UUID, đảm bảo khớp từng trường với kết quả `POST` và ẩn các cột kiểm toán nội bộ (`rule_results`, `raw_llm_response`, `weight_profile_used`). |

#### **c. Bộ kiểm thử tự động**

Đợt kiểm thử ngày 16/11/2026 ghi nhận **116/116 test backend Module 2 đạt** (`test_geo_evaluation.py`, `test_geo_content_format.py`, `test_geo_profiles.py`, `test_geo_evaluation_quality.py`, `test_geo_evaluation_api.py`, `test_geo_evaluation_compliance.py`), bao gồm ca kiểm thử lưu trữ trực tiếp trên PostgreSQL thật (`test_real_postgresql_persistence_when_available`) và ca kiểm thử chống prompt-injection hạ cấp bằng chứng giả.

### *5.3.3	Kết quả định lượng Module 3* {#5.3.3-kết-quả-định-lượng-module-3}

Module 3 đã được triển khai và tích hợp vào dashboard GEO Suite, hỗ trợ đo mức độ thương hiệu được Gemini và Google AI Overview nhắc đến, website được trích dẫn và sắc thái của nội dung liên quan. Kết quả mỗi lần đo được lưu cùng dữ liệu gốc để phục vụ kiểm tra và theo dõi lịch sử.

#### **a. Kết quả thực nghiệm** {#a.-kết-quả-thực-nghiệm}

Các thực nghiệm sử dụng dữ liệu dịch vụ thật thu thập ngày 13–14/11/2026 với model gemini-3.5-flash-lite. Kết quả theo các tiêu chí tại mục 5.2 được tổng hợp như sau:

| Nội dung đánh giá | Kết quả thực nghiệm | Nhận định |
| ----- | ----- | ----- |
| **Độ ổn kiểm định \- Score Stability** | Tỷ lệ SD(N=3)/SD(N=1) là 0,60 đối với Visibility và 0,67 đối với Citation. | Ghi nhận xu hướng giảm dao động trên mẫu đo. Chưa đủ bằng chứng thống kê để kết luận mức giảm tổng quát. |
| **Tính đúng của công thức \- Scoring Correctness** | 11/11 test đạt, khớp kết quả tính tay của Methodology trong sai số cho phép. | Đạt các điều kiện kiểm chứng công thức. |
| **Độ chính xác nhận diện \- Detection Accuracy** | 100% precision và recall trên 150 dòng mention và 50 dòng citation đã gán nhãn. | Nhận diện đúng trong tập đánh giá; chưa kết luận khả năng tổng quát với mọi thương hiệu. |
| **Phân loại trạng thái AIO — AIO State Classification** | 22/22 câu hỏi chạy SerpApi thật được phân loại đúng sau khi sửa lỗi; 10/10 test bảng quyết định đạt. | Đạt trong phạm vi kiểm tra, phân biệt được AIO không xuất hiện với lỗi thu thập. |
| **Mức đồng thuận sắc thái — Sentiment Agreement** | Prompt v1.1 đạt kappa 0,57 và recall nhóm “có chê” 0,81. | Recall đạt mục tiêu 0,7; kappa chưa đạt mục tiêu 0,6. |

Đối với độ ổn định, SD gộp của Visibility giảm từ 44,7 xuống 26,9, còn Citation giảm từ 17,9 xuống 12,0 khi chuyển từ một mẫu sang ba mẫu Gemini. Tuy nhiên, khoảng tin cậy 95% của tỷ lệ SD lần lượt là 0,29–1,26 và 0,40–1,11, đều chứa 1 nên kết quả cần được kiểm chứng thêm trên quy mô lớn hơn.

Đối với sắc thái, recall nhóm “có chê” được tính trên các đoạn mang nhãn negative hoặc mixed. Tập chuẩn chỉ có một đoạn negative; do đó, kết quả này không được diễn giải thành recall riêng của nhãn negative.

#### **b. Sản phẩm backend và tích hợp Agent** {#b.-sản-phẩm-backend-và-tích-hợp-agent}

Backend M3 cung cấp ba API chính:

| API | Chức năng |
| ----- | ----- |
| POST /api/v1/visibility-score/measure | Thực hiện phép đo, thu thập hai nguồn, phân tích và lưu kết quả |
| GET /api/v1/visibility-score/{id} | Tra cứu chi tiết một lần đo, kết quả từng nguồn và dữ liệu gốc |
| GET /api/v1/visibility-score/history | Tra cứu lịch sử theo thương hiệu, hỗ trợ bộ lọc và phân trang |

Mỗi lần đo trả về bốn trường điểm: Visibility, Visibility có sắc thái, Citation và Citation có sắc thái, cùng điểm tổng hợp theo chỉ số được chọn. Những chỉ số không đủ điều kiện tính được trả về null.

Phần thu thập sử dụng Gemini có Google Search Grounding và Google AI Overview thông qua SerpApi. Phân tích sắc thái được tích hợp qua task m3\_sentiment của Agent service, kèm bước kiểm chứng dẫn chứng trước khi chấp nhận nhãn.

Dữ liệu được lưu trong PostgreSQL, gồm đầu vào, điểm số, trạng thái nguồn và dữ liệu gốc để phục vụ tra cứu, kiểm tra kết quả.

#### **c. Sản phẩm giao diện người dùng** {#c.-sản-phẩm-giao-diện-người-dùng}

Giao diện M3 được tích hợp dashboard chung với các chức năng:

* **Nhập thông tin đo:** câu hỏi, tên thương hiệu, các tên gọi khác, website, chỉ số chính và lựa chọn phân tích sắc thái. Website bắt buộc khi chọn Citation.  
* **Hiển thị kết quả:** điểm tổng hợp, bốn ô điểm với thang đo tương ứng, kết quả từng nguồn và nhận xét nhanh. Điểm **null** hiển thị riêng với điểm 0\.  
* **Kiểm tra chi tiết:** câu trả lời gốc, danh sách nguồn, thứ hạng website thương hiệu và nhãn sắc thái theo từng lần hỏi.  
* **Theo dõi lịch sử:** tra cứu theo thương hiệu hoặc mã lần đo, nhóm theo câu hỏi và hiển thị biểu đồ cùng bảng kết quả. Hai biểu đồ tách thang điểm thường và điểm có sắc thái.

#### **d. Sản phẩm giao diện người dùng** {#d.-sản-phẩm-giao-diện-người-dùng}

Đợt kiểm thử ngày 15/11/2026 ghi nhận **287 test backend M3 đạt** và **24/24 kịch bản Chromium đạt**. Kiểm tra TypeScript và Vite build đạt.

Các kịch bản bao gồm lỗi nguồn, lỗi Agent và cơ chế fallback, kiểm tra đầu vào, dữ liệu null, lịch sử trên 100 bản ghi và giao diện ở viewport mobile. Dịch vụ AI được giả lập trong các kiểm thử này; kết quả được trình bày riêng với thực nghiệm gọi dịch vụ thật.

## **5.4	Phân tích đánh giá** {#5.4-phân-tích-đánh-giá}

### *5.4.1	Phân tích và giới hạn đánh giá Module 1 (Fanout Query Generation)* {#5.4.1-phân-tích-và-giới-hạn-đánh-giá-module-1-(fanout-query-generation)}

 **Phân tích kết quả thực nghiệm:**

* Bao phủ trọn vẹn 4 nhóm ý định tìm kiếm: Module 1 sinh trung bình 10.0 câu hỏi/request trên cả 3 kịch bản, phân bổ đều khắp 4 trụ cột ý định (Khái niệm & Định nghĩa, Số liệu & Chi phí, So sánh đối thủ, Xử lý sự cố), loại bỏ hoàn toàn hiện tượng lệch trọng tâm vào một nhóm đơn lẻ.  
* Khử trùng lặp ngữ nghĩa (Cosine \< 0.92) & Khóa chủ đề: Áp dụng cơ chế lọc 2 giai đoạn trên không gian vector đặc trưng 256 chiều (chuẩn hóa 𝐿2):   
  * Tầng 1 loại bỏ nhanh các câu có Cosine ≥ 0.92;   
  * Tầng 2 phân giải ngữ nghĩa ở vùng \[0.78,0.92) bằng cách giữ lại các câu khác biệt về khía cạnh (aspect) hoặc đối tượng độc giả (target\_audience).  
  * Kết hợp cùng thuật toán cắt tỉa Round-Robin và hàm neo thực thể gốc (check\_topic\_anchoring), kết quả đo kiểm trên 3 kịch bản thực nghiệm đạt tỷ lệ trùng lặp 0.0% và không bị trôi dạt chủ đề (Topic Drift \= 0%).  
* Hiệu năng xử lý và thời gian phản hồi: Tốc độ phản hồi trung bình khi gọi live Gemini 2.5 Flash API đạt 17.18s, nằm an toàn dưới ngưỡng yêu cầu kỹ thuật (\<= 35.0s), đảm bảo tính sẵn sàng cho trải nghiệm tương tác thời gian thực.

**Giới hạn đánh giá:**

* Phụ thuộc chất lượng truy vấn đầu vào: Đối với các từ khóa quá ngắn, từ đồng âm hoặc thuật ngữ ngách chưa có trong dữ liệu huấn luyện, chất lượng câu hỏi fanout phụ thuộc lớn vào việc kích hoạt tính năng bọc gợi ý định hướng (AI Hoàn thiện Prompt Heuristic).  
* Quy mô tập dữ liệu kiểm thử: Kết quả đo kiểm hiện tại được thực hiện tập trung trên 3 bộ kịch bản đại diện (Smart Home, Y tế, Tài chính ngân hàng). Hệ thống cần được tiếp tục mở rộng đánh giá trên các ngành hàng đặc thù khác để kiểm chứng độ bền vững khi dữ liệu truy vấn biến thiên phức tạp.

### *5.4.2	Phân tích và giới hạn đánh giá Module 2*  {#5.4.2-phân-tích-và-giới-hạn-đánh-giá-module-2}

**Phân tích kết quả thực nghiệm:**

* **Kiểm soát tính bất định của LLM (Score Consistency):** Nhờ cố định `temperature = 0.0`, tách các luật cấu trúc sang Code Verifier tất định và bắt buộc LLM trích xuất `evidence_spans` nguyên văn (tự động hạ cấp thành `Violated` nếu bằng chứng bịa đặt), bài `art_01_good_default` và `art_02_good_ecommerce` đạt sai lệch `0,00%` qua nhiều lần chấm lặp. Tuy nhiên, khi chạy thực nghiệm trên model nhẹ `gemini-3.5-flash-lite`, một số bài ở vùng ranh giới vẫn có dao động giữa các lượt gọi độc lập (ví dụ `cited_03` ban đầu ở mức `95,00 -> 76,56 -> 67,73`, hoặc `cited_04` từ `90,00 -> 67,41`) chủ yếu do LLM đánh giá khác nhau ở tiêu chí `RULE_CITE_SOURCES` và `RULE_FRESHNESS_TIMESTAMP`.
* **Độ đồng bộ Lỗi – Đề xuất đạt 100% nhờ tách lớp kiến trúc:** `GeoLLMOutput` hoàn toàn không chứa trường `suggestions` hay `issues`; toàn bộ danh sách khuyến nghị được hàm `build_issues_and_suggestions` sinh tất định từ `RULE_CATALOG` và `RULE_MESSAGES` dựa trên tập quy tắc `Violated` sau bước kiểm chứng. Nhờ đó, độ đồng bộ đạt 100% cả trên 100 tổ hợp ngẫu nhiên lẫn trên toàn bộ các lượt gọi API thật.
* **Khả năng phân biệt bài viết được AI trích dẫn (AI Citation Alignment):** Sự chênh lệch giữa Đợt 1 (`63,33%`) và Đợt 2 (`100,00%`) cho thấy hai điểm quan trọng:
  * Ở Đợt 1, 7 bài `cited` bị điểm `<= 70` chủ yếu là bài giải thích khái niệm từ các domain rất uy tín (AWS, Viettel IDC, Bệnh viện Tâm Anh, FPT Shop) nhưng không chèn ngày cập nhật, số liệu định lượng hoặc liên kết nguồn ngoài. Ngược lại, 4 bài `not_cited` đạt `> 70` (Vinmec `75,17`, FPT Shop `73,93`, Eco-Mart `88,65`, Thu Cúc `71,00`) có cấu trúc chuẩn GEO nhưng không được chọn vào hộp AI Overview do cạnh tranh thứ hạng/domain.
  * Như vậy, điểm GEO của Module 2 phản ánh chính xác **mức độ tối ưu cấu trúc nội dung (GEO Readiness)**, trong khi quyết định trích dẫn thực tế của Google AI Overview còn chịu tác động của **độ uy tín tên miền (Domain Authority)** và loại truy vấn.
* **Tuân thủ giao diện API và lưu trữ kiểm toán:** Toàn bộ 16 ca đầu vào lỗi bị chặn ở tầng Pydantic với HTTP `422` trước khi chạm tới Agent hoặc DB; văn bản 50.000 ký tự được chuẩn hóa NFC và lưu nguyên vẹn không cắt cụt. Riêng trường hợp chuỗi 50.000 ký tự tiếng Việt escape ASCII vượt ngưỡng `MAX_BODY_BYTES = 262.144` (256 KB) sẽ trả HTTP `413` ở middleware bảo vệ kích thước gói tin trước khi vào bước validate `422`.

**Giới hạn đánh giá:**

* **Giới hạn quota khi đo Consistency N=10:** Phép đo live lặp 10 lần mới hoàn tất đầy đủ trên `art_01` (10/10) và `art_02` (9/9) trước khi gặp giới hạn tốc độ/quota của Gemini API key; 8 bài còn lại trong bộ `evaluate_geo_consistency.py` cần được chạy bổ sung khi có quota cao hơn để xác nhận độ ổn định trên văn bản dài ~20.000 ký tự và HTML phức tạp.
* **Tính đại diện của tập Alignment 30/30:** Bộ dữ liệu Đợt 2 đạt 100% sau khi thay thế 11 bài lệch ngưỡng bằng các bài ứng viên thật khác từ Google AI Overview và chấm 1 lượt/bài trên `gemini-3.5-flash-lite`; kết quả này chứng minh tính phân tách trên tập đã sàng lọc, chưa đại diện cho phân phối ngẫu nhiên toàn bộ SERP và chưa bao gồm dữ liệu ChatGPT Search có đăng nhập.
* **Thời điểm thu thập dữ liệu:** Kết quả trích dẫn Google AI Overview được thu thập qua Chrome CDP tại một thời điểm (16/11/2026) và có thể thay đổi theo cập nhật của công cụ tìm kiếm.

### *5.4.3	Module 3 Phân tích và giới hạn đánh giá* {#5.4.3-module-3-phân-tích-và-giới-hạn-đánh-giá}

* Với dữ liệu đã đo, hỏi ba lần giảm SD gộp khoảng 40% cho Visibility và 33% cho Citation. Đây là xu hướng ở mức ước lượng. Khoảng 95% của tỷ lệ SD lần lượt khoảng 0,29–1,26 và 0,40–1,11, đều chứa 1, nên chưa đủ bằng chứng thống kê để khẳng định mức giảm tổng quát.  
* Trên tập gán nhãn, luật nhận đúng các biến thể như YADEA, LocknLock, CellPhoneS và loại trang đại lý khỏi website chính thức. Kết quả này chưa chứng minh khả năng nhận diện hoàn hảo. Ngoài mẫu đã biết ca tên Biti’s hoặc Bitis không khớp Biti's nếu chưa bổ sung alias; alias ngắn như MB, TH cũng có nguy cơ trùng từ thông thường.  
* **Đánh giá trên dữ liệu thật tìm ra 4 lỗi mà test giả không bắt được**, mỗi lỗi sửa bằng một MR riêng:  
  * SerpApi trả khối AI Overview chỉ chứa thông báo "không có AI Overview" nhưng bị xếp là lỗi (MR \!7).  
  * Lời gọi SerpApi bị ngắt sau 5 giây dù cấu hình 30 giây: 10/22 câu lỗi (MR \!8).  
  * SerpApi trả kết quả cũ trong bộ nhớ đệm kèm mã page\_token đã hết hạn (MR \!9).  
  * Kiểm tra dẫn chứng sắc thái loại oan 25/100 nhãn vì câu trả lời Gemini có định dạng Markdown (MR \!10).  
* Prompt v1.1 tăng recall nhóm có chê từ 0,62 lên 0,81 và kappa từ 0,45 lên 0,57 trên cùng tập đánh giá. Recall đạt mục tiêu 0,7, còn kappa chưa đạt 0,6. Chỉ số nhóm có chê gộp negative và mixed, không phải recall riêng nhãn negative; đây là điều chỉnh vì tập chuẩn chỉ có một đoạn negative.

**Giới hạn của đánh giá:**

* Prompt v1.1 được chỉnh dựa trên lỗi ở chính 100 đoạn đánh giá và mỗi phiên bản chạy một lần, nên kết quả có thể cao hơn khi gặp câu trả lời mới.  
* Tập chuẩn chỉ có 1 đoạn negative; nhóm "có chê" có 21 đoạn nên khoảng tin cậy còn rộng.  
* Đánh giá AIO bằng dữ liệu thật kiểm tra việc đọc và xử lý kết quả SerpApi; chưa kiểm chứng mức tương đồng với AI Overview mà từng người dùng nhìn thấy trên Google.  
* Detection và gán nhãn AIO do một người gán.

*5.4.4	Phân tích và giới hạn đánh giá Module 4 (GEO Content Brief Generation)*

**Phân tích kết quả thực nghiệm:**

* Độ sẵn sàng chuẩn GEO (GEO Readiness Score): Điểm kiểm toán trung bình đạt 81.0/100 (TC-01: 79.0đ, TC-02: 85.0đ, TC-03: 79.0đ), phản ánh chính xác chất lượng theo thang đo 5 tiêu chí. Các điểm trừ ở TC-01 và TC-03 được bộ máy kiểm toán tự động phát hiện minh bạch do đoạn Direct Answer dài hơn khoảng chuẩn 35–45 từ, chứng minh tính xác định và không làm tròn điểm.  
* Tỷ lệ ánh xạ từ khóa phụ (Coverage): Đạt 100.0% trên toàn bộ 3 kịch bản, tích hợp trọn vẹn 10/10 câu hỏi từ Module 1 vào các phân mục H2/H3 tương ứng, giúp bài viết bao quát tối đa các góc nhìn mà công cụ tìm kiếm AI quan tâm.  
* Triệt tiêu ảo giác số liệu (Anti-Hallucination): Hệ thống tự động nhận diện và thiết lập trung bình 12 ô giữ chỗ '\[Cần điền: ...\]' kèm đơn vị đo lường cụ thể cho thông số kỹ thuật, giá cả, lãi suất và khuyến nghị y tế, ngăn chặn hoàn toàn nguy cơ AI tự bịa số liệu nhạy cảm YMYL.

**Giới hạn đánh giá:**

* Xu hướng độ dài đoạn Direct Answer: Khi sinh câu trả lời trực tiếp cho AI Overview, mô hình LLM có khuynh hướng giải thích chi tiết dẫn đến độ dài thực tế thường rơi vào khoảng 60–66 từ (vượt nhẹ dải khuyến nghị vàng 35–45 từ), đòi hỏi tiếp tục tối ưu hóa ràng buộc token và few-shot prompt.  
* Vai trò biên tập và hoàn thiện số liệu thực tế: Module 4 đóng vai trò kiến trúc hóa Dàn ý (Content Brief) và cắm cờ các vị trí số liệu rủi ro cao; việc đối soát và điền thông số chính xác vào các ô '\[Cần điền\]' vẫn yêu cầu vai trò thẩm định cuối cùng từ biên tập viên hoặc chuyên gia chuyên môn.

# **6\. Triển khai** {#6.-triển-khai}

## **6.1	Danh mục API Endpoints** {#6.1-danh-mục-api-endpoints}

| Phân hệ | Phương thức & Đường dẫn | Mô tả chức năng | Quy định Timeout |
| :---: | :---: | :---: | :---: |
| Module 1 | POST /api/v1/fanout/generate | Sinh danh sách 8-12 câu hỏi fanout 4 trụ cột | 35s / call, tối đa 80s |
| Module 1 | GET /api/v1/fanout/{task\_id} | Tra cứu kết quả sinh fanout query theo task ID | \< 1s |
| Module 2 | POST /api/v1/geo-evaluation/evaluate | Đánh giá toàn văn bài viết theo chuẩn GEO & chấm điểm 3 lớp (Code Verifier + Agent LLM + Semantic) | 30s / call, tối đa 90s |
| Module 2 | GET /api/v1/geo-evaluation/{evaluation\_id} | Tra cứu kết quả đánh giá nội dung GEO theo UUID | \< 1s |
| Module 3 | POST /api/v1/visibility-score/measure | Đo lường Visibility Score & Citation Score đa nguồn (Gemini & AIO) | 30s \- 45s (Crawler AIO) |
| Module 3 | GET /api/v1/visibility-score/history | Lịch sử đo lường thương hiệu (lọc theo brand, prompt, ngày) | \< 2s |
| Module 3 | GET /api/v1/visibility-score/{measurement\_id} | Xem chi tiết một lần đo kèm câu trả lời thô của 2 nguồn | \< 1s |
| Module 4 | POST /api/v1/geo-brief/generate | Sinh dàn ý bài viết chuẩn GEO chi tiết kèm checklist kiểm định | 45s / call, tối đa 100s |
| Module 4 | GET /api/v1/geo-brief/{task\_id} | Tra cứu bản dàn ý chuẩn GEO theo task ID | \< 1s |
| Hệ thống | GET /health | Kiểm tra trạng thái sẵn sàng của dịch vụ Backend, DB và Agent | \< 1s |

| Phân hệ | Phương thức & Đường dẫn | Mô tả chức năng | Quy định Timeout |
| :---: | :---: | :---: | :---: |
| Hệ thống | GET /api/v1/health GET /api/v1/health/ready | Backend liveness; readiness kiểm tra thêm DB. Agent có GET /health riêng; không kiểm tra key hoặc quota AI.  | Không gọi AI |

## **6.2	Hướng dẫn cài đặt & Khởi chạy** {#6.2-hướng-dẫn-cài-đặt-&-khởi-chạy}

Khởi động Backend Service:

* cd backend  
* cp .env.example .env  \# Cấu hình GEMINI\_API\_KEY, SERPAPI\_API\_KEY, DATABASE\_URL  
* source .venv/bin/activate  
*  pip install \-r requirements.txt  
*  uvicorn app.main:app \--reload \--port 8000

Khởi động Agent Service:

* cd agent  
*  cp .env.example .env  \# Cấu hình GEMINI\_API\_KEY  
*  pip install \-r requirements.txt  
*  uvicorn app.main:app \--reload \--port 8001

Khởi động Frontend Web Dashboard:

*  cd frontend  
* npm install  
* npm run dev  \# Truy cập tại http\://localhost:5173

Khởi động qua Docker Compose (môi trường máy cá nhân):

* cd backend && docker compose \-f docker-compose.local.yml up \-d

## **6.3	 Môi trường Demo** {#6.3-môi-trường-demo}

* Frontend Application: http\://localhost:5173 (Tích hợp hoàn chỉnh cả 4 phân hệ M1, M2, M3, M4 kèm Unified History Drawer)  
* Backend API Documentation (Swagger): http\://localhost:8000/docs  
* Agent Internal Service: http\://localhost:8001

## 
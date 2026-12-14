# User Stories — GEO Suite

**Mục đích của tài liệu:** Bổ sung cho SRS, giúp intern hiểu vì sao từng module tồn tại, ai sẽ dùng nó, và trong tình huống nào — trước khi đi vào chi tiết kỹ thuật. Đây không phải requirement kỹ thuật, mà là bối cảnh nghiệp vụ.

## Bối cảnh chung

GEO Suite là sản phẩm giúp đội ngũ content/SEO tại VCCorp (và khách hàng sử dụng GEO Suite) tối ưu nội dung để:

- Được các AI search engine (Gemini, ChatGPT, Google AI Overview...) trích dẫn/nhắc đến khi người dùng hỏi.
- Hiểu người dùng thực sự hỏi gì xoay quanh một chủ đề (không chỉ dựa vào từ khóa SEO truyền thống).
- Đo lường được hiệu quả GEO một cách định lượng, thay vì chỉ "cảm giác nội dung tốt".

Các persona chính tương tác (trực tiếp hoặc gián tiếp qua UI của GEO Suite):

| Persona | Vai trò |
|---|---|
| Content Strategist / SEO Specialist | Người lên kế hoạch nội dung, cần biết nên viết về chủ đề gì, viết như thế nào |
| Content Writer / Editor | Người viết bài, cần biết bài đã đạt chuẩn GEO chưa, cần sửa gì |
| Growth/Marketing Manager | Người cần báo cáo hiệu quả GEO theo thời gian cho brand/khách hàng |
| GEO Suite Backend/Product (Dan & team) | Người vận hành hệ thống, cần dữ liệu có cấu trúc, đáng tin cậy, dễ audit |

---

## Module 1 — Fanout Query Generation

### Vì sao module này tồn tại

Khi một người dùng hỏi AI (Gemini, ChatGPT...) về một chủ đề, AI không chỉ dựa vào 1 câu hỏi gốc mà thường tự mở rộng thành nhiều truy vấn phụ liên quan (đây gọi là "fanout") để tổng hợp câu trả lời. Nếu Content Strategist muốn nội dung của mình được AI trích dẫn, họ cần biết những câu hỏi phụ nào AI có thể sẽ tự sinh ra xoay quanh chủ đề của họ, để viết nội dung bao phủ đủ các câu hỏi đó.

### User Stories

**US-1.1**
Là một Content Strategist, tôi muốn nhập một chủ đề (topic) và mô tả mục tiêu (prompt), để hệ thống sinh ra danh sách các câu hỏi/truy vấn mở rộng (fanout queries) mà người dùng hoặc AI có thể quan tâm xoay quanh chủ đề đó, giúp tôi biết nội dung cần bao phủ những khía cạnh nào.

**US-1.2**
Là một Content Strategist, tôi muốn có thể cung cấp thêm một "optimize prompt" (ví dụ: định hướng theo ngành hàng, theo đối tượng khách hàng cụ thể), để kết quả fanout sát với nhu cầu thực tế của tôi hơn là kết quả chung chung.

**US-1.3**
Là một Content Writer, tôi muốn xem lại một lần sinh fanout trước đó (theo id), để tham chiếu lại khi viết bài mà không cần generate lại từ đầu.

**US-1.4**
Là hệ thống GEO Suite (phía backend), tôi cần fanout queries trả về có cấu trúc rõ ràng (không phải văn bản tự do), để có thể hiển thị lên UI dưới dạng danh sách/checklist cho người dùng.

### Điều intern cần ghi nhớ khi thiết kế

Giá trị cốt lõi của module này là: **giúp người dùng không bỏ sót câu hỏi liên quan**. Vì vậy chất lượng fanout (độ liên quan, độ đa dạng, không trùng lặp) quan trọng hơn số lượng.

---

## Module 2 — GEO Content Evaluation

### Vì sao module này tồn tại

Sau khi viết xong một bài, Content Writer/Editor cần biết: "Bài này đã đủ tốt để được AI trích dẫn/nhắc đến chưa?" — tương tự như cách các công cụ SEO truyền thống chấm điểm on-page SEO, nhưng ở đây tiêu chí là cho GEO (khác với SEO truyền thống: AI quan tâm đến tính rõ ràng, khả năng trích dẫn, độ tin cậy... hơn là mật độ từ khóa).

### User Stories

**US-2.1**
Là một Content Writer, tôi muốn dán nội dung bài viết của mình vào hệ thống, kèm topic/keyword/brand liên quan, để nhận được một điểm số tổng thể (overall score) đánh giá mức độ "GEO-ready" của bài viết.

**US-2.2**
Là một Content Writer, tôi muốn thấy điểm số được chia theo từng tiêu chí cụ thể (không chỉ 1 con số duy nhất), để biết chính xác phần nào của bài cần cải thiện (ví dụ: cấu trúc, độ rõ ràng, mức độ đề cập entity...).

**US-2.3**
Là một Content Writer, tôi muốn nhận được danh sách các "issue" cụ thể được phát hiện trong bài (ví dụ: thiếu định nghĩa rõ ràng ở đầu bài, thiếu trích dẫn nguồn...), để tôi biết chính xác cần sửa ở đâu thay vì chỉ có điểm số chung.

**US-2.4**
Là một Content Writer, tôi muốn nhận được gợi ý cải thiện (suggestions) cụ thể, có thể hành động được ngay, thay vì nhận xét chung chung.

**US-2.5**
Là một Editor quản lý nhiều bài viết, tôi muốn có thể tra lại kết quả đánh giá một bài đã chấm trước đó (theo id), để so sánh trước/sau khi bài được chỉnh sửa.

### Điều intern cần ghi nhớ khi thiết kế

Người dùng cuối là content writer — không phải kỹ sư. Issues và suggestions cần dễ hiểu, cụ thể, hành động được, không phải thuật ngữ kỹ thuật khó hiểu.

---

## Module 3 — Visibility Score / Citation Score

### Vì sao module này tồn tại

Sau khi đã tối ưu nội dung, câu hỏi tiếp theo của Marketing Manager/brand là: "Vậy brand của tôi có thực sự xuất hiện/được trích dẫn khi người dùng hỏi AI về chủ đề này không?" — đây là chỉ số đo lường kết quả thực tế (outcome), khác với Module 2 (đo lường chất lượng nội dung — leading indicator).

Ví dụ: Marketing Manager của một brand mỹ phẩm muốn biết: khi người dùng hỏi Gemini hoặc Google AI Overview về "kem chống nắng tốt cho da dầu", brand của họ có được nhắc đến/trích dẫn hay không, và xu hướng này thay đổi thế nào theo thời gian.

### User Stories

**US-3.1**
Là một Growth/Marketing Manager, tôi muốn nhập một prompt (câu hỏi mẫu người dùng có thể hỏi) và tên brand/entity của mình, để hệ thống kiểm tra xem brand có được nhắc đến/trích dẫn trên Gemini và Google AI Overview hay không.

**US-3.2**
Là một Growth/Marketing Manager, tôi muốn nhận được một điểm số tổng hợp (aggregated score) từ cả hai nền tảng (Gemini + Google AI Overview), để có một con số duy nhất dễ theo dõi, thay vì phải tự so sánh 2 kết quả riêng lẻ.

**US-3.3**
Là một Growth/Marketing Manager, tôi muốn xem lại lịch sử đo lường (historical measurement) của brand mình theo thời gian, để biết mức độ visibility/citation đang tăng hay giảm, từ đó đánh giá hiệu quả các nỗ lực tối ưu GEO.

**US-3.4**
Là hệ thống, khi Google AI Overview không xuất hiện cho một prompt cụ thể (không phải mọi câu hỏi đều có AI Overview), tôi cần phân biệt rõ trường hợp này với trường hợp "brand không được nhắc đến", để không làm sai lệch điểm số.

**US-3.5**
Là đội vận hành hệ thống (Dan & team), chúng tôi cần dữ liệu response thô từ cả hai nguồn được lưu lại, để có thể kiểm tra/debug khi điểm số có vẻ bất thường hoặc khi cần cải thiện cách detect mention/citation.

### Điều intern cần ghi nhớ khi thiết kế

Đây là module có rủi ro kỹ thuật cao nhất (phụ thuộc Playwright scrape Google AI Overview, có thể bị thay đổi UI/chặn bot). Về mặt nghiệp vụ, **độ tin cậy của dữ liệu quan trọng hơn tốc độ** — một điểm số sai sẽ khiến brand đưa ra quyết định sai.

---

## Module 4 — GEO Brief Generation

### Vì sao module này tồn tại

Trước khi viết bài (khác với Module 2 là đánh giá sau khi viết), Content Strategist cần một "content brief" — bản định hướng cho biết nên viết gì, theo cấu trúc nào, để bài viết ngay từ đầu đã có khả năng cao được AI trích dẫn, thay vì viết xong rồi mới sửa.

### User Stories

**US-4.1**
Là một Content Strategist, tôi muốn nhập một keyword chính và topic, để hệ thống sinh ra một GEO Content Brief định hướng cho người viết, thay vì phải tự nghiên cứu và lên outline thủ công.

**US-4.2**
Là một Content Strategist, tôi muốn có thể cung cấp thêm các subkeyword liên quan, để brief sinh ra bao quát đầy đủ hơn các khía cạnh phụ của chủ đề.

**US-4.3**
Là một Content Writer nhận brief từ Strategist, tôi muốn brief có cấu trúc rõ ràng, nhất quán giữa các lần generate (không phải mỗi lần một định dạng khác nhau), để tôi có thể áp dụng quy trình viết bài lặp lại được.

**US-4.4**
Là một Content Strategist, tôi muốn có thể xem lại một brief đã tạo trước đó (theo id), để chia sẻ lại cho writer khác hoặc đối chiếu khi cần.

### Điều intern cần ghi nhớ khi thiết kế

Brief là input cho con người (content writer), không phải chỉ để máy đọc — vì vậy cấu trúc brief cần rõ ràng, có thứ tự ưu tiên, dễ chuyển thành outline thực tế, tương tự như Module 1 và khác với việc chỉ trả về văn bản tự do.

---

## Mối liên hệ giữa 4 module trong một quy trình thực tế

*(minh họa, không bắt buộc implement liên kết)*

```
1. Content Strategist muốn viết về 1 chủ đề mới
        │
        ▼
[Module 1] Fanout Query Generation
→ Biết người dùng/AI thường hỏi gì về chủ đề này
        │
        ▼
[Module 4] GEO Brief Generation
→ Từ keyword + insight ở trên, sinh brief định hướng viết bài
        │
        ▼
Content Writer viết bài dựa trên brief
        │
        ▼
[Module 2] GEO Content Evaluation
→ Chấm điểm bài viết, phát hiện issue, đề xuất sửa
        │
        ▼
Bài viết được publish
        │
        ▼
[Module 3] Visibility/Citation Score
→ Theo dõi theo thời gian xem brand có được AI nhắc đến/trích dẫn không
```

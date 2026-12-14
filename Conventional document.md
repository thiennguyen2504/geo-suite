

# QUY ƯỚC PHÁT TRIỂN VÀ THIẾT KẾ BACKEND

## 1. Quy ước sử dụng Git và GitLab

### 1.1. Quản lý branch

* `main`: Branch chứa phiên bản ổn định, phục vụ triển khai theo quy trình của dự án.
* `dev`: Branch tích hợp các chức năng đang phát triển.
* Các branch chức năng được tạo từ branch đích tương ứng, thường là `dev`.

Quy ước đặt tên branch:

* `feat/<feature-name>`: Phát triển chức năng mới.
* `fix/<bug-name>`: Sửa lỗi.
* `refactor/<module-name>`: Tái cấu trúc code.
* `docs/<document-name>`: Cập nhật tài liệu.

Ví dụ: `feat/opportunity-scoring`.

Không commit trực tiếp lên branch dùng chung như `main` hoặc `dev`. Mọi thay đổi phải được thực hiện trên branch riêng và tích hợp thông qua Merge Request (MR).

### 1.2. Đồng bộ branch và rebase

Trước khi bắt đầu làm việc, cần cập nhật branch đích mới nhất.

Ví dụ, khi phát triển chức năng từ `dev`:

```bash
git fetch origin
git switch dev
git pull --ff-only origin dev
git switch -c feat/my-feature
```

Trong quá trình phát triển, cần thường xuyên đồng bộ branch chức năng với branch đích để hạn chế conflict khi tạo MR.

```bash
git fetch origin
git rebase origin/dev
```

Nếu xảy ra conflict:

```bash
# Giải quyết conflict trong các file
git add <resolved-files>
git rebase --continue
```

Nếu muốn hủy quá trình rebase và quay về trạng thái trước khi thực hiện:

```bash
git rebase --abort
```

Sau khi rebase branch đã được push lên remote, cần cập nhật remote bằng:

```bash
git push --force-with-lease
```

**Lưu ý:**

* Chỉ rebase branch cá nhân hoặc branch mà team đã thống nhất được phép viết lại lịch sử.
* Không tự ý rebase và force push các branch dùng chung.
* Ưu tiên `--force-with-lease` thay vì `--force` để hạn chế ghi đè thay đổi của người khác.

### 1.3. Commit message

Sử dụng định dạng:

`<type>(<scope>): <description>`

Các loại commit phổ biến:

* `feat`: Thêm chức năng.
* `fix`: Sửa lỗi.
* `refactor`: Tái cấu trúc code.
* `docs`: Cập nhật tài liệu.
* `test`: Bổ sung hoặc cập nhật test.
* `chore`: Công việc bảo trì.

Ví dụ:

```text
feat(opportunities): add opportunity scoring engine
fix(citations): handle missing brand variants
refactor(agents): separate agent invocation logic
```

Commit message cần thể hiện rõ mục đích thay đổi. Tránh sử dụng các nội dung chung chung như `update code`, `fix bug` hoặc `changes`.

### 1.4. Quy trình tạo Merge Request

Quy trình chuẩn:

1. Tạo branch từ branch đích.
2. Phát triển chức năng và commit các thay đổi.
3. Đồng bộ branch với branch đích bằng rebase khi cần.
4. Chạy các kiểm tra cần thiết và push branch lên GitLab.
5. Tạo MR vào đúng branch đích.
6. Review code, xử lý nhận xét và cập nhật MR.
7. Chỉ merge khi đáp ứng các điều kiện review và CI của dự án.

Mỗi MR cần:

* Có tiêu đề thể hiện rõ chức năng hoặc lỗi được xử lý.
* Mô tả phạm vi thay đổi và cách kiểm tra.
* Chỉ chứa những thay đổi liên quan đến task.
* Không đưa vào các file sửa đổi ngoài phạm vi công việc.
* Được review và phê duyệt theo quy định của repository.

**Nguyên tắc:** Không tự ý merge khi chưa đáp ứng điều kiện phê duyệt của dự án. Không sử dụng một MR để gộp nhiều chức năng không liên quan nếu có thể tách riêng.

---

## 2. Quy ước thiết kế hệ thống

### 2.1. Phân chia trách nhiệm giữa Backend và Agent

Hệ thống cần phân định rõ trách nhiệm giữa Backend và Agent.

**Backend chịu trách nhiệm:**

* Tiếp nhận và xác thực request từ client.
* Xử lý nghiệp vụ và điều phối luồng thực thi.
* Truy vấn, lưu trữ, cập nhật và xóa dữ liệu.
* Quản lý transaction và tính toàn vẹn dữ liệu.
* Gọi Agent khi cần xử lý bằng mô hình AI.
* Kiểm tra, chuẩn hóa và xử lý kết quả Agent trả về.
* Trả response cho client.

**Agent chịu trách nhiệm:**

* Tiếp nhận input từ Backend.
* Thực hiện tác vụ được giao, chẳng hạn phân tích nội dung, sinh văn bản hoặc đánh giá dữ liệu.
* Trả kết quả theo định dạng đã thống nhất.

### 2.2. Nguyên tắc Stateless Agent

Agent phải được thiết kế theo nguyên tắc **stateless**, không phụ thuộc vào trạng thái lưu trữ lâu dài giữa các lần gọi.

* Agent không trực tiếp kết nối hoặc thao tác với database của hệ thống.
* Agent không tự thực hiện các thao tác CRUD hoặc truy vấn dữ liệu nghiệp vụ.
* Agent không tự quản lý trạng thái nghiệp vụ giữa các request.
* Mỗi lần gọi Agent cần nhận đủ dữ liệu đầu vào cần thiết để thực hiện tác vụ.
* Kết quả trả về phải tuân theo contract đã thống nhất với Backend.

Nếu Agent cần dữ liệu từ database, Backend phải truy vấn dữ liệu và truyền phần dữ liệu cần thiết vào input. Nếu kết quả Agent cần được lưu trữ, Backend chịu trách nhiệm thực hiện thao tác lưu.

Agent có thể sử dụng tài nguyên hoặc trạng thái kỹ thuật tạm thời phục vụ quá trình xử lý, nhưng không được trở thành nơi quản lý trạng thái nghiệp vụ chính thức của hệ thống.

### 2.3. Giao tiếp giữa Backend và Agent

* Backend gọi Agent thông qua interface hoặc API đã xác định.
* Input và output cần có cấu trúc rõ ràng, được định nghĩa bằng schema hoặc contract tương ứng.
* Backend chịu trách nhiệm xử lý timeout, lỗi kết nối, kết quả không hợp lệ và các trường hợp Agent không trả về kết quả mong đợi.
* Không để logic nghiệp vụ quan trọng chỉ tồn tại bên trong Agent nếu logic đó thuộc trách nhiệm của Backend.
* Không để Agent tự quyết định các thao tác ghi dữ liệu vào hệ thống.

**Luồng xử lý chuẩn:**

`Client → Backend → Database (đọc dữ liệu) → Agent → Backend (xử lý kết quả) → Database (ghi dữ liệu) → Client`

Tùy nghiệp vụ, Backend có thể bỏ qua bước đọc hoặc ghi database khi không cần thiết.

---

## 3. Quy ước tổ chức cấu trúc thư mục

### 3.1. Sử dụng cấu trúc có sẵn

Cấu trúc thư mục của dự án được thiết lập thống nhất từ đầu. Developer phải tuân theo cấu trúc hiện có khi bổ sung chức năng hoặc sửa đổi module.

* Không tự ý tạo thêm cấu trúc thư mục cấp cao hoặc thay đổi cách phân chia module khi chưa thống nhất với người phụ trách dự án.
* Đặt file đúng vị trí theo trách nhiệm của file và module.
* Ưu tiên mở rộng module hiện có nếu chức năng mới thuộc cùng phạm vi trách nhiệm.
* Không đặt logic nghiệp vụ vào những file không thuộc trách nhiệm của module chỉ vì thuận tiện khi triển khai.
* Nếu cần thay đổi cấu trúc chung, phải trao đổi và thống nhất trước khi thực hiện.

### 3.2. Phạm vi thay đổi file

Để hạn chế conflict khi nhiều developer cùng làm việc:

* Mỗi task cần xác định rõ module và phạm vi file dự kiến thay đổi.
* Tránh chỉnh sửa các file dùng chung nếu không thực sự cần thiết.
* Không tự ý format hoặc tái cấu trúc các file ngoài phạm vi task.
* Nếu nhiều task cần chỉnh sửa cùng một file hoặc module, cần trao đổi để thống nhất cách triển khai.
* Không đưa file tạm, file debug hoặc thay đổi ngoài phạm vi công việc vào MR.

### 3.3. Nguyên tắc mở rộng cấu trúc

Khi phát triển chức năng mới:

1. Xác định module chịu trách nhiệm chính.
2. Kiểm tra cấu trúc và cách triển khai hiện tại.
3. Bổ sung file vào đúng vị trí theo quy ước.
4. Chỉ tạo module hoặc thư mục mới khi có nhu cầu rõ ràng.
5. Nếu thay đổi ảnh hưởng đến cấu trúc chung, phải thống nhất trước với team.

Mục tiêu là duy trì cấu trúc nhất quán, dễ tìm kiếm, dễ review và hạn chế xung đột khi tích hợp code.

### 3.4. Cấu trúc thư mục dịch vụ Backend (`backend/`)

Dịch vụ Backend được xây dựng theo kiến trúc phân tầng (Clean Architecture / Layered Architecture) với FastAPI, SQLAlchemy Async và PostgreSQL.

```text
backend/
├── app/
│   ├── __init__.py
│   ├── main.py                    # Entrypoint FastAPI, đăng ký middleware, CORS, routers
│   ├── core/                      # Cấu hình dùng chung toàn hệ thống
│   │   ├── config.py              # Pydantic Settings đọc biến môi trường (.env)
│   │   ├── database.py            # Cấu hình SQLAlchemy Async Engine, sessionmaker, Base model
│   │   ├── security.py            # Xử lý JWT, hashing password (bcrypt/passlib)
│   │   └── logging.py             # Cấu hình logging tập trung
│   ├── api/                       # Tầng HTTP API / Delivery layer
│   │   ├── deps.py                # FastAPI dependencies (get_db, authentication, permissions)
│   │   └── v1/                    # API phiên bản v1
│   │       ├── router.py          # Gom các router endpoint của v1
│   │       └── endpoints/         # Router cụ thể theo resource/domain (auth.py, users.py,...)
│   ├── models/                    # Tầng ORM Models (SQLAlchemy Declarative Models)
│   ├── schemas/                   # Tầng Pydantic Schemas / DTOs (Request validate, Response serialize)
│   ├── repositories/              # Tầng Data Access / Repository (truy vấn DB độc lập với HTTP)
│   ├── services/                  # Tầng Business Logic (xử lý nghiệp vụ, điều phối, gọi Agent)
│   ├── tasks/                     # Tác vụ chạy nền (Background Tasks, Celery/Worker)
│   └── utils/                     # Các hàm tiện ích dùng chung (helper functions thuần túy)
├── tests/                         # Kiểm thử tự động
│   ├── conftest.py                # Pytest fixtures dùng chung
│   ├── unit/                      # Unit tests (test độc lập service, utils, schemas)
│   └── integration/               # Integration tests (test API endpoints và database)
├── alembic/                       # Quản lý migration cơ sở dữ liệu
│   ├── env.py
│   └── versions/                  # Các file migration version
├── scripts/                       # Script vận hành, bảo trì, seed data
├── .env.example                   # Mẫu cấu hình biến môi trường
├── alembic.ini                    # File cấu hình Alembic
├── Dockerfile                     # Dockerfile đóng gói service Backend
├── docker-compose.yml             # Cấu hình khởi chạy backend cùng database
└── requirements.txt               # Danh sách thư viện phụ thuộc
```

**Quy ước triển khai theo từng tầng của Backend:**

* **`app/api/`**: Chỉ tiếp nhận HTTP request, xác thực quyền thông qua `deps.py`, validate dữ liệu đầu vào qua schema, gọi hàm tương ứng trong `services/`, và trả HTTP response. Tuyệt đối không viết câu truy vấn cơ sở dữ liệu hoặc logic nghiệp vụ phức tạp trực tiếp trong router.
* **`app/services/`**: Nơi tập trung toàn bộ logic nghiệp vụ (business logic). Nhận dữ liệu đã qua validate, thực hiện tính toán, điều phối transaction, gọi các `repositories/` tương ứng, và gọi sang dịch vụ `agent/` khi cần xử lý AI.
* **`app/repositories/`**: Chịu trách nhiệm duy nhất là tương tác với cơ sở dữ liệu thông qua SQLAlchemy AsyncSession (`select`, `insert`, `update`, `delete`). Trả về ORM model hoặc tập bản ghi. Không phụ thuộc vào request/response của HTTP.
* **`app/models/`**: Khai báo các entity bảng cơ sở dữ liệu kế thừa từ `Base`. Không chứa logic nghiệp vụ hay hàm xử lý dữ liệu.
* **`app/schemas/`**: Khai báo các Pydantic model định nghĩa contract dữ liệu: phân tách rõ `Create`, `Update`, `Response` cho từng đối tượng (ví dụ: `UserCreate`, `UserUpdate`, `UserResponse`).
* **Luồng xử lý chuẩn:**
  $$\text{Request} \rightarrow \text{api/endpoints} \rightarrow \text{services} \rightarrow \text{repositories} \rightarrow \text{Database}$$

### 3.5. Cấu trúc thư mục dịch vụ AI Agent (`agent/`)

Dịch vụ AI Agent là microservice phi trạng thái (**Stateless Agent Service**), tiếp nhận prompt và ngữ cảnh từ Backend qua API REST, tương tác với LLM và trả kết quả.

```text
agent/
├── app/
│   ├── __init__.py
│   ├── main.py                    # Entrypoint FastAPI cho Agent Microservice
│   ├── core/                      # Cấu hình và tiện ích lõi
│   │   ├── config.py              # Quản lý cấu hình API keys (Gemini, OpenAI), app port
│   │   └── logging.py             # Cấu hình logger cho Agent
│   ├── api/                       # Tầng giao tiếp REST API
│   │   └── endpoints/             # Các endpoint tiếp nhận request từ Backend
│   │       └── agent.py           # Endpoint thực thi tác vụ (POST /api/v1/agent/run)
│   ├── agents/                    # Tầng thực thi logic AI Agent theo nghiệp vụ
│   │   └── content_agent.py       # Triển khai Agent xử lý (phân tích, sinh nội dung, đánh giá...)
│   ├── services/                  # Tầng Orchestrator / Điều phối Agent
│   │   └── agent_service.py       # Tiếp nhận request, phối hợp Agent, LLM client và Tools
│   ├── schemas/                   # Contract giao tiếp với Backend (Pydantic Models)
│   │   ├── request.py             # Schema input: AgentTaskRequest (prompt, context, parameters)
│   │   └── response.py            # Schema output: AgentTaskResponse (status, result, metadata, error)
│   ├── llm/                       # Tương tác với Large Language Models
│   │   ├── client.py              # Wrapper thống nhất cho các LLM providers (Gemini, OpenAI)
│   │   └── prompts.py             # Quản lý prompt templates và system instructions
│   ├── tools/                     # Tích hợp công cụ mở rộng bên ngoài (Search, Web Scraping, Parser...)
│   └── utils/                     # Hàm tiện ích nội bộ (chuẩn hóa text, đếm token)
├── tests/                         # Kiểm thử cho Agent
│   ├── conftest.py
│   ├── unit/                      # Test formatting prompt, parsing output, schema validation
│   └── integration/               # Test endpoint gọi luồng agent end-to-end
├── .env.example                   # Mẫu cấu hình môi trường
├── Dockerfile                     # Dockerfile đóng gói service Agent
└── requirements.txt               # Danh sách thư viện phụ thuộc
```

**Quy ước triển khai theo từng tầng của Agent:**

* **`app/api/endpoints/`**: Tiếp nhận request từ Backend qua các endpoint chuẩn hóa (ví dụ: `POST /api/v1/agent/run`). Không xử lý logic prompt tại đây mà đẩy xuống `services/`.
* **`app/services/`**: Đóng vai trò orchestrator. Điều phối quá trình thực thi: xác định Agent cần dùng, chuyển giao ngữ cảnh, bắt lỗi timeout/kết nối, và định dạng kết quả trả về `AgentTaskResponse`.
* **`app/agents/`**: Triển khai logic cụ thể của từng Agent (ví dụ: `ContentAgent`, `OpportunityScoringAgent`). Kết hợp prompt template và context để tạo prompt hoàn chỉnh, gọi qua `llm/client.py`.
* **`app/llm/`**: Lớp trừu tượng hóa giao tiếp với LLM. `client.py` bọc logic gọi API của model nhà cung cấp (Gemini, OpenAI); `prompts.py` tập trung quản lý toàn bộ system prompt và template, không hard-code prompt rải rác trong code logic.
* **`app/schemas/`**: Định nghĩa chặt chẽ contract giao tiếp giữa Backend và Agent:
  * `request.py` (`AgentTaskRequest`): Nhận đủ `prompt`, `context` (dữ liệu Backend đọc từ DB truyền sang) và `parameters`.
  * `response.py` (`AgentTaskResponse`): Trả kết quả chuẩn gồm `status`, `result`, `metadata`, `error`.
* **`app/tools/`**: Chứa các function/tool bổ trợ (nếu có) hỗ trợ Agent thực hiện tác vụ (như search, crawl dữ liệu bên ngoài). Các tool phải tuân thủ nguyên tắc stateless, không ghi đè dữ liệu nghiệp vụ của hệ thống.
* **Tuyệt đối không:** Không tạo thư mục `models/` kết nối ORM hoặc `repositories/` truy vấn database trong service `agent/`. Mọi tương tác database đều thuộc trách nhiệm của `backend/`.

---

## 4. Nguyên tắc áp dụng

* Mọi developer phải tuân thủ các quy ước trong tài liệu này khi phát triển và tích hợp code.
* Các thay đổi về Git workflow, kiến trúc Backend–Agent hoặc cấu trúc thư mục cần được thống nhất trước khi áp dụng.
* Khi có ngoại lệ, cần được người phụ trách dự án chấp thuận.
* Tài liệu được cập nhật thông qua MR để bảo đảm các quy định luôn đồng bộ với cách tổ chức thực tế của dự án.

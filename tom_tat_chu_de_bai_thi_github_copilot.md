# Tóm tắt chủ đề bài thi GitHub Copilot và tip làm bài tốt

Dựa trên 54 câu hỏi đã upload, bài thi xoay quanh **GitHub Copilot trong môi trường doanh nghiệp**, không chỉ hỏi cách dùng Copilot để code. Trọng tâm là **Copilot Business/Enterprise, quản trị, bảo mật, prompt, context và Responsible AI**.

---

## 1. Chủ đề chính của bài thi

### 1.1. GitHub Copilot Chat / IDE / CLI

Bài hỏi khá nhiều về cách dùng Copilot trong IDE và CLI.

Copilot Chat có thể hỗ trợ:

```txt
- Generate unit tests
- Explain code
- Suggest improvements
- Review pull request changes
- Answer questions about changeset
- Reduce context switching by keeping developer inside IDE
```

Một số slash command cần nhớ:

```txt
/fix: đề xuất sửa lỗi cú pháp hoặc lỗi lập trình
/generate-tests: tạo unit tests
/help hoặc /login trong Copilot CLI
```

Có cả câu về **GitHub Copilot CLI interactive session**, ví dụ:

```txt
- Run copilot
- Confirm folder trust
- Run /login
- Open a browser-based GitHub sign-in flow
```

---

### 1.2. Prompt engineering

Đây là nhóm quan trọng nhất nếu muốn làm tốt bài.

Các kỹ thuật xuất hiện:

```txt
Zero-shot prompting:
Chỉ đưa câu hỏi/prompt, không đưa ví dụ.

Few-shot prompting:
Đưa ví dụ hoặc cơ chế mong muốn để AI hiểu cách trả lời.

Role prompting:
Mô tả vai trò của bạn trong prompt để nhận gợi ý tốt hơn.

Prompt có input/output example:
Giúp Copilot tạo code đúng format và sát nhu cầu hơn.
```

Các tip được hỏi nhiều:

```txt
- Càng cụ thể càng tốt.
- Đưa expected input/output.
- Đưa context bằng #file, #editor, @workspace.
- Không nên prompt quá ngắn hoặc quá chung chung.
- Không nên phụ thuộc hoàn toàn vào Copilot, phải review/refactor lại.
```

---

### 1.3. Context trong GitHub Copilot

Bài hỏi nhiều về việc **Copilot lấy context từ đâu**.

Các nguồn context thường đúng:

```txt
- File đang mở
- File liên quan trong project
- Neighboring/related files
- Chat history
- #file, #editor
- @workspace
```

Điểm cần nhớ:

```txt
Copilot không tự đọc mọi thứ vô hạn.
Muốn câu trả lời chính xác thì phải anchor context rõ ràng.
```

Ví dụ:

```txt
Dùng #file để chỉ rõ file cần phân tích.
Dùng @workspace khi muốn Copilot hiểu context toàn workspace.
```

---

### 1.4. Content exclusions

Đây là nhóm xuất hiện rất nhiều.

Nội dung cần nhớ:

```txt
Content exclusions dùng để loại trừ file/thư mục khỏi việc Copilot dùng làm context hoặc gợi ý.
```

Một số ý chính:

```txt
- Có thể cấu hình ở Organization settings hoặc Enterprise settings.
- Không phải cấu hình bằng .gitignore.
- Không phải bằng copilot.ignore.
- Không phải user individual tự config tùy ý trong repo cá nhân.
- Content exclusion có thể mất tối đa khoảng 30 phút để áp dụng/update.
- Khi không hoạt động, cần kiểm tra organization có cấu hình exclusion chưa và setting có vừa thay đổi trong 30 phút gần đây không.
```

Effects của content exclusion:

```txt
- Copilot không dùng nội dung bị exclude làm context trực tiếp.
- Copilot suggestions không còn available trong excluded files.
```

---

### 1.5. Duplication detection filter

Bài cũng hỏi khá nhiều về tính năng này.

Cần nhớ:

```txt
Duplication detection filter dùng để phát hiện/chặn suggestion trùng hoặc gần giống public code snippets.
```

Ý chính:

```txt
- Có thể cấu hình ở organization level.
- Mục tiêu là tránh Copilot suggest publicly available code snippets.
- Có thể detect/block suggestion match public code trên GitHub, thường liên quan đoạn code khoảng 150 ký tự trở lên.
```

Không nên nhầm với:

```txt
- Chat in GitHub Mobile
- Access to Bing
- Chat in IDE
- Private repository matching
```

---

### 1.6. Audit logs và Metrics API

Phần quản trị doanh nghiệp cũng khá nặng.

Audit logs dùng để:

```txt
- Theo dõi hoạt động quản trị trong organization.
- Theo dõi thay đổi liên quan Copilot settings.
- Theo dõi changes to content exclusion settings.
```

Không dùng để tracking:

```txt
- Toàn bộ code suggestions
- Accepted chat suggestions
- Số dòng code Copilot suggest
```

Metrics API dùng để xem:

```txt
- Số lượng code suggestions được accepted/used.
- Copilot Chat specific suggestion acceptance metrics.
- Insight về ngôn ngữ/lĩnh vực Copilot hữu ích nhất.
```

Không dùng để:

```txt
- Tự refactor code
- Tự generate complete documentation
- Debug real-time
```

---

### 1.7. Subscription, Business/Enterprise, retention

Bài có hỏi về Copilot Business/Enterprise:

```txt
- Prompts and suggestions: not retained
- User engagement data: kept for two years
```

Ngoài ra có câu về REST API endpoints liên quan subscription:

```txt
- Add teams to Copilot subscription for an organization
- Remove teams from Copilot subscription for an organization
```

---

### 1.8. Responsible AI / Microsoft AI principles

Nhóm này hỏi về nguyên tắc AI có trách nhiệm.

Các keyword cần nhớ:

```txt
Fairness:
Đảm bảo AI đối xử công bằng với mọi người.

Transparency:
Giải thích rõ AI làm gì, filter loại content nào, hoạt động ra sao.

Bias mitigation:
Dùng dữ liệu đa dạng, fairness metrics và human oversight.

Reliability/Safety:
AI cần được kiểm tra, giám sát, tránh output sai hoặc nguy hiểm.

Privacy/Security:
Bảo vệ dữ liệu và quyền riêng tư.
```

Câu hỏi thường đi theo dạng tình huống:

```txt
- AI filter content thì làm sao minh bạch?
=> Cung cấp giải thích rõ loại content AI được thiết kế để filter.

- Làm sao giảm bias?
=> Dữ liệu đa dạng, fairness metrics, human oversight.

- Vì sao GenAI có output sai?
=> Training data có bias hoặc inconsistency.
```

---

## 2. Tip thi tốt bài này

### Tip 1: Nhớ theo cụm keyword

Khi gặp câu hỏi về **Content exclusions**, hãy nghĩ ngay:

```txt
Organization/Enterprise settings
Không dùng excluded content làm context
Có thể mất up to 30 minutes
Không phải .gitignore
Không phải copilot.ignore
```

Khi gặp câu hỏi về **Duplication detection**, hãy nghĩ:

```txt
Public code snippets
Detect/block matching public code
Organization-level setting
~150 characters
```

Khi gặp câu hỏi về **Audit logs**, hãy nghĩ:

```txt
Admin activities
Settings changes
Content exclusion changes
```

Khi gặp câu hỏi về **Metrics API**, hãy nghĩ:

```txt
Usage metrics
Accepted suggestions
Chat acceptance metrics
Language/usefulness insights
```

---

### Tip 2: Câu nào có “automatically” thì phải cảnh giác

Nhiều đáp án sai dùng từ rất mạnh như:

```txt
Automatically generates complete requirements documents
Automatically fixes all tests
Automatically rewrites the codebase
Automatically merges pull requests
Always filters deprecated code
Completely replaces human collaboration
```

Trong bài này, các đáp án kiểu đó thường sai.

Copilot là công cụ hỗ trợ, không phải công cụ tự động thay thế toàn bộ quy trình.

---

### Tip 3: Câu hỏi về prompt thì ưu tiên “cụ thể + ví dụ + context”

Nếu câu hỏi hỏi cách làm Copilot trả lời tốt hơn, thường chọn đáp án kiểu:

```txt
- Provide examples
- Provide expected input/output
- Use #file, #editor, @workspace
- Describe your role
- Apply prompt engineering techniques
```

Tránh chọn kiểu:

```txt
- Prompt càng ngắn càng tốt
- Không cần context
- Không nhắc ngôn ngữ lập trình
- Để Copilot tự đoán
```

---

### Tip 4: Câu hỏi nhiều đáp án thì đọc kỹ “Each correct answer presents part of the solution”

Nếu thấy dòng này:

```txt
Each correct answer presents part of the solution
```

thì thường phải chọn **2 đáp án**.

Ví dụ các dạng thường có 2 đáp án:

```txt
- Hai cách đưa context cho Copilot
- Hai use case Copilot Chat hiệu quả
- Hai insight Metrics API cung cấp
- Hai bước trong lifecycle suggestion
- Hai cách tạo sample data
- Hai endpoint sửa subscription
```

---

### Tip 5: Với câu Responsible AI, chọn đáp án có “giám sát, minh bạch, công bằng”

Các đáp án tốt thường có từ khóa:

```txt
monitoring
clear explanations
diverse data
fairness metrics
human oversight
biases
transparency
```

Các đáp án sai thường kiểu:

```txt
- Chỉ cần dataset lớn là công bằng
- Chỉ cần dùng model của công ty nổi tiếng
- Chỉ tập trung vào user satisfaction
- Chỉ tập trung vào accessibility là đủ
```

---

### Tip 6: Với câu Copilot làm toán, luôn nhớ phải verify

Copilot không phải máy tính chính xác tuyệt đối. Câu đúng thường là:

```txt
Copilot dựa trên pattern-based responses và không tự verify computational accuracy.
```

Nên khi hỏi toán, logic phức tạp, thuật toán, performance, vẫn phải tự kiểm tra/test.

---

## 3. Checklist ôn nhanh trước khi thi

| Chủ đề | Cần nhớ |
|---|---|
| Prompt engineering | Cụ thể, có ví dụ, có input/output, có role |
| Context | `#file`, `#editor`, `@workspace`, related files, chat history |
| Content exclusions | Org/Enterprise settings, exclude khỏi context, up to 30 min |
| Duplication detection | Chặn public code snippets, org-level, khoảng 150 chars |
| Audit logs | Theo dõi admin/settings/content exclusion changes |
| Metrics API | Accepted suggestions, usage, chat metrics, language insights |
| CLI | `copilot`, trust folder, `/login`, browser sign-in |
| Unit test | `/generate-tests` |
| Fix code | `/fix` |
| Responsible AI | Fairness, transparency, privacy/security, human oversight |
| Retention | Prompts/suggestions not retained; engagement data kept two years |
| PR review | Summary + key changes, answer questions about changeset |

---

## 4. Chiến thuật làm bài

Khi vào thi, bạn đọc câu hỏi và phân loại nhanh:

```txt
Nếu hỏi cấu hình/quản trị → nghĩ Organization/Enterprise settings.
Nếu hỏi bảo mật/code công khai → nghĩ duplication detection hoặc content exclusions.
Nếu hỏi tracking/log → nghĩ audit logs.
Nếu hỏi số liệu sử dụng → nghĩ metrics API.
Nếu hỏi trả lời tốt hơn → nghĩ prompt engineering + context.
Nếu hỏi AI ethics → nghĩ fairness/transparency/human oversight.
Nếu đáp án có “automatically/always/completely” → khả năng cao là sai.
```

Tóm lại, bài này không khó nếu bạn nhớ rằng GitHub Copilot trong doanh nghiệp có 4 trụ cột chính:

```txt
1. Sử dụng Copilot hiệu quả bằng prompt + context
2. Quản trị Copilot bằng policy, content exclusion, audit log
3. Đo lường hiệu quả bằng metrics API
4. Dùng AI có trách nhiệm: fairness, transparency, privacy, human oversight
```

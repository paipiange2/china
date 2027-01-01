<a name="top"></a>![Đóng góp cho AI Skill Tree](assets/contributing-2.png)

[Trang chủ](README.vi.md) · [Tất cả chủ đề](README.vi.md#duyệt-chủ-đề) · [Danh sách kiểm tra chất lượng](#chúng-tôi-xem-trọng-điều-gì) · [Quy trình duyệt](#duyệt-và-hợp-nhất) · [中文版](CONTRIBUTING.md) · [English](CONTRIBUTING.en.md) · [日本語](CONTRIBUTING.ja.md) · [한국어](CONTRIBUTING.ko.md)

> Đây là bản tiếng Việt của hướng dẫn đóng góp. Hướng dẫn mặc định của kho này là bản tiếng Trung [CONTRIBUTING.md](CONTRIBUTING.md); bản này dựa trên hướng dẫn của kho gốc AI Skill Tree (<https://github.com/unicodef1wn/aiskilltree>).

**Lần đầu dùng GitHub?** Hãy đăng nhập và dùng thẻ **Issues** ở đầu kho. Issue là tin nhắn công khai gửi tới người duy trì; bạn có thể đề xuất tài nguyên mà không cần sửa tệp nào.

Cách giúp đỡ đơn giản nhất là chia sẻ một tài nguyên bạn đã dùng. Hãy cho biết bạn đã làm được gì hoặc học được gì từ nó.

| Bạn đang có | Bắt đầu tại |
| --- | --- |
| Một liên kết hữu ích và hai phút rảnh | [Đề xuất một liên kết](#đề-xuất-một-liên-kết) |
| Liên kết hỏng, mục trùng hoặc độ khó sai | [Sửa một mục](#sửa-một-mục) |
| Liên kết đã sẵn sàng để tự thêm | [Chỉnh sửa danh mục](#chỉnh-sửa-danh-mục) |
| Một hướng dẫn thực hành bạn tự viết | [Viết hướng dẫn](#viết-hướng-dẫn) |

## Đề xuất một liên kết

1. Mở [chủ đề](README.vi.md#duyệt-chủ-đề) liên quan và chọn kỹ năng gần nhất. Trước hết hãy tìm tiêu đề hoặc URL trong trang để tránh trùng lặp.
2. Chọn **Issues → New issue → Suggest a resource**. Dán URL gốc và trang kỹ năng. Nếu chưa chắc nên đặt ở đâu, hãy cho biết người đọc sẽ học được gì.
3. Đặt tiêu đề như "Thêm hướng dẫn nhập môn để chạy Ollama". Mô tả những gì bạn đã thử, chi phí và yêu cầu đăng nhập. Nếu bạn không liên quan tới nhà xuất bản, ghi "None". Bấm **Create** để gửi.

Ví dụ: "Tôi dùng hướng dẫn này để nối mô hình cục bộ với script Python. Ví dụ đầu tiên in phản hồi mà không cần API key đám mây, nhưng phải chạy Ollama trước."

Nếu đã mở issue, bạn không cần gửi thêm pull request.

## Sửa một mục

Dùng **Issues → New issue → Report a catalog problem**. Ghi rõ trang kỹ năng, tiêu đề hiện tại và điều đã xảy ra. Nếu trang đã chuyển, hãy kèm URL mới nếu tìm thấy. Nếu trùng lặp, hãy dẫn cả hai mục. Chỉ có yêu cầu đăng nhập hoặc chặn theo khu vực thì chưa đủ chứng minh trang đã mất.

Thích gửi pull request hơn? Hãy sửa trực tiếp bản ghi hiện có; nếu chuyển sang kỹ năng khác, xóa mục cũ trong cùng một thay đổi.

## Chúng tôi xem trọng điều gì

- Liên kết trực tiếp tới tài liệu, bài báo, kho mã, video hoặc hướng dẫn gốc. Giữ các định danh cần thiết như ID video YouTube, bỏ mã giới thiệu và tham số theo dõi.
- Kiểm tra liên kết trong trình duyệt chưa đăng nhập và nêu giới hạn truy cập trong issue hoặc pull request. Không bao giờ chia sẻ liên kết tải tạm thời, thông tin đăng nhập hay tệp riêng tư.
- Chọn một kỹ năng theo kết quả học tập chính. Ví dụ, hướng dẫn dựng MCP server thuộc AG-201 dù có dùng trợ lý lập trình.
- Dùng tiêu đề của nhà xuất bản và tên tác giả công khai. Tránh quảng cáo phóng đại, sao chép nội dung trả phí hoặc dán hàng loạt liên kết. Hoan nghênh chia sẻ tác phẩm của chính bạn nhưng hãy nêu rõ mối liên hệ.
- Với chủ đề mới hoặc nhập dữ liệu lượng lớn, hãy mở thảo luận trong issue trước, kèm vài ví dụ và khoảng trống mà chúng lấp đầy.

## Chỉnh sửa danh mục

Cách này là tùy chọn. **Fork** là bản sao kho, **branch** gom các sửa đổi của bạn, còn **pull request** đề nghị người duy trì duyệt và gộp. Nếu không muốn đi qua các bước này, chỉ cần [đề xuất một liên kết](#đề-xuất-một-liên-kết).

Fork kho và tạo một nhánh. Tìm kỹ năng trong [browse](browse/) và tệp JSON cùng đường dẫn trong [resources](resources/). Ví dụ [AG-101](browse/agents/ag-101.md) được tạo từ [ag-101.json](resources/agents/ag-101.json).

Thêm một đối tượng vào cuối mảng `resources` và đặt dấu phẩy sau đối tượng trước. Ví dụ dưới đây đã có trong AG-101, hãy thay bằng URL của bạn.

```json
{
  "title": "Welcome to the Training Agents course · Hugging Face",
  "type": "Course",
  "url": "https://huggingface.co/learn/training-agents-course",
  "level": 1
}
```

| Trường | Quy tắc |
| --- | --- |
| `title` | Bắt buộc. Dùng tiêu đề gốc. |
| `url` | Bắt buộc. Địa chỉ HTTPS công khai và duy nhất. |
| `type` | Bắt buộc. Một trong `Article`, `Course`, `Docs`, `Paper`, `Repo`, `Tool`, `Video`, `X`. |
| `level` | Số nguyên từ 1 đến 4. Có thể bỏ qua nếu chưa chắc; mục sẽ hiện ở 「Chưa phân loại」. |
| `author` | Tùy chọn. Tên công khai của tác giả hoặc tổ chức. |

Chọn độ khó theo những gì người đọc cần có **trước khi** bắt đầu.

| Mức | Điều kiện tiên quyết |
| --- | --- |
| 1 · Nhập môn | Người mới hoàn toàn có thể làm theo từ đầu. |
| 2 · Trung cấp | Biết quy trình cơ bản và có thể sửa ví dụ. |
| 3 · Nâng cao | Tự gỡ lỗi hệ thống hoặc đánh giá đánh đổi. |
| 4 · Chuyên gia | Cần kiến thức chuyên sâu để tái tạo nghiên cứu hoặc cài đặt phương pháp phức tạp. |

Tại thư mục gốc của kho, chạy các lệnh sau với Python 3.10 trở lên. Không cần cài thêm gói nào.

```sh
python3 scripts/catalog.py
python3 scripts/catalog.py --check
git diff --stat
```

Commit tệp JSON, các trang `browse/` được tạo lại và số liệu README đã cập nhật. Script tạo trang sẽ ghi đè các chỉnh sửa tay trên trang kỹ năng. Bước kiểm tra bắt lỗi sai định dạng, URL trùng và trang cũ, nhưng không truy cập trang ngoài cũng không phát hiện mọi URL tương đương.

## Viết hướng dẫn

1. Sao chép [mẫu bài viết](articles/TEMPLATE.md) vào `articles/<chủ-đề>/<tiêu-đề-ngắn>.md`, ví dụ `articles/agents/test-a-tool-call.md`. Tên tệp dùng chữ thường nối bằng dấu gạch ngang.
2. Viết bằng tiếng Trung (bài viết bằng tiếng Anh cũng được hoan nghênh). Nêu rõ kỹ năng, người đọc mục tiêu và kết quả, gồm chuẩn bị môi trường, chi phí, phiên bản đã thử, ví dụ tái lập được và cách kiểm tra thành công.
3. Ghi nguồn và chỉ dùng tài liệu bạn được phép chia sẻ. Xóa dữ liệu cá nhân và khóa khỏi ví dụ, ảnh chụp; nếu muốn được ghi công hãy để tên công khai.
4. Thêm liên kết tương đối vào [mục lục bài viết](articles/README.md), xem trước Markdown trên GitHub rồi chạy lại các bước trong môi trường sạch.

Nếu bài viết được đăng ở nơi khác, hãy đề xuất URL của nó dưới dạng `Article`.

## Duyệt và hợp nhất

Mở pull request vào `main` với tiêu đề tập trung, ví dụ `Thêm hướng dẫn gỡ lỗi MCP vào AG-201`. Giải thích những gì bạn đã kiểm thử, liên kết issue liên quan và nêu rõ xung đột lợi ích.

Người duy trì kiểm tra tính liên quan, tính nguyên bản, điều kiện truy cập và vị trí đặt. Họ có thể yêu cầu thu hẹp thay đổi, gợi ý kỹ năng đã có hoặc từ chối mục trùng. Hãy cập nhật cùng nhánh để phản hồi. Sau khi hợp nhất, đóng góp vào kho này; xuất bản lên website là bước riêng.

## Điều khoản đóng góp

Khi gửi tác phẩm nguyên bản để đưa vào kho, bạn đồng ý chia sẻ nó theo [MIT + NO CLAUDE (MITNC-1.0)](LICENSE). Chỉ gửi tác phẩm bạn có quyền cấp phép. Với bài viết hoặc video của người khác, hãy chia sẻ liên kết gốc và ghi công tác giả.

[Lên đầu trang](#top) · [Quay lại AI Skill Tree](README.vi.md)

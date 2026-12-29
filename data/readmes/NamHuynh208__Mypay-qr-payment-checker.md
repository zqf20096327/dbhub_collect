<div align="center">

**Tiếng Việt** | [English](README.en.md)

<img src="public/logo.svg" width="88" height="88" alt="">

# Mypay

**Nhận chuyển khoản ngân hàng trên web của bạn, không qua trung gian thanh toán.**

[![CI](https://github.com/NamHuynh208/Mypay-qr-payment-checker/actions/workflows/ci.yml/badge.svg)](https://github.com/NamHuynh208/Mypay-qr-payment-checker/actions/workflows/ci.yml)
[![Giấy phép: Apache 2.0](https://img.shields.io/badge/license-Apache_2.0-2563c4)](LICENSE)
[![Viết bằng Rust](https://img.shields.io/badge/built_with-Rust-2563c4?logo=rust)](https://www.rust-lang.org)
[![Docker: amd64 và arm64](https://img.shields.io/badge/docker-amd64_%7C_arm64-2563c4?logo=docker&logoColor=white)](docs/vi/installation.md)

[Cài đặt](#cài-đặt) · [Kết nối web của bạn](#kết-nối-web-của-bạn) · [Ngân hàng](#ngân-hàng-hỗ-trợ) · [Tài liệu](#tài-liệu) · [Đóng góp](CONTRIBUTING.md)

</div>

Mypay là công cụ bạn tự chạy trên máy của mình để xác nhận các khoản chuyển [VietQR](https://vietqr.net) vào tài khoản ngân hàng của chính bạn. Mypay hiện mã QR cho khách, đọc lịch sử giao dịch của bạn để tìm khoản chuyển đó, rồi báo cho web qua webhook. Tiền vào thẳng tài khoản của bạn, Mypay không giữ và không chuyển tiền.

![Dashboard Mypay bằng tiếng Việt, dùng dữ liệu mẫu](docs/images/overview.vi.png)

> [!WARNING]
> **Đọc phần này trước khi dùng**
>
> - Mypay không dùng API chính thức của ngân hàng. Ngân hàng có thể đổi trang web làm Mypay ngừng chạy, hoặc khóa đăng nhập của bạn.
> - Dùng Mypay có thể trái điều khoản của ngân hàng. Ví dụ, Vietcombank không cho khách hàng nhập thông tin đăng nhập vào ứng dụng không chính thức. Hãy đọc điều khoản của ngân hàng trước.
> - Chỉ dùng với tài khoản của chính bạn. Đừng dùng Mypay để làm dịch vụ cho người khác, việc đó có thể cần giấy phép thanh toán. Xem [Miễn trừ trách nhiệm](#miễn-trừ-trách-nhiệm).
> - Mật khẩu ngân hàng được lưu trên máy bạn, [đã mã hóa](docs/vi/installation.md#mật-khẩu-được-mã-hóa) trong `config/config.yml`. Cách này bảo vệ khi lộ một bản sao của file, không bảo vệ được khi máy đã bị người khác chiếm quyền: Mypay phải đọc được mật khẩu thì họ cũng đọc được.
> - Nên dùng một tài khoản phụ, để ít tiền và chỉ để nhận thanh toán.

## Tính năng

- **Mười ngân hàng Việt Nam**, mỗi ngân hàng có [tình trạng kiểm thử](#ngân-hàng-hỗ-trợ) riêng.
- **Một chương trình nhỏ gọn.** Viết bằng Rust, có sẵn cơ sở dữ liệu SQLite. Không cần Redis, hàng đợi hay dịch vụ nào khác.
- **Webhook tự gửi lại.** Mỗi lần gửi đều được lưu, thử lại trong khoảng một ngày nếu lỗi, và gửi lại được từ dashboard.
- **Dashboard** quản lý ngân hàng, giao dịch và webhook, mặc định bảo vệ bằng mật khẩu tự tạo khi cài (Cloudflare Access là tùy chọn). Mặc định là tiếng Việt, có tiếng Anh và chế độ tối trong **Cài đặt**.
- **Giả lập** với một ngân hàng giả, để bạn làm và thử mọi thứ trước khi kết nối ngân hàng thật.
- **Thông báo qua Telegram, Discord và email** khi có tiền về hoặc ngân hàng gặp lỗi, kèm báo cáo hằng ngày, cài ngay trên dashboard.
- **MCP server**, để Claude và các công cụ AI khác đọc giao dịch và tạo yêu cầu thanh toán.
- **Nhúng được** vào ứng dụng Node.js mà không cần chạy server riêng.

## Hình ảnh

Ảnh chụp dashboard với dữ liệu mẫu. Bấm vào ảnh để xem lớn. Muốn bấm thử ngay mà chưa cần cài, mở [trang dùng thử](https://namhuynh208.github.io/Mypay-qr-payment-checker/demo/).

<table>
  <tr>
    <td width="50%" valign="top">
      <a href="docs/images/banks.vi.png"><img src="docs/images/banks.vi.png" alt="Ngân hàng"></a>
      <p><b>Ngân hàng</b><br>Bật, tắt, sửa và xem trạng thái từng tài khoản nhận tiền.</p>
    </td>
    <td width="50%" valign="top">
      <a href="docs/images/transactions.vi.png"><img src="docs/images/transactions.vi.png" alt="Giao dịch"></a>
      <p><b>Giao dịch</b><br>Tìm và lọc theo ngân hàng, khoảng thời gian, kèm tổng tiền.</p>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="docs/images/webhooks.vi.png"><img src="docs/images/webhooks.vi.png" alt="Webhook &amp; API"></a>
      <p><b>Webhook &amp; API</b><br>Thêm webhook, gửi thử, có sẵn lệnh gọi API.</p>
    </td>
    <td width="50%" valign="top">
      <a href="docs/images/notifications.vi.png"><img src="docs/images/notifications.vi.png" alt="Thông báo"></a>
      <p><b>Thông báo</b><br>Telegram, Discord và email, kèm báo cáo hằng ngày.</p>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="docs/images/settings.vi.png"><img src="docs/images/settings.vi.png" alt="Cài đặt"></a>
      <p><b>Cài đặt</b><br>Ngôn ngữ, sáng/tối và tần suất quét ngân hàng.</p>
    </td>
    <td width="50%" valign="top">
      <a href="docs/images/mcp.vi.png"><img src="docs/images/mcp.vi.png" alt="MCP"></a>
      <p><b>MCP</b><br>Cho Claude và công cụ AI khác đọc giao dịch, tạo mã QR.</p>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="docs/images/dark.vi.png"><img src="docs/images/dark.vi.png" alt="Chế độ tối"></a>
      <p><b>Chế độ tối</b><br>Chọn trong Cài đặt hoặc theo máy.</p>
    </td>
    <td width="50%" valign="top">
      <a href="docs/images/login.vi.png"><img src="docs/images/login.vi.png" alt="Đăng nhập"></a>
      <p><b>Đăng nhập</b><br>Bằng mật khẩu tự tạo khi cài. Cloudflare Access là tùy chọn.</p>
    </td>
  </tr>
</table>

## Cách hoạt động

```mermaid
sequenceDiagram
    participant C as Khách hàng
    participant W as Web của bạn
    participant M as Mypay
    participant B as Ngân hàng của bạn
    C->>W: Đặt hàng
    W->>M: Tạo yêu cầu thanh toán
    M-->>W: Mã QR và nội dung chuyển khoản
    W-->>C: Hiện mã QR
    C->>B: Chuyển khoản
    loop Khi đơn chưa được trả
        M->>B: Đọc lịch sử giao dịch
    end
    M->>W: Webhook kèm khoản chuyển khớp
    W-->>C: Đơn đã thanh toán
```

## Cài đặt

Chạy một lệnh. Lệnh sẽ hỏi bạn muốn dùng bản ứng dụng (nhẹ, không cần cài gì thêm) hay [Docker](https://www.docker.com/products/docker-desktop/). Cả hai đều tự chạy khi mở máy và luôn bật.

Windows (PowerShell):

```powershell
irm https://github.com/NamHuynh208/Mypay-qr-payment-checker/releases/latest/download/install.ps1 | iex
```

Hoặc tải [Mypay-Setup.cmd](https://github.com/NamHuynh208/Mypay-qr-payment-checker/releases/latest/download/Mypay-Setup.cmd) rồi bấm đúp.

macOS, Linux:

```bash
curl -fsSL https://github.com/NamHuynh208/Mypay-qr-payment-checker/releases/latest/download/install.sh | sh
```

Sau đó cửa sổ lệnh hiện địa chỉ và mật khẩu dashboard. Bấm biểu tượng **Mypay** vừa được tạo, hoặc mở địa chỉ đó (thường là <http://localhost:3001>), đăng nhập rồi làm theo khung **Bắt đầu**. Dữ liệu nằm trong thư mục `mypay` ở thư mục cá nhân của bạn. Muốn cập nhật thì chạy lại đúng lệnh đó.

![Hộp thoại Thêm ngân hàng](docs/images/add-bank.vi.png)

Bạn cũng có thể [tự build từ mã nguồn](docs/vi/installation.md#cài-từ-mã-nguồn).

**Chưa muốn kết nối ngân hàng?** Mở <http://localhost:3001/demo> để xem thử với dữ liệu mẫu, hoặc [bật giả lập](docs/vi/installation.md#thử-trước-khi-kết-nối-ngân-hàng) để thử toàn bộ quy trình bằng khoản chuyển giả.

## Kết nối web của bạn

Tạo yêu cầu thanh toán từ backend, rồi hiện `qrUrl` và `description` nhận được cho khách:

```bash
curl -X POST http://localhost:3001/api/payment-requests \
  -H "Authorization: Bearer $GATEWAY_API_TOKEN" \
  -H 'Content-Type: application/json' \
  -d '{"amount":50000,"gatewayName":"test_bank"}'
```

Khi tiền về, Mypay gọi webhook của bạn.

| Bạn là                      | Bắt đầu từ                                                                                                                    |
| --------------------------- | ----------------------------------------------------------------------------------------------------------------------------- |
| Người làm web bằng AI       | [Câu lệnh soạn sẵn cho Claude, Cursor và công cụ khác](docs/vi/ai-integration.md)                                                |
| Lập trình viên              | [API và webhook](docs/vi/api.md), shop mẫu cho [Express](examples/express), [Next.js](examples/nextjs), [PHP](examples/php)      |
| Người không muốn chạy server | [Nhúng vào ứng dụng Node.js](docs/vi/embedding-nodejs.md)                                                                        |

## Ngân hàng hỗ trợ

Vietcombank và Techcombank đã được thử trọn vẹn: khoản chuyển thật tới webhook sau vài giây. Các ngân hàng khác mới chạy với dữ liệu mẫu. Dùng ngân hàng nào, bạn cũng hãy tự chuyển cho mình một khoản nhỏ trước khi bán hàng.

| Ngân hàng             | Đã thử tới đâu                               | Cần có                                                |
| --------------------- | -------------------------------------------- | ----------------------------------------------------- |
| Vietcombank           | Khoản chuyển thật đã tới webhook             | Device ID, dashboard lấy giúp được                    |
| TPBank                | Chỉ với dữ liệu mẫu                          | Device ID, dashboard lấy giúp được                    |
| ACB                   | Chỉ với dữ liệu mẫu                          | Bạn tự nhập captcha, hoặc dịch vụ giải captcha của bạn |
| MB Bank               | Chỉ với dữ liệu mẫu                          | Bạn tự nhập captcha, hoặc dịch vụ giải captcha của bạn |
| Techcombank           | Khoản chuyển thật đã tới webhook             | Duyệt trong ứng dụng, lặp lại sau mỗi 30 phút         |
| VPBank                | Chỉ với dữ liệu mẫu                          | Mã chia sẻ biến động số dư, không cần mật khẩu        |
| VietinBank, BIDV, OCB | Chỉ với dữ liệu mẫu                          | Bấm **Kết nối** rồi nhập captcha hoặc OTP             |
| Timo                  | Chỉ với dữ liệu mẫu                          | OTP lần đầu; chặn IP của một số server nước ngoài     |

Ngân hàng nào chạy được hoặc bị lỗi, bạn hãy gửi [báo cáo ngân hàng](https://github.com/NamHuynh208/Mypay-qr-payment-checker/issues/new?template=bank_report.yml) để bảng này luôn đúng. Chi tiết từng ngân hàng ở [Ngân hàng](docs/vi/banks.md).

## Tài liệu

Đọc trên [trang tài liệu](https://namhuynh208.github.io/Mypay-qr-payment-checker/vi/), hoặc mở thẳng từng hướng dẫn:

| Hướng dẫn                                             | Nội dung                                               |
| ----------------------------------------------------- | ------------------------------------------------------ |
| [Cài đặt](docs/vi/installation.md)                       | Cài, build từ mã nguồn, các lệnh thường dùng           |
| [Nâng cấp](docs/vi/upgrading.md)                         | Lên phiên bản mới, gồm cả từ 0.1 lên 0.2               |
| [Cấu hình](docs/vi/configuration.md)                     | Biến môi trường                                        |
| [Ngân hàng](docs/vi/banks.md)                            | Cài đặt từng ngân hàng và proxy                        |
| [API và webhook](docs/vi/api.md)                         | Yêu cầu thanh toán, webhook, nút "Đã thanh toán"       |
| [Dashboard và MCP](docs/vi/dashboard.md)                 | Đăng nhập, Cloudflare Access, giả lập, hàng đợi gửi    |
| [Thông báo](docs/vi/bots.md)                             | Telegram, Discord, Gmail hoặc máy chủ mail riêng       |
| [Nhúng vào Node.js](docs/vi/embedding-nodejs.md)         | `createMypay()`                                        |
| [Tích hợp bằng AI](docs/vi/ai-integration.md)            | Câu lệnh cho các công cụ lập trình AI                  |
| [Xử lý sự cố](docs/vi/troubleshooting.md)                | Các lỗi thường gặp                                     |

## Lịch sử dự án

| Ngày       | Cột mốc                                                                                                                        |
| ---------- | ------------------------------------------------------------------------------------------------------------------------------ |
| 12/12/2026 | Dự án, khi đó viết bằng NestJS, lấy tên Mypay và bắt đầu chạy trên server của tác giả, đăng nhập vào một tài khoản Vietcombank thật. |
| 24/12/2026 | Thêm VPBank, VietinBank, BIDV, OCB và Timo, mới thử với dữ liệu mẫu, cùng trang xem thử.                                         |
| 25/12/2026 | Viết lại bằng Rust. Server của tác giả chuyển sang bản Rust và đọc đúng lịch sử Vietcombank thật như trước.                      |

Các commit ngày 12/12 và 24/12 được khôi phục từ bản sao lưu trên server của những ngày đó, đã bỏ cấu hình riêng. Chi tiết ở [nhật ký thay đổi](CHANGELOG.md).

## Đóng góp

Mypay hoan nghênh báo lỗi, báo cáo ngân hàng và pull request. Bắt đầu với [CONTRIBUTING.md](CONTRIBUTING.md) và [quy tắc ứng xử](CODE_OF_CONDUCT.md). Lỗi bảo mật xin báo [riêng tư](SECURITY.md).

## Miễn trừ trách nhiệm

Mypay là dự án độc lập, không liên kết với ngân hàng nào, cũng không được ngân hàng nào phê duyệt hay hỗ trợ. Tên ngân hàng chỉ dùng để cho biết Mypay đọc được ngân hàng nào.

- **Chỉ dùng tài khoản của chính bạn.** Mypay dành cho một chủ tài khoản đọc lịch sử giao dịch của mình bằng đăng nhập của mình. Đừng dùng để truy cập tài khoản người khác hay thu thập thông tin đăng nhập ngân hàng của người khác.
- **Không phải dịch vụ thanh toán.** Mypay là phần mềm bạn tự chạy, không giữ, thu hay chuyển tiền. Tại Việt Nam, cung ứng dịch vụ trung gian thanh toán cho người khác phải có giấy phép của Ngân hàng Nhà nước.
- **Bạn tự chịu trách nhiệm.** Truy cập tự động có thể trái điều khoản của ngân hàng. Ngân hàng có thể tạm khóa truy cập và có thể không bồi thường nếu thông tin đăng nhập bị lộ. Bạn chịu trách nhiệm về tài khoản của mình, về việc tuân thủ pháp luật và điều khoản của ngân hàng.

Đây không phải tư vấn pháp lý. Nếu bạn định dùng Mypay để kinh doanh mà còn băn khoăn, hãy hỏi luật sư. Phần mềm không kèm bảo hành nào, như ghi trong [giấy phép](LICENSE).

## Giấy phép

[Apache License 2.0](LICENSE)
